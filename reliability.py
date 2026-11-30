"""Validated publication, append-only forecast snapshots, and daily review.

No retrospective backfill is counted as a forecast. Existing engine calibration
continues; this independent ledger records what was actually available to users.
"""
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from timing_review import timing_review


def read_constants(path='data.js'):
    result = {}
    for line in Path(path).read_text().splitlines():
        if line.startswith('const '):
            name, value = line[6:].split(' = ', 1)
            result[name] = json.loads(value.rstrip(';'))
    return result


def validate(data):
    expected = {t.strip().upper() for t in Path('tickers.txt').read_text().splitlines() if t.strip()}
    if set(data) != expected:
        raise ValueError('Incomplete ticker set; refusing to replace last good publication')
    for ticker, item in data.items():
        chart = item['chart']
        assert item['generated'] and item['predictions'], ticker
        assert chart['dates'] and len(chart['dates']) == len(chart['closes']), ticker
        assert chart['dates'] == sorted(set(chart['dates'])), ticker
        values = chart['closes'] + [item['price']] + [p['price'] for p in item['predictions']]
        assert all(isinstance(v, (int, float)) and math.isfinite(v) and v > 0 for v in values), ticker


def atomic_json(path, value):
    p = Path(path)
    temp = p.with_suffix(p.suffix + '.tmp')
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')
    temp.replace(p)


def review(data, now=None):
    now = now or datetime.now(timezone.utc).isoformat()
    review_day = datetime.fromisoformat(now).astimezone(ZoneInfo('America/New_York')).date().isoformat()
    ledger_path = Path('forecast_ledger.json')
    ledger = json.loads(ledger_path.read_text()) if ledger_path.exists() else {'version': 1, 'snapshots': []}
    known = {r['id'] for r in ledger['snapshots']}
    for ticker, d in data.items():
        body = {'ticker': ticker, 'generated': d['generated'], 'predictions': d['predictions'],
                'price': d['price'], 'lastBar': d['chart']['dates'][-1]}
        key = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
        if key not in known:
            ledger['snapshots'].append(dict(body, id=key, recordedAt=now))
    atomic_json(ledger_path, ledger)
    # Score the first recorded call per ticker/target date/type. Revisions stay
    # visible in snapshots and cannot replace the original in this scorecard.
    original = {}
    for row in ledger['snapshots']:
        for pred in row['predictions']:
            key = (row['ticker'], pred['isoDate'], pred['type'])
            original.setdefault(key, (row, pred))
    results = []
    for (ticker, target, kind), (row, pred) in original.items():
        d = data[ticker]
        observed_day = datetime.fromisoformat(row['recordedAt']).astimezone(ZoneInfo('America/New_York')).date().isoformat()
        if target <= observed_day:
            continue  # timing cannot be evaluated prospectively on same-day daily bars
        dates, closes = d['chart']['dates'], d['chart']['closes']
        eligible = [i for i, day in enumerate(dates) if day >= target]
        if not eligible:
            continue
        i = eligible[0]
        # Daily API bars can be partial during their session. Without a provider
        # finalization flag, conservatively wait until the next Eastern date.
        # Never skip an unfinished target-day bar and grade a later day instead.
        # A later review timestamp alone must not finalize an old intraday build.
        generated_day = datetime.strptime(d['generated'][:19], '%Y-%m-%d %I:%M %p').date().isoformat()
        if dates[i] >= min(review_day, generated_day):
            continue
        actual = closes[i]
        results.append({'snapshotId': row['id'], 'ticker': ticker, 'targetDate': target,
                        'observedDate': dates[i], 'type': kind, 'predictedPrice': pred['price'],
                        'actualClose': actual, 'absolutePriceErrorPct': round(abs(actual / pred['price'] - 1) * 100, 2)})
    report = {'reviewedAt': now, 'snapshotCount': len(ledger['snapshots']),
              'scoredOriginals': len(results), 'results': results,
              'method': 'Original future-date targets versus first available daily close on/after target, scored no earlier than the following Eastern date; price error only, not reversal accuracy or trading profit.',
              'learning': {t: {'bias': d.get('biasLearning'), 'trackRecord': d.get('trackRecord')}
                           for t, d in data.items()},
              'promotionPolicy': 'Daily scoring and existing bounded calibration run automatically. New strategies require unseen-data validation; no guaranteed improvement or return.'}
    report['timing'] = timing_review(data, ledger['snapshots'], now)
    atomic_json('daily_review.json', report)
    return report


def build():
    constants = read_constants()
    data = constants['DATA_ALL']
    validate(data)
    # Older analyzer builds omitted the plan from the update payload.
    if Path('week_plan.json').exists():
        constants['WEEKPLAN'] = json.loads(Path('week_plan.json').read_text())
    constants.setdefault('WEEKPLAN', {})
    report = review(data)
    lab = json.loads(Path('gann_lab.json').read_text()) if Path('gann_lab.json').exists() else {}
    board = json.loads(Path('horizon_scoreboard.json').read_text()) if Path('horizon_scoreboard.json').exists() else {}
    for ticker, d in data.items():
        v = lab.get('tickers', {}).get(ticker)
        if v:
            # compact: every in-play tool plus the strongest others, and the next dates
            tools = [t for t in v['tools'] if t['verdict'] == 'IN PLAY'] + \
                    [t for t in v['tools'] if t['verdict'] != 'IN PLAY'][:15]
            d['gannLab'] = {k: v[k] for k in ('history', 'turns', 'tested', 'inPlay', 'nullInPlay', 'split', 'upcoming') if k in v}
            d['gannLab'].update(computed=lab.get('computed'), tools=[
                {k: t[k] for k in ('tool', 'family', 'sel', 'hold', 'verdict')} for t in tools])
        if board.get('table'):
            d['horizonScore'] = {'method': board.get('method'), 'mine': board['table'].get(ticker),
                                 'all': board['table'].get('ALL')}
            simple = board.get('simple') or {}
            if simple.get('table'):
                d['horizonScore']['simple'] = {'method': simple.get('method'), 'mine': simple['table'].get(ticker),
                                               'all': simple['table'].get('ALL'),
                                               'next': (simple.get('next') or {}).get(ticker)}
        d['dailyReview'] = {'reviewedAt': report['reviewedAt'], 'snapshotCount': report['snapshotCount'],
                            'scoredOriginals': report['scoredOriginals']}
        timing = report['timing']['tickers'][ticker]
        d['timingReview'] = {k: v for k, v in timing.items() if k not in ('results', 'excluded', 'missed')}
        d['timingReview'].update(version=report['timing']['version'],
                                forwardStart=report['timing']['forwardStart'],
                                recent=sorted(timing['results'], key=lambda r: r['targetDate'], reverse=True)[:12])
    script = '\n'.join('const ' + k + ' = ' + json.dumps(v, allow_nan=False).replace('</', '<\\/') + ';' for k, v in constants.items()) + '\n'
    Path('data.js').write_text(script)
    template = Path('dashboard.html').read_text()
    assert '<script src="data.js"></script>' in template
    html = template.replace('<script src="data.js"></script>', '<script>' + script + '</script>')
    for name in ('index.html', 'dashboard_single.html'):
        Path(name).write_text(html)
    # the previous single-chart page, kept as a fallback at classic.html
    classic = Path('dashboard_classic.html').read_text()
    assert '<script src="data.js"></script>' in classic
    Path('classic.html').write_text(classic.replace('<script src="data.js"></script>', '<script>' + script + '</script>'))
    print(f'Validated {len(data)} tickers; {report["snapshotCount"]} immutable snapshots; {report["scoredOriginals"]} prospective grades')


if __name__ == '__main__':
    build()
