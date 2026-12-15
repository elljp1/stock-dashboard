# Spread Journal (Agentic account ••••2831)

Human-readable view of `spread_journal.json`. Every trade gets a pre-trade card
with the fields below before anything is placed, then a result row when closed.

## Platform limit
Robinhood rejects multi-leg orders placed through the agent in agentic accounts (confirmed 2026-09-09). Spreads are entered by hand in the app; the agent scans, reviews, tracks positions, and keeps this journal.

## Rules
- **Exit ladder (user, 12/1 3:20pm):** take profit at 20% if it comes on days 1–2 after the fill, 30% on days 3–4, 50% on days 5–7, 75% from day 8 (fill day: 50% GTC). The scans say when to move the buy-back. A paper test (to ~12/29) compares re-selling at once after an exit with waiting for the next alert.
- **Method (user, 12/1 11:45am ET): dip/pop, no turn timing.** Sell a put when the stock is 4%+ below its 10-day high; sell a call after a 5%+ rise in 3 sessions. ~30-day expiry, strike ~4% out of the money, premium at least 1% of the strike, 1 contract. GTC buy-back at 50% placed right after the fill; no time exit and no stop order (2x premium or a close through the strike is a warning only). The app's projected turns are shown for information only. Alerts stay valid 3 trading days and are paper-scored. Replaces the 9/23 timing-led method below.
- **Method (user, 9/23 4:15pm ET): timing-led.** Trade the app's current leg: next projected turn a LOW = call credit spread, a HIGH = put credit spread. Expiry just after the turn; exit at the turn or 50%; stop 2x credit. Replaces the down-day/RSI triggers and the 28-50 DTE window.
- Risk per trade: 8% to 13% of account value (max loss, not collateral); raised from 5-8% by the user on 9/18. Usually 3-4 contracts on a $5-wide GOOGL/HOOD spread, 1-2 on a $10-wide TSLA/QQQ spread. Total open risk across spreads under 25%.
- Entry: limit orders only, never market; don't chase below the planned floor
- Short strike: 15 to 28 delta, 28 to 50 days to expiry, expiry before earnings
- Credit at least 20% of spread width
- Exit: buy back at 50% of credit received (GTC order placed right after fill)
- Loss rule: close if the spread costs 2x the credit to buy back, or short strike is breached

- **TSLA bias (9/14):** Stuart expects a TSLA drop in October. No TSLA put credit spreads. Call credit spreads only, sold into a bounce (up ≥1.5% or RSI ≥60), $10 wide, expiring before the Oct 21 earnings. **10/15:** Stuart trades on technicals only; earnings no longer block a setup (flagged in the alert instead). The 9/14 TSLA 335/325 put spread alert ($2.33 mid) was declined for this reason.

## Pre-trade card (shown before every order)
Ticker, structure, expiry and DTE, spot, spread mid vs. limit, short delta and IV,
breakeven, max profit, max loss, collateral held, probability of profit,
return on risk at expiry and at target, % of account at risk, earnings date, fees.

## Executed trades (all accounts, numbered in fill order)
Only filled trades get a number. Old internal ids are in the Ref column.
| # | Date | Account | Trade | In | Out | Closed | Result |
|---|---|---|---|---|---|---|---|
| 1 | 9/16 | Agentic | HOOD 10/23 100/95 put credit spread x2 | $1.85 | $0.90 | 9/18 | **+$190** |
| 2 | 9/23 | Agentic | GOOGL 10/23 325/320 put credit spread x3 | $1.25 | $1.20 | 9/24 | **+$15** |
| 3 | 9/24 | Agentic | QQQ 10/23 770/780 call credit spread x2 | $2.00 | $1.48 | 10/8 | **+$104** |
| 4 | 9/30 | Individual | TSLA 10/30 330 put x2 (short) | $10.00 | $8.00 / $7.00 | 10/1 | **+$500** |
| 5 | 9/30 | Joint | TSLA 10/30 330 put x3 (short) | $10.00 | $8.00 x2 / $7.00 | 10/1 | **+$700** |
| 6 | 10/5 | Agentic | HOOD 10/30 101/96 put credit spread x3 | $1.05 | $5.03 | 10/30 | **-$1,195** |
| 7 | 10/8 | Individual | META 10/30 700 put x1 (short) | $24.43 | $19.00 | 10/9 | **+$543** |
| 8 | 10/8 | Joint | META 10/30 700 put x1 (short) | $24.00 | $19.00 | 10/9 | **+$500** |
| 9 | 10/16 | Agentic | META 11/20 670/660 put credit spread x2 | $2.50 | $9.95 | 11/19 | **-$1,490** |
| 10 | 10/16 | Individual | QQQ 11/20 700 put x1 (short) | $12.50 | | | open |
| 11 | 10/16 | Joint | QQQ 11/20 700 put x1 (short) | $12.50 | | | open |
| 12 | 10/16 | Individual | TSLA 11/20 330 put x1 (short) | $10.00 | | | open |
| 13 | 10/16 | Joint | TSLA 11/20 330 put x1 (short) | $10.00 | | | open |
| 14 | 10/16 | Individual | QQQ 11/20 700 put x1 (short) | $16.03 | | | open |
| 15 | 10/16 | Joint | QQQ 11/20 700 put x1 (short) | $16.00 | | | open |

Closed: 7 trades, 7 wins, **+$2,552** (Agentic +$309, Individual +$1,043, Joint +$1,200).

## Orders that never filled (not counted)
| # | Date | Account | Order | Result |
|---|---|---|---|---|
| U1 | 9/10 | Agentic | GOOGL 10/23 305/300 put spread x1 @ $1.20 | cancelled 9/10 |
| U2 | 9/10 | Agentic | GOOGL 10/23 310/305 put spread x1 @ $1.20 | cancelled 9/12 (broker) |
| U3 | 9/10 | Individual | GOOGL 10/9 325 put x1 @ $10.00 | cancelled 9/14 |
| U4 | 9/10 | Joint | GOOGL 10/9 325 put x1 @ $10.00 | cancelled 9/14 |
| U5 | 9/16 | Agentic | HOOD 10/23 100/95 put spread x2 (second order) | cancelled 9/16 |
| U6 | 9/16 | Agentic | QQQ 10/23 685/680 put spread x2 @ $1.55 | cancelled 9/18 |
| U7 | 9/21 | Individual | HOOD 10/23 140 covered call x2 @ $5.00 | cancelled 9/28 |
| U8 | 10/8 | Individual | JPM 10/30 330 put x1 @ $10.00 | cancelled 10/13 2:21pm, never filled |
| U9 | 10/8 | Joint | JPM 10/30 330 put x1 @ $10.00 | cancelled 10/13 2:21pm, never filled |

## Agentic order log (internal ids; see numbered list above)
| # | Opened | Ticker | Structure | Credit | Max loss | BE | POP | % acct | Exit target | Closed | P&L |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | cancelled 9/10 2:13pm, never filled | GOOGL | 10/23 $305/$300 put credit spread x1 | $1.20 limit (mid $0.93) | $380 | $303.80 | 81% | 3.5% | $0.60 | | |
| 2 | cancelled 9/12 5:34am ET (broker-side, never filled; placed 9/10 2:19pm) | GOOGL | 10/23 $310/$305 put credit spread x1 | $1.20 limit (mid $1.03) | $380 | $308.80 | 79% | 3.5% | $0.60 | | |
| 3 | 9/16 11:34am | HOOD | 10/23 $100/$95 put credit spread x2 | $1.85 | $630 | $98.15 | 72% | 5.7% | $0.90 | 9/18 10:20am at $0.90 | **+$190** (30% on risk, 2 days) |
| 6 | 9/23 11:27am | GOOGL | 10/23 $325/$320 put credit spread x3 | $1.25 | $1,125 | $323.75 | 76% | 10.2% | $1.20 GTC (replaced $0.60 9/24) | 9/24 12:41pm at $1.20 | **+$15** (break-even; exited against the app's leg) |
| 7 | 9/24 3:53pm | QQQ | 10/23 $770/$780 call credit spread x2 | $2.00 | $1,600 | $772.00 | ~82% | 14.5% (user accepted) | $1.00 GTC, replaced by user with $1.50 GTC 10/8 | 10/8 1:04pm at $1.48 | **+$104** (26% of max) |
| 8 | 10/5 2:45pm | HOOD | 10/30 $101/$96 put credit spread x3 | $1.05 | $1,185 | $99.95 | ~78% | 10.8% (25.3% total with #7, user accepted) | $0.53 or the 10/19 projected high (~121; app turn moved 10/22 → 10/09 → 10/19 → 10/15 → 10/19 on 10/8, low 10/09 ~104 first); stop $2.10 / HOOD close below $101 | | closed 10/30: 2 by early assignment/exercise + last at $5.10; **-$1,195** |
| 9 | 10/16 10:16am | META | 11/20 $670/$660 put credit spread x2 | $2.50 | $1,500 | $667.50 | ~76% | 13.6% (24.4% total with #8) | $1.25 or the 11/16 projected high (~837); entered before the 10/19 low (~710), against the app's leg until then; stop $5.00 / 670 breached; exit order $1.25 GTC placed 10/16 11:13am | 11/19 10:36am at $9.95 (user in app, day before expiry, both legs ITM) | **-$1,490** (99% of max loss) |

## Monthly results
| Month | Start | Deposits | Realized P&L | Growth | Trades | W/L |
|---|---|---|---|---|---|---|
| 2026-09 | $11,000 (incl. $10k deposit 9/9) | $10,000 | +$205 | +1.9% | 2 | 2/0 |
| 2026-10 | $11,205 | $0 | -$1,091 | -9.7% | 2 | 1/1 |
| 2026-11 | $10,114 | $0 | -$1,490 | -14.7% | 1 | 0/1 |

## Other-account orders (read-only, not part of the spread P&L)
| Account | Order | Limit | Status | Collateral | Placed |
|---|---|---|---|---|---|
| Individual | Sell GOOGL $325 put 10/9 x1 | $10.00 GTC | cancelled 9/14 8:33pm ET, never filled | $32,500 | 9/10 2:27pm |
| Joint | Sell GOOGL $325 put 10/9 x1 | $10.00 GTC | cancelled 9/14 8:33pm ET, never filled | $32,500 | 9/10 2:26pm |
| Individual | Sell to open HOOD $140 call 10/23 x2 (covered call) | $5.00 GTC | cancelled 9/28 2:35pm ET, never filled | 200 of 700 HOOD shares | 9/21 9:44am |

| Individual | Sell to open TSLA $330 put 10/30 x2 | $10.00 GTC | filled 9/30 9:44am at $10.00 ($2,000); closed: 1 at $8.00 on 9/30 1:41pm (+$200), 1 at $7.00 on 10/1 9:30am (+$300); +$500 total | $66,000 | 9/30 9:43am |
| Joint | Sell to open TSLA $330 put 10/30 x3 | $10.00 GTC | filled 9/30 9:44am at $10.00 ($3,000); closed: 2 at $8.00 on 9/30 1:41pm (+$400), 1 at $7.00 on 10/1 9:30am (+$300); +$700 total | $99,000 | 9/30 9:43am |
| Individual | Sell to open META $700 put 10/30 x1 | $24.00 GTC | filled 10/8 1:07pm at $24.43 ($2,443); closed 10/9 12:45pm: bought back at $19.00, **+$543** | $70,000 | 10/8 1:07pm |
| Joint | Sell to open META $700 put 10/30 x1 | $24.00 GTC | filled 10/8 1:08pm at $24.00 ($2,400); closed 10/9 12:45pm: bought back at $19.00, **+$500** | $70,000 | 10/8 1:08pm |
| Individual | Sell to open JPM $330 put 10/30 x1 | $10.00 GTC | cancelled by user 10/13 2:21pm, never filled | $33,000 | 10/8 2:53pm |
| Joint | Sell to open JPM $330 put 10/30 x1 | $10.00 GTC | cancelled by user 10/13 2:21pm, never filled | $33,000 | 10/8 2:53pm |
| Individual | Sell to open QQQ $700 put 11/20 x2 (two orders) | $13.15 + $13.40 GFD | filled 10/15 9:54am at $13.15 and 9:55am at $13.40 (avg $13.275, $2,655); closed 10/15 10:58am: both bought back at $10.00, **+$655** | $140,000 | 10/15 9:54am |
| Individual | Sell to open QQQ $700 put 11/20 x1 (third) | $13.40 GTC | cancelled 10/16 11:17am (replaced at $12.50) | $70,000 | 10/15 10:01am |
| Joint | Sell to open QQQ $700 put 11/20 x1 | $13.40 GTC | cancelled 10/16 11:16am (replaced at $12.50) | $70,000 | 10/15 11:27am |
| Individual | Sell to open QQQ $700 put 11/20 x1 | $12.50 GTC | filled 10/16 12:02pm at $12.50; closed 10/19 10:18am at $10.00, **+$250** | $70,000 | 10/16 11:17am |
| Joint | Sell to open QQQ $700 put 11/20 x1 | $12.50 GTC | filled 10/16 12:02pm at $12.50; closed 10/19 10:18am at $10.00, **+$250** | $70,000 | 10/16 11:16am |
| Individual | Sell to open QQQ $700 put 11/20 x1 | $16.00 GFD | filled 10/16 1:22pm at $16.03; closed 10/19 10:18am at $10.00, **+$603** ($6.50/$8.00 close orders cancelled) | $70,000 | 10/16 1:22pm |
| Joint | Sell to open QQQ $700 put 11/20 x1 | $16.00 GFD | filled 10/16 1:22pm at $16.00; closed 10/19 10:18am at $10.00, **+$600** ($6.50/$8.00 close orders cancelled) | $70,000 | 10/16 1:22pm |
| Individual | Sell to open TSLA $330 put 11/20 x1 | $10.00 GTC | filled 10/16 1:03pm at $10.00; closed 10/19 9:50am at $7.30, **+$270** ($5.00 GTC cancelled) | $33,000 | 10/15 3:11pm |
| Joint | Sell to open TSLA $330 put 11/20 x1 | $10.00 GTC | filled 10/16 1:03pm at $10.00; closed 10/19 9:50am at $7.30, **+$270** ($5.00 GTC cancelled) | $33,000 | 10/15 3:12pm |
| Individual | Sell to open META $670 put 11/20 x1 | $25.00 GTC | filled 10/20 9:30am at $25.00; closed 10/21 9:40am at $20.00 (buy to close placed 10/20 9:32am), +$500 | $67,000 | 10/19 1:29pm |
| Joint | Sell to open META $670 put 11/20 x1 | $25.00 GTC | filled 10/20 9:30am at $25.00; closed 10/21 9:40am at $20.00 (buy to close placed 10/20 9:32am), +$500 | $67,000 | 10/19 1:28pm |
| Individual | Sell to open META $650 put 11/20 x1 | $25.00 GTC | filled 10/22 9:36am at $25.00; buy to close $12.50 GTC cancelled 11/17 10:19am; expired in the money 11/20 (META $560.84) and assigned: 100 shares at $650, $625 basis net of premium | $65,000 | 10/22 9:32am |
| Joint | Sell to open META $650 put 11/20 x1 | $25.00 GTC | filled 10/22 9:36am at $25.00; buy to close $12.50 GTC cancelled 11/17 10:19am; expired in the money 11/20 (META $560.84) and assigned: 100 shares at $650, $625 basis net of premium | $65,000 | 10/22 9:33am |
| Individual | Sell to open TSLA $315 put 12/11 x1 | $10.00 GTC | filled 11/05 10:01am at $10.00; closed 11/09 9:40am at $5.00 (GTC buy-back filled), +$500 (+50%) | $31,500 | 11/05 10:00am |
| Joint | Sell to open TSLA $315 put 12/11 x2 | $10.00 GTC | filled 11/05 10:01am at $10.00; closed 11/09 9:40am at $5.00 x2 (GTC buy-back filled), +$1,000 (+50%) | $63,000 | 11/05 10:01am |
| Joint | Sell to open QQQ $650 put 12/11 x1 | $16.00 GTC | filled 11/05 10:03am at $16.00; closed 11/11 7:30am at $8.00 (GTC buy-back filled pre-market); P&L +$800 (+50%) | $65,000 | 11/05 10:03am |
| Individual | Sell to open QQQ $685 put 11/20 x1 | $12.50 GTC | filled 10/22 12:50pm at $12.50; bought to close 10/27 11:02am at $6.25, +$625 (+50%) | $68,500 | 10/22 10:40am |
| Joint | Sell to open QQQ $685 put 11/20 x1 | $12.50 GTC | filled 10/22 12:50pm at $12.50; bought to close 10/27 11:02am at $6.25, +$625 (+50%) | $68,500 | 10/22 10:40am |
| Individual | Sell to open QQQ $690 put 11/30 x1 | $16.00 GTC (extended hours) | filled 10/30 9:32am at $16.00; buy to close $8.00 GTC cancelled 11/25 12:01am; assigned early (shown 11/25): 100 shares at $690, $674.00 basis net of premium | $69,000 | 10/30 9:32am |
| Joint | Sell to open QQQ $690 put 11/30 x1 | $16.15 GFD (extended hours) | filled 10/30 9:33am at $16.15; buy to close $8.00 GTC cancelled 11/25 12:01am; assigned early (shown 11/25): 100 shares at $690, $673.85 basis net of premium | $69,000 | 10/30 9:33am |
| Individual | Sell to open QQQ $625 put 12/18 x1 | $16.00 GFD (extended hours) | filled 11/19 4:00pm at $16.00 (QQQ ~645.10); buy to close $8.00 GTC (placed 11/27) filled 11/30 7:30am, +$800 (+50%); against the app's leg at entry (QQQ low 11/23 ~634.49) | $62,500 | 11/19 3:38pm |
| Joint | Sell to open QQQ $625 put 12/18 x1 | $16.00 GFD (extended hours) | filled 11/19 4:00pm at $16.00 (QQQ ~645.10); buy to close $8.00 GTC (placed 11/27) filled 11/30 7:30am, +$800 (+50%); against the app's leg at entry (QQQ low 11/23 ~634.49) | $62,500 | 11/19 3:37pm |
| Individual | Sell to open META $630 call 12/31 x1 (covered by 100 shares) | $37.00 GTC (extended hours) | cancelled 11/30 7:33am, unfilled | 100 META shares | 11/27 2:21pm |
| Joint | Sell to open META $630 call 12/31 x1 (covered by 100 shares) | $37.00 GTC (extended hours) | cancelled 11/30 7:33am, unfilled | 100 META shares | 11/27 2:21pm |
| Individual | Sell to open META $650 call 12/31 x1 (covered by 100 shares) | $28.00 GTC (extended hours) | filled 11/30 9:36am at $28.00 (META ~639.6); bought to close 10:09am at $21.00, +$700 (+25%) | 100 META shares | 11/30 9:18am |
| Joint | Sell to open META $650 call 12/31 x1 (covered by 100 shares) | $28.00 GTC (extended hours) | filled 11/30 9:36am at $28.00 (META ~639.6); bought to close 10:09am at $21.00, +$700 (+25%) | 100 META shares | 11/30 9:18am |
| Individual | Sell to open META $650 call 12/31 x1 (covered, re-offer) | $28.00 GTC (extended hours) | cancelled 12/01 6:11am, unfilled | 100 META shares | 11/30 10:13am |
| Joint | Sell to open META $650 call 12/31 x1 (covered, re-offer) | $28.00 GTC (extended hours) | cancelled 12/01 6:11am, unfilled | 100 META shares | 11/30 10:13am |
| Individual | Sell to open META $650 call 12/31 x1 (covered, re-offer 2) | $28.00 GTC (extended hours) | filled 12/01 9:53am at $28.00 (META ~643); bought to close 12/03 7:30am (pre-market) at $21.00, +$700 (+25%) | 100 META shares | 12/01 9:41am |
| Joint | Sell to open META $650 call 12/31 x1 (covered, re-offer 2) | $28.00 GTC (extended hours) | filled 12/01 9:53am at $28.00 (META ~643); bought to close 12/03 7:30am (pre-market) at $21.00, +$700 (+25%) | 100 META shares | 12/01 9:42am |
| Individual | Sell to open META $650 call 12/31 x1 (covered, re-offer 3) | $28.00 GTC (extended hours) | cancelled 12/03 9:59am, unfilled | 100 META shares | 12/03 9:46am |
| Joint | Sell to open META $650 call 12/31 x1 (covered, re-offer 3) | $28.00 GTC (extended hours) | filled 12/04 9:34am at $28.00 (META ~648); bought to close 2:20pm at $18.50, +$950 (+34%) | 100 META shares | 12/03 9:46am |
| Individual | Sell to open META $650 call 12/31 x1 (covered, re-sell) | $29.00 GFD (extended hours) | filled 12/04 9:36am at $29.00 (META ~648); bought to close 2:20pm at $18.50, +$1,050 (+36%) | 100 META shares | 12/04 9:36am |
| Individual | Sell to open META $650 call 12/31 x1 (covered, re-offer 4) | $28.00 GTC (extended hours) | filled 12/07 9:33am at $28.00 (META ~651); open, no buy-back order | 100 META shares | 12/04 2:24pm |
| Joint | Sell to open META $650 call 12/31 x1 (covered, re-offer 4) | $28.00 GTC (extended hours) | filled 12/07 9:33am at $28.00 (META ~651); open, no buy-back order | 100 META shares | 12/04 2:24pm |
| Individual | Sell to open QQQ $675 call 12/31 x1 (covered, re-offer) | $17.00 GTC (extended hours) | cancelled 12/09 3:28pm, unfilled | 100 QQQ shares | 12/04 2:57pm |
| Joint | Sell to open QQQ $675 call 12/31 x1 (covered, re-offer) | $17.00 GTC (extended hours) | cancelled 12/09 3:28pm, unfilled | 100 QQQ shares | 12/04 2:56pm |
| Individual | Sell to open TSLA $330 put 1/8 x1 (cash-secured, $33,000) | $20.00 GTC (extended hours) | resting | — | 12/09 3:30pm |
| Joint | Sell to open TSLA $330 put 1/8 x1 (cash-secured, $33,000) | $20.00 GTC (extended hours) | resting | — | 12/09 3:31pm |
| Individual | Sell to open QQQ $675 call 12/31 x1 (covered by 100 shares) | $13.00 GTC (extended hours) | filled 11/30 10:54am at $13.00; buy to close $6.50 GTC resting (10:59am; cancelled 12/03 9:59am, re-placed at $6.50 10:02am; moved to $9.50 12/04 2:20pm; filled 2:49pm, +$350 (+27%)) | 100 QQQ shares | 11/30 10:04am |
| Joint | Sell to open QQQ $675 call 12/31 x1 (covered by 100 shares) | $13.00 GTC (extended hours) | filled 11/30 10:54am at $13.00; buy to close $6.50 GTC resting (10:59am; cancelled 12/03 9:59am, re-placed at $6.50 10:02am; moved to $9.50 12/04 2:20pm; filled 2:49pm, +$350 (+27%)) | 100 QQQ shares | 11/30 10:04am |

## Alert log (graded at expiry, taken or not)

| # | Date | Setup | Mid at alert | Taken | Outcome |
|---|---|---|---|---|---|
| 1 | 9/14 | TSLA 10/16 335/325 put | $2.33 | No (user bearish) | void (user retired spread alerts 10/30) |
| 2 | 9/14 | GOOGL 10/23 370/375 call | $1.03 (later $1.18) | No | void (user retired spread alerts 10/30) |
| 3 | 9/14 | GOOGL 10/23 375/380 call | $1.05 | No | void (user retired spread alerts 10/30) |
| 4 | 9/15 9:36am | HOOD 10/23 95/90 put | $1.15 (10:34am $0.98) | No | void (user retired spread alerts 10/30) |
| 5 | 9/15 10:34am | HOOD 10/23 100/95 put | $1.41 (limit $1.45) | Yes, 2x at $1.85 GTC (trade 3) | FILLED 9/16 at $1.85, CLOSED 9/18 10:20am at $0.90, +$190 |
| 6 | 9/15 11:46am | GOOGL 10/23 325/320 put | $1.23 (limit $1.25) | Pushed, open | void (user retired spread alerts 10/30) |
| 7 | 9/16 9:35am | HOOD 10/23 95/90 put | $1.14 (limit $1.15) | Pushed, open | void (user retired spread alerts 10/30) |
| 8 | 9/16 10:35am | HOOD 10/23 95/90 put | $1.29 (limit $1.45 GTC, app low $100.21 on 9/17) | Pushed, open (re-alert of #7) | void (user retired spread alerts 10/30) |
| 9 | 9/16 3:04pm | HOOD 10/23 90/85 put | $1.02 (limit $1.15 GTC, app low $100.21 on 9/17) | Pushed, open | void (user retired spread alerts 10/30) |
| 10 | 9/18 9:46am | GOOGL 10/23 385/390 call | $1.18 (limit $1.20; quotes wide, app high $372.21 on 9/25) | Pushed, open | void (user retired spread alerts 10/30) |
| 11 | 9/21 | QQQ 10/23 765/775 call | $2.09 | No | void (user retired spread alerts 10/30) |
| 12 | 9/23 | GOOGL 10/23 325/320 put | $1.20 | Yes (trade 6, $1.25) | closed 9/24 at $1.20, +$15 |
| 13 | 9/23 11:46am | GOOGL 10/23 320/315 put | $1.00 | No | void (user retired spread alerts 10/30) |
| 14 | 9/23 3:33pm | GOOGL 10/23 320/315 put (re-alert) | $1.10 | No | void (user retired spread alerts 10/30) |
| 15 | 9/24 9:37am | QQQ 10/23 760/770 call (timing: leg down to 10/15 low) | $2.40 (limit $2.60 GTC) | No | void (user retired spread alerts 10/30) |
| 16 | 9/24 3:09pm | QQQ 10/23 770/780 call (timing: leg down to 10/15 low; answer to user question) | $1.92 (limit $2.00 GTC) | Yes, 2x at $2.00 GTC (trade 7) | closed 10/8 1:04pm at $1.48, +$104 |
| 17 | 9/25 9:34am | GOOGL 10/09 360/365 call (timing: leg down to 10/07 low) | $1.05 (limit $1.05, 2x) | Pushed, open | void (user retired spread alerts 10/30) |
| 18 | 9/28 3:06pm | GOOGL 10/09 355/360 call (timing: leg down to 10/07 low) | $1.02 (limit $1.00, 2x) | Pushed, open | void (user retired spread alerts 10/30) |
| 19 | 9/29 3:05pm | META 10/23 790/800 call (timing: leg down to 10/19 low) | $2.00 (limit $2.00, 1x) | Pushed, open | void (user retired spread alerts 10/30) |
| 20 | 9/30 9:35am | QQQ 10/16 760/770 call (timing: place at the 10/01 high, leg down to 10/14 low) | $2.24 (limit $2.20, 1x) | Pushed, open | void (10/01 high removed by 10/1 refresh) |
| 21 | 10/1 9:47am | HOOD 10/23 103/98 put (timing: place at the 10/02 low, leg up to 10/19 high) | $1.03 (limit $1.00, 3x) | Pushed, open | void (10/02 low cut to $104, 3% rule fails) |
| 22 | 10/1 12:17pm | HOOD 10/23 103/98 put (re-alert of 21, mid +$0.16; place at the 10/02 low) | $1.19 (limit $1.15, 3x) | Pushed, open | void (10/2: low back to $103.97, HOOD gapped to $117) |
| 23 | 10/1 2:34pm | QQQ 10/16 760/770 call (timing: place at the 10/02 high, leg down to 10/14 low) | $2.28 (limit $2.25, 1x) | Pushed, open | void (10/2: QQQ gapped to $750, 760 delta 0.37) |
| 24 | 10/2 9:35am | META 10/23 790/800 call (timing: leg down to 10/19 low) | $2.10 (limit $2.05, 1x) | Pushed, open | void (10/2 3:33pm: superseded by 27, 790/800 down to $1.30) |
| 25 | 10/2 2:34pm | HOOD 10/23 104/99 put (timing: place at the 10/05 low, leg up to 10/19 high) | $1.025 (limit $1.00, 3x) | Pushed, open | void (10/2 3:05pm: 10/05 low back to $106.28, 104 fails the 3% rule) |
| 26 | 10/2 2:34pm | QQQ 10/16 765/775 call (timing: 10/02 high passed, leg down to 10/14 low) | $2.055 (limit $2.05, 1x) | Pushed, open | void (user retired spread alerts 10/30) |
| 27 | 10/2 3:33pm | META 10/23 770/780 call (timing: leg down to 10/19 low) | $2.10 (limit $2.05, 1x) | Pushed, open | void (10/5 9:47am: superseded by 29, 770 delta 0.32) |
| 28 | 10/5 9:35am | HOOD 10/30 100/95 put (timing: place at the 10/05 low, leg up to 10/22 high) | $1.015 (limit $1.00, 3x) | Pushed, open | void (10/5 10:34am: superseded by 30) |
| 29 | 10/5 9:47am | META 10/23 780/790 call (timing: leg down to 10/19 low) | $2.075 (limit $2.05, 1x) | Pushed, open | void (10/5 11:46am: superseded by 31, 780 delta 0.31) |
| 30 | 10/5 10:34am | HOOD 10/30 102/97 put (timing: place at the 10/05 low, leg up to 10/22 high) | $1.17 (limit $1.15, 3x) | Pushed, open | void (10/5 2:35pm: superseded by 33) |
| 31 | 10/5 11:46am | META 10/23 790/800 call (timing: leg down to 10/19 low) | $2.00 (limit $2.00, 1x) | Pushed, open | void (user retired spread alerts 10/30) |
| 32 | 10/5 2:35pm | QQQ 10/16 770/780 call (timing: place at the 10/05 high, leg down to 10/14 low) | $2.05 (limit $2.05, 1x) | Pushed, open | void (user retired spread alerts 10/30) |
| 33 | 10/5 2:35pm | HOOD 10/30 101/96 put (timing: place at the 10/05 low, leg up to 10/22 high) | $1.015 (limit $1.00, 3x) | Taken (trade 8, 3x at $1.05) | pending |
| 34 | 10/6 3:46pm | HOOD 10/23 104/99 put (timing: place at the 10/07 low, leg up to 10/19 high; over 25% risk cap, duplicates trade 8) | $1.01 (limit $1.00, 3x) | Pushed, open | void (10/7: app low moved to 99.47, 104 short fails 3% rule) |
| 35 | 10/7 9:35am | META 10/23 770/780 call (timing: leg down to 10/19 low ~653; over 25% risk cap) | $2.025 (limit $2.00, 1x) | Pushed, open | void (10/7 10:34am: superseded by 36) |
| 36 | 10/7 10:34am | META 10/23 760/770 call (timing: leg down to 10/19 low ~642; over 25% risk cap) | $2.00 (limit $2.00, 1x); re-pushed 11:47am at $2.125 (limit $2.10) | Pushed, open | void (user retired spread alerts 10/30) |
| 37 | 10/7 2:34pm | QQQ 10/23 775/785 call (timing: place at the 10/07 high ~763, leg down to 10/21 low ~735; stacks on trade 7, over 25% risk cap) | $2.035 (limit $2.00, 1x) | Pushed, open | void (10/8: turns moved, superseded by 39) |
| 38 | 10/8 9:35am | HOOD 10/23 100/95 put (timing: place at the 10/09 low ~104, leg up to 10/19 high ~121; doubles trade 8, over 25% risk cap) | $1.015 (limit $1.00, 3x) | Pushed, open | void (user retired spread alerts 10/30) |
| 39 | 10/8 9:35am | QQQ 10/30 775/785 call (timing: place at the 10/09 high ~764, leg down to 10/22 low ~735; stacks on trade 7, over 25% risk cap) | $2.425 (limit $2.40, 1x) | Pushed, open | void (10/8 10:34am: superseded by 40) |
| 40 | 10/8 10:34am | QQQ 10/30 780/790 call (timing: place at the 10/09 high ~764, leg down to 10/22 low ~735; stacks on trade 7, over 25% risk cap) | $2.04 (limit $2.00, 1x) | Pushed, void 10/8 2:34pm (app dropped the 10/09 high; next QQQ turn is a 10/16 low) | void |
| 41 | 10/15 9:58am | META 11/06 675/665 put (timing: place at today's low ~710, leg up to 10/30 high ~801; spans META 10/21 report) | $2.275 (limit $2.25, 1x) | Pushed, void 10/16 9:47am (app moved the META high to 11/16; superseded by #44) | void |
| 42 | 10/15 9:58am | HOOD 11/06 85/80 put (timing: place at today's low ~94, leg up to 11/02 high ~118; spans HOOD 10/27 report; stacks on trade 8; with #41 over 25% risk cap) | $1.115 (limit $1.10, 3x) | Pushed, void 10/16 9:47am (app now projects a HOOD high 10/23; superseded by #43) | void |
| 43 | 10/16 9:47am | HOOD 10/30 94/89 put (timing: current leg up to 10/23 high ~120; spans HOOD 10/27 report; same expiry and bet as trade 8) | $1.02 (limit $1.00, 3x) | Pushed, open | void (user retired spread alerts 10/30) |
| 44 | 10/16 9:47am | META 11/20 670/660 put (timing: place at the 10/19 low ~710, leg up to 11/16 high ~837; spans META 10/21 report; with #43 and trade 8 over 25% risk cap) | $2.375 (limit $2.35, 1x) | Taken: trade 9 (user 2x at $2.50, filled 10/16 10:16am) | void (user retired spread alerts 10/30) |
| 45 | 10/16 2:35pm | GOOGL 10/30 320/315 put (timing: place at today's low ~335, leg up to 10/26 high ~353; spans GOOGL 10/28 report; over 25% risk cap with trades 8 and 9) | $1.05 (limit $1.05, 3x) | Pushed, open; re-pushed 3:46pm at $1.15 (limit $1.15) | void (user retired spread alerts 10/30) |
| 46 | 10/16 2:35pm | META 11/20 640/630 put (timing: place at the 10/19 low ~687, leg up to 11/16 high ~815; spans META 10/21 report; stacks on trade 9; over 25% risk cap) | $2.15 (limit $2.15, 1x) | Pushed; re-pushed 3:46pm at $2.275 (limit $2.25); superseded 10/19 by #47 | void |
| 47 | 10/19 9:35am | META 10/30 650/640 put (timing: place at today's low ~685, leg up to 10/26 high ~743; spans META 10/21 report; over 25% risk cap with trades 8 and 9) | $2.10 (limit $2.10, 1x) | Pushed; superseded 10/19 10:38am by #48 | void |
| 48 | 10/19 10:38am | META 10/30 645/635 put (timing: place at today's low ~685, leg up to 10/26 high ~744; spans META 10/21 report; over 25% risk cap with trades 8 and 9) | $2.00 (limit $2.00, 1x) | Pushed; superseded 10/19 11:47am by #49 | void |
| 49 | 10/19 11:47am | META 11/06 645/635 put (timing: place at today's low ~685, leg up to 10/30 high ~768; spans META 10/21 report; over 25% risk cap with trades 8 and 9) | $2.125 (limit $2.10, 1x) | Pushed, open | void (user retired spread alerts 10/30) |
| 50 | 10/20 9:40am | HOOD 11/06 93/88 put (timing: place at today's low ~93.89 2:29-3:24pm, leg up to 11/02 high ~114; strike from the app's low; credit 35% of width; spans HOOD 10/27 report) | $1.75 (limit $1.75, 4x) | Pushed, void 10/20 10:38am (app dropped today's HOOD low; next turn is a 10/23 high ~109) | void |
| 51 | 10/20 9:48am | GOOGL 10/30 332.5/327.5 put (timing: place at the 10/21 low ~334.84, leg up to 10/26 high ~349; strike from the app's low; credit 33% of width; spans GOOGL 10/28 report) | $1.65 (limit $1.65, 4x) | Pushed; re-pushed 2:39pm at $1.80 and 3:38pm at $1.925; superseded 10/21 by #52 (app moved the exit high to 11/02, low to ~326.10) | superseded |
| 52 | 10/21 9:39am | GOOGL 11/04 325/320 put (timing: place at today's low ~326.10 9:56-10:51am or 11:45am-12:40pm, leg up to 11/02 high ~346; strike from the app's low; credit 38.5% of width; spans GOOGL 10/28 report) | $1.925 (limit $1.90, 4x) | Pushed; superseded 9:47am by #53 (app moved the exit high to 11/04) | superseded |
| 53 | 10/21 9:47am | GOOGL 11/06 325/320 put (timing: place at today's low ~326.10, leg up to 11/04 high ~349; strike from the app's low; credit 36% of width; spans GOOGL 10/28 report; replaces #52) | $1.80 (limit $1.80, 4x) | Pushed; superseded 10/22 by #60 (app moved the low to 10/23 ~323.44) | superseded |
| 54 | 10/21 9:47am | TSLA 11/04 390/400 call (timing: place at today's high ~389.34, leg down to 10/30 low ~360; strike from the app's high; credit 40% of width; spans TSLA 10/21 report) | $4.025 (limit $4.00, 2x) | Pushed, void 10/21 10:38am (app raised today's TSLA high to ~397.30; 397.5/407.5 pays 32%) | void |
| 55 | 10/21 9:47am | META 11/13 675/665 put (timing: place at today's low ~679.69, leg up to 11/09 high ~781; strike from the app's low; credit 33% of width; spans META 10/21 report) | $3.325 (limit $3.30, 2x) | Pushed; 10:38am entry moved to 10/22; void 11:46am (app dropped the META low; next turn is an 11/04 high ~808) | void |
| 56 | 10/21 12:16pm | TSLA 11/04 397.5/407.5 call (timing: place at today's high ~397.30 2:29-4:00pm, leg down to 10/30 low ~367; strike from the app's high; credit 34% of width; spans TSLA 10/21 report) | $3.375 (limit $3.35, 2x) | Pushed; superseded 3:38pm by #58, restored 3:46pm; void 10/22 (high moved to 10/23; credit 26%) | void |
| 57 | 10/21 3:10pm | META 11/13 675/665 put (timing: place at the 10/22 low ~679.69 9:57-10:51am or 12:40-1:34pm, leg up to 11/09 high ~780; strike from the app's low; credit 36% of width; spans META 10/21 report; app restored the low after #55 was voided) | $3.55 (limit $3.50, 2x) | Pushed; void 10/22 (META fell to ~656; app low now 10/23 ~635; 630/620 pays 29%) | void |
| 58 | 10/21 3:38pm | TSLA 11/04 390/400 call (timing: place at today's high ~389.62 3:23-4:00pm, leg down to 10/30 low ~363; strike from the app's high; credit 41% of width; spans TSLA 10/21 report; replaces #56) | $4.125 (limit $4.10, 2x) | Pushed; superseded 3:46pm (app moved the high back to ~397.30, so #56 applies) | superseded |
| 59 | 10/22 11:18am | QQQ 11/03 705/695 put (timing: place at the 10/23 low ~705.82 9:57-10:51am, leg up to 10/30 high ~732; strike from the app's low; credit 34% of width) | $3.36 (limit $3.35, 2x) | Pushed; superseded 10/22 2:38pm by #65 (app lowered the low to ~703.06) | superseded |
| 60 | 10/22 11:18am | GOOGL 11/06 322.5/317.5 put (timing: place at the 10/23 low ~323.44 10:51-11:46am or 12:40-1:34pm, leg up to 11/04 high ~348; strike from the app's low; credit 41% of width; spans GOOGL 10/28 report; replaces #53) | $2.05 (limit $2.05, 4x) | Pushed; superseded 10/22 2:38pm by #64 (app lowered the low to ~316.40) | superseded |
| 61 | 10/22 11:50am | TSLA 11/04 390/400 call (timing: place at the 10/23 high ~389.64 9:30-10:51am or 3:22-4:00pm, leg down to 10/30 low ~363; strike from the app's high; credit 34% of width) | $3.40 (limit $3.40, 2x) | Pushed; void 10/22 2:38pm (TSLA fell to ~376; credit 26%) | void |
| 62 | 10/22 11:50am | HOOD 11/06 93/88 put (timing: place at the 10/23 low ~93.89 12:40-1:34pm, leg up to 11/02 high ~110; strike from the app's low; credit 33% of width; spans HOOD 10/27 report) | $1.665 (limit $1.65, 4x) | Pushed; re-pushed 10/22 2:38pm at $1.87; superseded 10/26 by #67 | superseded |
| 63 | 10/22 2:38pm | META 11/13 630/620 put (timing: place at the 10/23 low ~634.84 1:34-2:28pm, leg up to 11/09 high ~736; strike from the app's low; credit 39% of width) | $3.875 (limit $3.85, 2x) | Pushed; superseded 10/26 by #69 (low moved to 10/26 ~620) | superseded |
| 64 | 10/22 2:38pm | GOOGL 11/06 315/310 put (timing: place at the 10/23 low ~316.40 10:51-11:46am or 12:40-1:34pm, leg up to 11/04 high ~337; strike from the app's low; credit 34.5% of width; spans GOOGL 10/28 report; replaces #60) | $1.725 (limit $1.70, 4x) | Pushed; re-pushed 10/23 at $1.85 and $1.95; superseded 10/26 by #66 (low moved to 10/26) | superseded |
| 65 | 10/22 2:38pm | QQQ 11/03 700/690 put (timing: place at the 10/23 low ~703.06 9:57-10:51am, leg up to 10/30 high ~728; 693P not listed, so 700/690; credit 34% of width; replaces #59) | $3.37 (limit $3.35, 2x) | Pushed; void 10/26 (low ~699.76; 695/685 pays 21%) | void |
| 66 | 10/26 9:39am | GOOGL 11/06 315/310 put (timing: place at the 10/26 low ~316.40 9:30-9:59am, 10:52-11:46am or 3:19-4:00pm, leg up to 11/04 high ~337; credit 39.5% of width; spans GOOGL 10/28 report; replaces #64) | $1.975 (limit $1.95, 4x) | Pushed; re-pushed 10:03am at $2.075, 2:38pm at $2.275 (limit $2.25); superseded 10/27 by #71 (low moved to 10/28) | superseded |
| 67 | 10/26 9:39am | HOOD 11/06 91/86 put (timing: place at the 10/26 low ~91.36 10:52-11:46am, leg up to 11/02 high ~105; credit 36% of width; spans HOOD 10/27 report; replaces #62) | $1.81 (limit $1.80, 4x) | Pushed; re-pushed 10:03am at $2.065; void 10/28 (HOOD fell through 91 after earnings; replaced by #74) | void |
| 68 | 10/26 9:39am | TSLA 11/06 397.5/407.5 call (timing: place at the 10/27 high ~397.30 10:53am-12:39pm, leg down to 11/04 low ~363; credit 34% of width) | $3.425 (limit $3.40, 2x) | Pushed; superseded 10:03am by #70 (exit low moved to 11/05; expiry 11/13) | superseded |
| 69 | 10/26 9:39am | META 11/13 620/610 put (timing: place at the 10/26 low ~620.17 11:46am-12:39pm, leg up to 11/09 high ~707; credit 34% of width; replaces #63) | $3.40 (limit $3.40, 2x) | Pushed; re-pushed 10:03am at $3.85; superseded 10/27 by #72 (low moved to 10/28) | superseded |
| 70 | 10/26 10:03am | TSLA 11/13 400/410 call (timing: place at the 10/27 high ~397.30 10:53am-12:39pm, leg down to 11/05 low ~364; 11/13 has no 397.5 strike; credit 38% of width; replaces #68) | $3.80 (limit $3.80, 2x); re-pushed 11:46am $4.025 (limit $4.00) | Pushed; void 10/27 (high moved to ~406.89, TSLA above 400; replaced by #73) | void |
| 71 | 10/27 9:46am | GOOGL 11/06 310/305 put (timing: place at the 10/28 low ~311.76 10:00-10:53am or 11:46am-12:39pm, leg up to 11/04 high ~333; credit 33% of width; spans GOOGL 10/28 report; replaces #66) | $1.65 (limit $1.65, 4x); re-pushed 10:04am $1.825 (limit $1.80) | Pushed; void 10/28 (app dropped the 10/28 low) | void |
| 72 | 10/27 9:46am | META 11/13 615/605 put (timing: place at the 10/28 low ~616.30 12:39-1:32pm, leg up to 11/09 high ~697; credit 41% of width; replaces #69) | $4.125 (limit $4.10, 2x); re-pushed 4:04pm $4.225 (limit $4.20); re-pushed 10/28 9:48am $4.425 (limit $4.40) | Pushed; void 10/28 10:44am (low moved to ~594.85, below the 615 short) | void |
| 73 | 10/27 11:46am | TSLA 11/13 410/420 call (timing: place at today's high ~406.89 11:46am-12:39pm, leg down to 11/05 low ~379; credit 40% of width; replaces #70) | $3.975 (limit $3.95, 2x) | Pushed; void 10/28 (high moved to 10/29 ~411.67, above the 410 short) | void |
| 74 | 10/28 9:48am | HOOD 11/13 88/83 put (timing: place at today's low ~88.33 10:00-10:53am or 11:46am-12:39pm, leg up to 11/09 high ~105.54; credit 37% of width; replaces #67) | $1.84 (limit $1.80, 4x) | Pushed, open | void (user retired spread alerts 10/30) |
| 75 | 10/28 2:38pm | TSLA 11/13 412.5/422.5 call (timing: place at the 10/29 high ~411.67 11:46am-1:32pm, leg down to 11/05 low ~382; credit 35% of width) | $3.50 (limit $3.50, 2x) | Pushed; void 10/29 (exit low moved to 11/16, after the 11/13 expiry; replaced by #76) | void |
| 76 | 10/29 10:09am | TSLA 11/20 415/425 call (timing: place at today's high ~411.67 11:46am-1:32pm, leg down to 11/16 low ~368; credit 33% of width; replaces #75) | $3.325 (limit $3.30, 2x); re-pushed 10:48am $3.525 (limit $3.50) | Pushed; void 10/29 12:08pm (high moved to ~418.34, above the 415 short); reinstated 2:39pm (high back to ~411.67; mid $3.50) | void (user retired spread alerts 10/30) |
| 77 | 10/30 11:42am | QQQ 11/12 690/680 put (timing: place at today's low ~692.66 10:01-11:46am, leg up to 11/10 high ~707.71; credit 33.5% of width) | $3.35 (limit $3.35, 2x) | Pushed, open | void (user retired spread alerts 10/30) |
| 78 | 10/30 12:17pm | SELL PUT HOOD 11/20 80P (timing: today's low ~82.18, leg up to 11/16 high ~103.70; premium 4.0% of strike; collateral $8,000) | $3.175 (limit $3.15, 1x) | Pushed, open; re-pushed 2:38pm $3.95 | void (exit turn moved to 11/09; see #84) |
| 79 | 10/30 12:17pm | SELL CALL TSLA 11/20 415C, uncovered (timing: Mon 11/02 high ~411.67, leg down to 11/16 low ~369; premium 2.3% of strike) | $9.70 (limit $9.70, 1x) | Pushed, open; re-pushed 3:38pm $10.00, 4:05pm $10.30 | replaced by #85 |
| 80 | 10/30 12:17pm | SELL PUT QQQ 11/12 690P (timing: today's low ~690.41, leg up to 11/10 high ~707.71; premium 1.8% of strike; collateral $69,000) | $12.675 (limit $12.65, 1x) | Pushed, open | void (strike moved to 685, see #82) |
| 81 | 10/30 2:38pm | SELL PUT META 11/13 592.5P (timing: today's low ~594.85, leg up to 11/09 high ~658.42; premium 2.0%; collateral $59,250) | $11.70 (1x) | Pushed, open | replaced by #86 |
| 82 | 10/30 2:38pm | SELL PUT QQQ 11/12 685P (timing: today's low ~685.72, leg up to 11/10 high ~707.71; premium 2.3%; collateral $68,500; replaces #80) | $15.73 (limit $15.70, 1x) | Pushed, open | expired (entry turn passed) |
| 83 | 10/30 2:38pm | SELL PUT GOOGL 11/09 272.5P (timing: today's low ~274.96, leg up to 11/05 high ~293.99; premium 1.3%; collateral $27,250) | $3.65 (1x) | Pushed, open; re-pushed 3:04pm $3.90 | expired (entry turn passed) |
| 84 | 10/30 3:38pm | SELL PUT HOOD 11/13 80P (timing: today's low ~80.78, leg up to 11/09 high ~96.17; premium 3.4%; collateral $8,000; replaces #78) | $2.755 (limit $2.75, 1x) | Pushed, open | expired (entry turn passed) |
| 85 | 11/02 10:21am | SELL CALL TSLA 11/20 415C, uncovered (timing: today's high ~411.67, leg down to 11/16 low ~372.16; premium 3.4%; replaces #79) | $14.175 (limit $14.15, 1x) | Pushed, open; 10:35am app high moved to 418.34, use 420C at $11.80; re-pushed 11:54am 420C $12.85 | replaced by #91 |
| 86 | 11/02 10:21am | SELL PUT META 11/13 592.5P (timing: today's low ~594.85, leg up to 11/09 high ~651.20; premium 1.3%; collateral $59,250; replaces #81) | $7.80 (1x) | Pushed, open; re-pushed 11:54am $9.65, 12:23pm $10.40, 2:38pm $11.40; 11/03 app moved low to 11/04 | expired (entry turn passed) |
| 87 | 11/02 2:38pm | SELL PUT HOOD 11/13 81P (timing: tomorrow's low ~81.84, leg up to 11/09 high ~94.95; premium 3.6%; collateral $8,100) | $2.945 (limit $2.95, 1x) | Pushed, open | replaced by #90 |
| 88 | 11/02 2:38pm | SELL PUT QQQ 11/12 680P (timing: tomorrow's low ~682.08, leg up to 11/10 high ~707.29; premium 1.8%; collateral $68,000) | $12.38 (1x) | Pushed, open; re-pushed 3:38pm $13.52; 3:46pm low moved to 679.11, use 675P at $10.87 | expired (entry turn passed) |
| 89 | 11/02 3:04pm | SELL PUT GOOGL 11/13 272.5P (timing: tomorrow's low ~274.96, leg up to 11/09 high ~296.66; premium 1.0%; collateral $27,250) | $2.765 (limit $2.77, 1x) | Pushed, open; voided 3:38pm, reinstated 3:46pm at $3.50; re-pushed 11/03 9:38am $3.85, 10:38am $4.15 | expired (entry turn passed) |
| 90 | 11/03 9:38am | SELL PUT HOOD 11/20 80P (timing: Wed 11/04 low ~81.84, leg up to 11/16 high ~100.51; premium 3.9%; collateral $8,000; replaces #87) | $3.10 (1x) | Pushed, open; void 12:16pm, reinstated 2:38pm ($2.85, no re-push), void again 3:05pm (11/04 low dropped again) | void |
| 91 | 11/03 9:38am | SELL CALL TSLA 11/27 420C, uncovered (timing: Wed 11/04 high ~418.34, leg down to 11/23 low ~370.24; premium 2.8%; replaces #85) | $11.875 (limit $11.90, 1x) | Pushed, open; 9:47am exit low back to 11/16, use 11/20 420C $9.58; void 3:47pm (app dropped the 11/04 high), reinstated 4:04pm (high restored; 420C $7.70, no re-push) | expired (entry turn passed) |
| 92 | 11/05 9:39am | SELL PUT QQQ 11/27 675P (timing: Fri 11/06 low ~678.97, leg up to 11/23 high ~707.71; premium 2.4%; collateral $67,500; QQQ already 674.93) | $16.04 (1x) | Pushed, open; replaced 9:47am by #93 (11/06 low moved to ~661.73) | replaced |
| 93 | 11/05 9:47am | SELL PUT QQQ 11/27 660P (timing: Fri 11/06 low ~661.73, leg up to 11/23 high ~700.72; premium 1.9%; collateral $66,000; replaces #92) | $12.56 (1x) | Pushed, open; re-pushed 10:39am $20.02 (QQQ 659.47, below strike); void 11:47am (app dropped the 11/06 low) | void |
| 94 | 11/05 9:47am | SELL PUT META 11/20 590P (timing: Fri 11/06 low ~594.85 at 9:30am, leg up to 11/17 high ~674.01; premium 1.7%; collateral $59,000) | $10.25 (1x) | Pushed, open; re-pushed 10:39am $21.23 (META 593.22); replaced 11:47am by #97 (11/06 low moved to ~582.63) | replaced |
| 95 | 11/05 9:47am | SELL PUT HOOD 11/20 80P (timing: Fri 11/06 low ~81.84, leg up to 11/16 high ~97.14; premium 4.8%; collateral $8,000) | $3.85 (1x) | Pushed, open; replaced 10:39am by #96 (11/06 low moved to ~77.35) | replaced |
| 96 | 11/05 10:39am | SELL PUT HOOD 11/20 75P (timing: Fri 11/06 low ~77.35, leg up to 11/16 high ~94.13; premium 4.6%; collateral $7,500; replaces #95) | $3.43 (1x) | Pushed, open; void 11:47am (app dropped the 11/06 low), reinstated 12:16pm (low ~75.36 restored; $3.55, no re-push); re-pushed 2:38pm $3.78; void 4:05pm (11/06 low dropped again) | void |
| 97 | 11/05 11:47am | SELL PUT META 11/20 580P (timing: Fri 11/06 low ~582.63 at 9:30am, leg up to 11/17 high ~663.78; premium 2.3%; collateral $58,000; replaces #94) | $13.53 (limit $13.50, 1x) | Pushed, open; re-pushed 2:38pm $14.45 (exit high now 11/18); 11/06: low moved to Mon 11/09 9:30am; void 11/06 9:46am (app dropped the low; next turn 11/20 high) | void |
| 98 | 11/05 12:16pm | SELL PUT QQQ 11/27 645P (timing: Fri 11/06 low ~646.17, leg up to 11/19 high ~686.21; premium 2.5%; collateral $64,500) | $16.33 (1x) | Pushed, open; re-pushed 2:38pm $17.85, 3:37pm $18.50, 3:46pm $18.79, 4:05pm $21.06; void 11/06 9:38am (app dropped the 11/06 low) | void |
| 99 | 11/09 9:38am | SELL PUT TSLA 11/27 335P (timing: Tue 11/10 low ~337.47, leg up to 11/23 high ~384.14; premium 1.6%; collateral $33,500) | $5.40 (1x) | Pushed, open; void 11/10 9:37am (app dropped the 11/10 low; next turn 11/19 high; mid $3.15) | void |
| 100 | 11/13 10:39am | SELL PUT HOOD 11/27 75P (timing: Mon 11/16 low ~75.36, leg up to 11/23 high ~89.41; premium 4.0%; collateral $7,500) | $3.00 (1x) | Pushed, open; void 11/13 2:37pm (app flipped 11/16 to a high ~86.92; mid $2.33; reinstated 3:04pm when the app flipped back to a low; mid $2.38); void 11/16 9:38am (app moved the 11/16 low to ~72.34; see #102) | void |
| 101 | 11/13 2:37pm | SELL CALL HOOD 11/27 87C (timing: Mon 11/16 high ~86.92, leg down to 11/23 low ~72.34; premium 1.3%; covered by Individual 700 sh) | $1.10 (1x) | Pushed, open; void 11/13 3:04pm (app flipped 11/16 back to a low; mid $1.08) | void |
| 102 | 11/16 9:38am | SELL PUT HOOD 11/27 72P (timing: today's low ~72.34 12:30-1:19pm, leg up to 11/23 high ~84.35; premium 3.2%; collateral $7,200; replaces #100) | $2.27 (1x) | Pushed, open; re-pushed 10:38am $3.05 (HOOD 73.40); void 2:37pm (app moved the low to ~71.48; see #103) | void |
| 103 | 11/16 2:37pm | SELL PUT HOOD 11/27 71P (timing: today's low ~71.48, leg up to 11/23 high ~83.49; premium 4.7%; collateral $7,100; replaces #102) | $3.35 (1x) | Pushed, open; void 3:04pm (app moved the low to ~69.08; see #104) | void |
| 104 | 11/16 3:04pm | SELL PUT HOOD 11/27 69P (timing: today's low ~69.08, leg up to 11/23 high ~80.80; premium 3.4%; collateral $6,900; replaces #103) | $2.37 (1x) | Pushed, open | expired (entry turn passed; see #105) |
| 105 | 11/17 9:38am | SELL PUT HOOD 12/04 69P (timing: Wed 11/18 low ~69.08, leg up to 12/02 high ~87.56; premium 5.2%; collateral $6,900) | $3.58 (limit $3.55, 1x) | Pushed, open; re-pushed 10:38am $4.20 (HOOD 69.48); void 11:46am (app cut the 11/18 low to ~65.22; see #106) | void |
| 106 | 11/17 11:46am | SELL PUT HOOD 12/04 65P (timing: Wed 11/18 low ~65.22, leg up to 12/02 high ~83.75; premium 5.3%; collateral $6,500; replaces #105) | $3.48 (limit $3.45, 1x) | Pushed, open; 11/18 9:37am app moved the low to Thu 11/19 12:30-1:19pm (~65.22), 12/02 high ~82.35; void 11/19 9:37am (app dropped the 11/19 low; next turn 11/26 high ~86.39) | void |
| 107 | 11/18 9:37am | SELL CALL TSLA 11/30 407.5C (timing: Thu 11/19 high ~405.21, leg down to 11/25 low ~371.48; premium 1.2%; uncovered) | $4.80 (limit $4.80, 1x) | Pushed, open; void 11/19 9:37am (app raised the 11/19 high to ~412.61; 415C mid $3.80 below 1%, no replacement) | void |
| 108 | 11/19 9:46am | SELL CALL TSLA 11/30 407.5C (timing: today's high ~405.21 restored by app, leg down to 11/25 low ~377.21; premium 1.1%; uncovered; reinstates #107) | $4.50 (limit $4.50, 1x) | Pushed, open; void 10:37am (app dropped today's high; next turn 11/27 low ~358) | void |
| 109 | 11/19 9:46am | SELL CALL META 12/02 650C (timing: Fri 11/20 high ~649.75, leg down to 11/27 low ~595.97; premium 1.3%; uncovered) | $8.58 (limit $8.55, 1x) | Pushed, open; void 12:17pm (app flipped META's 11/20 turn to a low ~582.63) | void |
| 110 | 11/19 12:17pm | SELL PUT HOOD 12/04 65P (timing: Fri 11/20 low ~65.22, leg up to 12/02 high ~79.82; premium 3.7%; collateral $6,500) | $2.42 (limit $2.40, 1x) | Pushed, open; void 2:37pm (app dropped the 11/20 low); reinstated 3:04pm (low restored, mid $2.41); re-pushed 11/20 9:37am at $2.73, 9:46am at $3.13 and 10:37am at $3.65 (limit $3.65); void 11/20 12:16pm (app lowered the low to ~63.90; replaced by #116) | void |
| 111 | 11/19 2:37pm | SELL PUT META 12/02 580P (timing: Fri 11/20 low ~582.63, leg up to 11/27 high ~634.62; premium 1.7%; collateral $58,000) | $9.90 (limit $9.90, 1x) | Pushed, open; re-pushed 3:04pm at $10.75 and 3:37pm at $12.05; void 11/20 9:37am (app cut the low to ~566.98; replaced by #112) | void |
| 112 | 11/20 9:37am | SELL PUT META 12/02 565P (timing: today's low ~566.98, leg up to 11/27 high ~612.75; premium 2.4%; collateral $56,500; replaces #111) | $13.83 (limit $13.80, 1x) | Pushed, open; void 9:46am (app moved the exit high to 12/03; replaced by #114) | void |
| 113 | 11/20 9:37am | SELL PUT QQQ 12/11 615P (timing: Mon 11/23 low ~617.28, leg up to 12/07 high ~661.73; premium 2.2%; collateral $61,500) | $13.66 (limit $13.65, 1x) | Pushed, open; void 10:37am (app raised the 11/23 low to ~632.59; replaced by #115); reinstated and re-pushed 11:45am at $18.88 (limit $18.85) and 12:16pm at $19.80 and 2:37pm at $23.29 (limit $23.25) ; void 3:37pm (replaced by #117) | void |
| 114 | 11/20 9:46am | SELL PUT META 12/11 565P (timing: today's low ~566.98, leg up to 12/03 high ~634.01; premium 3.3%; collateral $56,500; replaces #112) | $18.83 (limit $18.80, 1x) | Pushed, open; re-pushed 10:37am at $20.63 (limit $20.60) and 11:45am at $22.80 and 2:37pm at $26.48 (limit $26.45) ; void 3:37pm (replaced by #118) | void |
| 115 | 11/20 10:37am | SELL PUT QQQ 12/11 630P (timing: Mon 11/23 low ~632.59, leg up to 12/07 high ~681.09; premium 3.4%; collateral $63,000; at the money; replaces #113) | $21.22 (limit $21.20, 1x) | Pushed, open; void 11:45am (app put the 11/23 low back at ~617.28; #113 reinstated) | void |
| 116 | 11/20 12:16pm | SELL PUT HOOD 12/04 63P (timing: today's low ~63.90, leg up to 12/02 high ~78.35; premium 5.5%; collateral $6,300; replaces #110) | $3.45 (limit $3.45, 1x) | Pushed, open; re-pushed 2:37pm at $4.30 (limit $4.30); void 3:46pm (app lowered the low to ~61.84; replaced by #119) | void |
| 117 | 11/20 3:37pm | SELL PUT QQQ 12/11 610P (timing: Mon 11/23 low ~611.45, leg up to 12/07 high ~647.05; premium 4.0%; collateral $61,000; at the money; replaces #113) | $24.66 (limit $24.65, 1x) | Pushed, open; void 11/23 9:37am (QQQ gapped to ~649; app dropped the 11/23 low) | void |
| 118 | 11/20 3:37pm | SELL PUT META 12/11 560P (timing: today's low ~560.08, leg up to 12/03 high ~631.93; premium 4.9%; collateral $56,000; at the money; replaces #114) | $27.35 (limit $27.35, 1x) | Pushed, open; void 3:46pm (app lowered the low to ~541.86; replaced by #120) | void |
| 119 | 11/20 3:46pm | SELL PUT HOOD 12/04 61P (timing: today's low ~61.84, leg up to 12/02 high ~76.50; premium 6.0%; collateral $6,100; replaces #116) | $3.65 (limit $3.65, 1x) | Pushed, open; entry turn passed, not taken | expired |
| 120 | 11/20 3:46pm | SELL PUT META 12/11 540P (timing: today's low ~541.86, leg up to 12/03 high ~612.34; premium 3.4%; collateral $54,000; replaces #118) | $18.53 (limit $18.50, 1x) | Pushed, open; entry turn passed, not taken | expired |
| 121 | 11/24 11:46am | SELL PUT HOOD 12/04 61P (timing: Wed 11/25 low ~61.63, leg up to 12/02 high ~73.88; premium 3.6%; collateral $6,100) | $2.20 (limit $2.20, 1x) | Pushed, open; void 12:16pm (app dropped the 11/25 low) | void |
| 122 | 11/25 9:37am | SELL PUT HOOD 12/04 61P (timing: 11/26 low ~61.63 on the holiday, leg up to 12/02 high ~72.21; premium 4.7%; collateral $6,100; re-alert of #121, mid +$0.65) | $2.84 (limit $2.84, 1x) | Pushed, open; re-pushed 9:45am at $3.15 (limit $3.15); void 2:37pm (app dropped the 11/26 low) | void |
| 123 | 11/25 9:37am | SELL PUT META 12/11 557.5P (timing: 11/26 low ~557.56 on the holiday, leg up to 12/08 high ~622.73; premium 3.1%; collateral $55,750) | $17.28 (limit $17.25, 1x) | Pushed, open; re-pushed 9:45am at $20.23 (limit $20.20); void 12:15pm (app dropped the 11/26 low) | void |
| 124 | 11/30 12:15pm | SELL CALL HOOD 12/18 73C (timing: 12/01 high ~72.34, leg down to 12/10 low ~59.20; premium 3.6%; covered by Individual's 700 HOOD) | $2.62 (limit $2.62, 1x) | Pushed, open; superseded 12/01 9:37am by #125 (app high moved to ~80.78; HOOD 72.97, mid $4.45) | superseded |
| 125 | 12/01 9:37am | SELL CALL HOOD 12/24 81C (timing: today's high ~80.78, leg down to 12/21 low ~65.22; premium 2.6%; covered by Individual's 700 HOOD; replaces #124) | $2.09 (limit $2.05, 1x) | Pushed, open; superseded 9:45am by #126 (app cut the high to ~76.11; HOOD 74.00, mid $2.40) | superseded |
| 126 | 12/01 9:45am | SELL CALL HOOD 12/24 77C (timing: today's high ~76.11, leg down to 12/21 low ~61.89; premium 4.9%; covered by Individual's 700 HOOD; replaces #125) | $3.75 (limit $3.70, 1x) | Pushed, open | retired 12/1 (rules changed) |
| 127 | 12/01 10:37am | SELL CALL QQQ 12/09 668C (timing: Wed 12/02 high ~667.99 2:07-2:54pm, leg down to Mon 12/07 low ~636.74; premium 1.27%; uncovered) | $8.47 (limit $8.45, 1x) | Pushed, open | retired 12/1 (rules changed) |
| 128 | 12/01 11:51am | SELL CALL GOOGL 12/31 315C (pop rule: up 9.5% in 3 sessions; premium 1.74% of strike; uncovered) | $5.47 (limit $5.45, 1x) | Pushed, open until 12/04 | replaced by #133 (better price) |
| 129 | 12/01 11:51am | SELL CALL HOOD 12/31 79C (pop rule: up 14.8% in 3 sessions; premium 4.94% of strike; covered) | $3.90 (limit $3.90, 1x) | Pushed, open until 12/04 | expired 12/3 (pop gone) |
| 130 | 12/01 11:51am | SELL CALL TSLA 12/31 445C (pop rule: up 11.7% in 3 sessions; premium 2.85% of strike; uncovered) | $12.68 (limit $12.65, 1x) | Pushed, open until 12/04 | expired 12/2 (pop gone) |
| 131 | 12/01 11:51am | SELL CALL QQQ 12/31 695C (pop rule: up 5.4% in 3 sessions; premium 1.02% of strike; uncovered) | $7.05 (limit $7.05, 1x) | Pushed, open until 12/04 | expired 12/2 (pop gone) |
| 132 | 12/01 11:51am | SELL CALL META 12/31 680C (pop rule: up 6.6% in 3 sessions; premium 2.52% of strike; uncovered) | $17.15 (limit $17.15, 1x) | Pushed, open until 12/04 | expired 12/2 (pop gone) |
| 133 | 12/01 2:37pm | SELL CALL GOOGL 12/31 315C (pop rule: up 9.7% in 3 sessions; premium 1.88% of strike; uncovered; replaces #128, mid +$0.45) | $5.93 (limit $5.90, 1x) | Pushed, open until 12/04 | expired 12/3 (pop gone) |
| 134 | 12/02 10:37am | SELL CALL TSLA 12/31 445C (pop rule: up 6.0% in 3 sessions; premium 2.87% of strike; uncovered) | $12.78 (limit $12.75, 1x) | Pushed, open until 12/07 | replaced by #135 (better price) |
| 135 | 12/02 2:37pm | SELL CALL TSLA 12/31 445C (pop rule: up 6.5% in 3 sessions; premium 2.99% of strike; uncovered; replaces #134, mid +$0.55) | $13.33 (limit $13.30, 1x) | Pushed, open until 12/07 | replaced by #136 (better price) |
| 136 | 12/02 3:04pm | SELL CALL TSLA 12/31 445C (pop rule: up 6.8% in 3 sessions; premium 3.11% of strike; uncovered; replaces #135, mid +$0.50) | $13.83 (limit $13.80, 1x) | Pushed, open until 12/07 | expired 12/3 (pop gone) |
| 137 | 12/03 9:37am | SELL PUT HOOD 12/31 68P (dip rule: 6.0% below the 10-day high $75.87; premium 5.77% of strike; collateral $6,800) | $3.93 (limit $3.90, 1x) | Pushed, open until 12/08 | expired 12/3 10:37am (dip gone) |
| 138 | 12/03 10:37am | SELL PUT META 12/31 600P (dip rule: 4.0% below the 10-day high $655.75; premium 2.47% of strike; collateral $60,000) | $14.80 (limit $14.80, 1x) | Pushed, open until 12/08 | expired 12/3 11:45am (dip gone) |
| 139 | 12/03 2:37pm | SELL PUT HOOD 12/31 69P (dip rule again: 4.3% below the 10-day high $75.87; premium 5.29% of strike; collateral $6,900) | $3.65 (limit $3.65, 1x) | Pushed, open until 12/08 | expired 12/3 3:37pm (dip gone) |
| 140 | 12/03 2:37pm | SELL PUT META 12/31 600P (dip rule again: 4.0% below the 10-day high $655.75; premium 2.39% of strike; collateral $60,000) | $14.33 (limit $14.30, 1x) | Pushed, open until 12/08 | expired 12/3 3:37pm (dip gone) |
| 141 | 12/03 4:03pm | SELL PUT META 12/31 600P (dip rule at the close: 4.3% below the 10-day high $655.75; premium 2.44% of strike; collateral $60,000) | $14.63 (limit $14.60, 1x) | Pushed, open until 12/08 | expired 12/4 9:37am (dip gone) |
| 142 | 12/04 9:37am | SELL PUT HOOD 12/31 69P (dip rule: 5.2% below the 10-day high $75.87; premium 5.47% of strike; collateral $6,900) | $3.78 (limit $3.80, 1x) | Pushed, open until 12/09 | replaced by #145 (better price) |
| 143 | 12/04 10:37am | SELL PUT GOOGL 12/31 275P (dip rule: 4.8% below the 10-day high $301.68; premium 2.20% of strike; collateral $27,500) | $6.05 (limit $6.05, 1x) | Pushed, open until 12/09 | replaced by #149 (better price) |
| 144 | 12/04 10:37am | SELL PUT TSLA 12/31 390P (dip rule: 4.6% below the 10-day high $430.50; premium 3.12% of strike; collateral $39,000) | $12.15 (limit $12.15, 1x) | Pushed, open until 12/09 | expired 12/4 11:45am (dip gone) |
| 145 | 12/04 10:37am | SELL PUT HOOD 12/31 67P (dip rule: 7.9% below the 10-day high $75.87; premium 5.78% of strike; collateral $6,700; replaces #142, 69P mid +$0.98) | $3.88 (limit $3.90, 1x) | Pushed, open until 12/09 | replaced by #152 (better price) |
| 146 | 12/04 12:15pm | SELL PUT TSLA 12/31 395P (dip rule again: 4.1% below the 10-day high $430.50; premium 3.15% of strike; collateral $39,500) | $12.43 (limit $12.45, 1x) | Pushed, open until 12/09 | replaced by #148 (better price) |
| 147 | 12/04 2:37pm | SELL PUT META 12/31 600P (dip rule again: 4.3% below the 10-day high $655.75; premium 2.58% of strike; collateral $60,000) | $15.45 (limit $15.45, 1x) | Pushed, open until 12/09 | replaced by #151 (better price) |
| 148 | 12/04 2:37pm | SELL PUT TSLA 12/31 395P (dip rule: 4.3% below the 10-day high $430.50; premium 3.33% of strike; collateral $39,500; replaces #146, mid +$0.73) | $13.15 (limit $13.15, 1x) | Pushed, open until 12/09 | replaced by #150 (better price) |
| 149 | 12/04 3:03pm | SELL PUT GOOGL 12/31 270P (dip rule: 6.0% below the 10-day high $301.68; premium 1.94% of strike; collateral $27,000; replaces #143, 275P mid +$0.58) | $5.23 (limit $5.25, 1x) | Pushed, open until 12/09 | expired (condition gone 12/7) |
| 150 | 12/04 3:03pm | SELL PUT TSLA 12/31 390P (dip rule: 4.9% below the 10-day high $430.50; premium 3.13% of strike; collateral $39,000; replaces #148, 395P mid +$0.78) | $12.20 (limit $12.20, 1x) | Pushed, open until 12/09 | replaced by #154 (better price) |
| 151 | 12/04 3:03pm | SELL PUT META 12/31 595P (dip rule: 4.8% below the 10-day high $655.75; premium 2.54% of strike; collateral $59,500; replaces #147, 600P mid +$1.20) | $15.10 (limit $15.10, 1x) | Pushed, open until 12/09 | replaced by #153 (better price) |
| 152 | 12/04 3:37pm | SELL PUT HOOD 12/31 66P (dip rule: 8.7% below the 10-day high $75.87; premium 6.02% of strike; collateral $6,600; replaces #145, 67P mid +$0.68) | $3.975 (limit $4.00, 1x) | Pushed, open until 12/09 | replaced by #155 (better price) |
| 153 | 12/04 3:37pm | SELL PUT META 12/31 600P (dip rule: 4.7% below the 10-day high $655.75; premium 2.85% of strike; collateral $60,000; replaces #151, 595P mid +$0.35) | $17.10 (limit $17.10, 1x) | Pushed, open until 12/09 | expired (condition gone 12/7) |
| 154 | 12/04 4:03pm | SELL PUT TSLA 12/31 390P (dip rule: 4.6% below the 10-day high $430.50; premium 3.20% of strike; collateral $39,000; replaces #150, same strike, mid +$0.28) | $12.475 (limit $12.50, 1x) | Pushed, open until 12/09 | replaced by #156 (better price) |
| 155 | 12/07 9:37am | SELL PUT HOOD 1/8 64P (dip rule: 11.0% below the 10-day high $75.87; premium 6.33% of strike; collateral $6,400; replaces #152) | $4.05 (limit $4.05, 1x) | Pushed, open until 12/10 | expired (condition gone 12/9 3:03pm) |
| 156 | 12/07 9:37am | SELL PUT TSLA 1/8 345P (dip rule: 16.3% below the 10-day high $430.50; premium 4.26% of strike; collateral $34,500; replaces #154) | $14.70 (limit $14.70, 1x) | Pushed, open until 12/10 | replaced by #164 (better price) |
| 157 | 12/07 9:37am | SELL PUT QQQ 1/8 618P (dip rule: 4.6% below the 10-day high $675.47; premium 2.03% of strike; collateral $61,800) | $12.525 (limit $12.53, 1x) | Pushed, open until 12/10 | replaced by #160 (better price) |
| 158 | 12/07 9:46am | SELL PUT GOOGL 1/8 275P (dip rule: 4.0% below the 10-day high $301.68; premium 2.30% of strike; collateral $27,500) | $6.325 (limit $6.35, 1x) | Pushed, open until 12/10 | expired (condition gone 10:37am) |
| 159 | 12/07 11:45am | SELL PUT GOOGL 1/8 275P (dip rule: 4.2% below the 10-day high $301.68; premium 2.51% of strike; collateral $27,500) | $6.90 (limit $6.90, 1x) | Pushed, open until 12/10 | replaced by #162 (better price) |
| 160 | 12/07 11:45am | SELL PUT QQQ 1/8 617P (dip rule: 4.8% below the 10-day high $675.47; premium 2.06% of strike; collateral $61,700; replaces #157) | $12.705 (limit $12.71, 1x) | Pushed, open until 12/10 | replaced by #161 (better price) |
| 161 | 12/07 2:37pm | SELL PUT QQQ 1/8 616P (dip rule: 4.9% below the 10-day high $675.47; premium 2.08% of strike; collateral $61,600; replaces #160) | $12.785 (limit $12.79, 1x) | Pushed, open until 12/10 | expired (condition gone 12/8) |
| 162 | 12/07 3:37pm | SELL PUT GOOGL 1/8 275P (dip rule: 4.6% below the 10-day high $301.68; premium 2.62% of strike; collateral $27,500; replaces #159, same strike, mid +$0.30) | $7.20 (limit $7.20, 1x) | Pushed, open until 12/10 | replaced by #167 (better price) |
| 163 | 12/08 9:37am | SELL CALL META 1/8 690C (pop rule: up 5.7% from the 12/3 close $627.51; premium 3.21% of strike; uncovered: existing META shares already cover the open 650C calls) | $22.175 (limit $22.20, 1x) | Pushed, open until 12/11 | replaced by #165 (better price) |
| 164 | 12/08 9:37am | SELL PUT TSLA 1/8 340P (dip rule: 17.3% below the 10-day high $430.50; premium 3.94% of strike; collateral $34,000; replaces #156) | $13.40 (limit $13.40, 1x) | Pushed, open until 12/11 | replaced by #172 (better price) |
| 165 | 12/08 9:46am | SELL CALL META 1/8 695C (pop rule: up 6.4% from the 12/3 close $627.51; premium 3.19% of strike; uncovered; replaces #163) | $22.20 (limit $22.20, 1x) | Pushed, open until 12/11 | expired (condition gone 12/9 10:37am) |
| 166 | 12/08 10:37am | SELL PUT QQQ 1/8 620P (dip rule: 4.4% below the 10-day high $675.47; premium 1.90% of strike; collateral $62,000) | $11.80 (limit $11.80, 1x) | Pushed, open until 12/11 | expired (condition gone 2:37pm) |
| 167 | 12/08 10:37am | SELL PUT GOOGL 1/8 270P (dip rule: 5.4% below the 10-day high $301.68; premium 2.21% of strike; collateral $27,000; replaces #162) | $5.975 (limit $6.00, 1x) | Pushed, open until 12/11 | replaced by #168 (better price) |
| 168 | 12/08 11:45am | SELL PUT GOOGL 1/8 270P (dip rule: 5.5% below the 10-day high $301.68; premium 2.37% of strike; collateral $27,000; replaces #167, same strike, mid +$0.43) | $6.40 (limit $6.40, 1x) | Pushed, open until 12/11 | replaced by #169 (better price) |
| 169 | 12/09 10:37am | SELL PUT GOOGL 1/8 270P (dip rule: 6.4% below the 10-day high $301.68; premium 2.50% of strike; collateral $27,000; replaces #168, same strike, mid +$0.35) | $6.75 (limit $6.75, 1x) | Pushed, open until 12/14 | replaced by #171 (better price) |
| 170 | 12/09 2:37pm | SELL PUT QQQ 1/8 621P (dip rule: 4.2% below the 10-day high $675.47; premium 1.77% of strike; collateral $62,100) | $11.00 (limit $11.00, 1x) | Pushed, open until 12/14 | expired (condition gone 12/9 3:03pm) |
| 171 | 12/09 2:37pm | SELL PUT GOOGL 1/8 265P (dip rule: 7.1% below the 10-day high $301.68; premium 2.23% of strike; collateral $26,500; replaces #169, 270P mid +$0.93) | $5.90 (limit $5.90, 1x) | Pushed, open until 12/14 | replaced by #175 (better price) |
| 172 | 12/09 2:37pm | SELL PUT TSLA 1/8 335P (dip rule: 18.1% below the 10-day high $430.50; premium 3.60% of strike; collateral $33,500; replaces #164, 340P mid +$0.58) | $12.075 (limit $12.10, 1x) | Pushed, open until 12/14 | replaced by #176 (better price) |
| 173 | 12/09 3:37pm | SELL PUT QQQ 1/8 618P (dip rule: 4.7% below the 10-day high $675.47; premium 1.89% of strike; collateral $61,800) | $11.655 (limit $11.66, 1x) | Pushed, open until 12/14 | expired (condition gone 12/9 3:45pm) |
| 174 | 12/09 3:37pm | SELL PUT HOOD 1/8 69P (dip rule: 4.3% below the 10-day high $75.87; premium 5.69% of strike; collateral $6,900, fits Agentic) | $3.925 (limit $3.95, 1x) | Pushed, open until 12/14 | expired (condition gone 12/9 3:45pm) |
| 175 | 12/09 3:37pm | SELL PUT GOOGL 1/8 265P (dip rule: 7.4% below the 10-day high $301.68; premium 2.37% of strike; collateral $26,500; replaces #171, same strike, mid +$0.38) | $6.275 (limit $6.30, 1x) | Pushed, open until 12/14 | replaced by #181 (better price) |
| 176 | 12/09 3:37pm | SELL PUT TSLA 1/8 330P (dip rule: 19.0% below the 10-day high $430.50; premium 3.53% of strike; collateral $33,000; replaces #172, 335P mid +$1.25; user has $20 GTC orders on this contract) | $11.65 (limit $11.65, 1x) | Pushed, open until 12/14 | replaced by #188 (better price) |
| 177 | 12/10 9:37am | SELL CALL HOOD 1/8 77C (pop rule: up 7.0% from the 12/7 close $69.09; premium 5.49% of strike; covered by the Individual 700 HOOD) | $4.225 (limit $4.25, 1x) | Pushed, open until 12/15 | replaced by #178 (better price) |
| 178 | 12/10 9:45am | SELL CALL HOOD 1/8 78C (pop rule: up 8.1% from the 12/7 close $69.09; premium 5.19% of strike; covered by the Individual 700 HOOD; replaces #177, 77C mid +$0.40) | $4.05 (limit $4.05, 1x) | Pushed, open until 12/15 | expired (condition gone 12/10 10:37am) |
| 179 | 12/10 10:37am | SELL PUT HOOD 1/8 68P (dip rule: 6.3% below the 10-day high $75.87; premium 5.33% of strike; collateral $6,800, fits Agentic) | $3.625 (limit $3.65, 1x) | Pushed, open until 12/15 | replaced by #182 (better price) |
| 180 | 12/10 10:37am | SELL PUT QQQ 1/8 617P (dip rule: 4.7% below the 10-day high $675.47; premium 1.82% of strike; collateral $61,700) | $11.255 (limit $11.26, 1x) | Pushed, open until 12/15 | replaced by #183 (better price) |
| 181 | 12/10 10:37am | SELL PUT GOOGL 1/8 260P (dip rule: 8.6% below the 10-day high $301.68; premium 2.07% of strike; collateral $26,000; replaces #175, 265P mid +$0.60) | $5.375 (limit $5.40, 1x) | Pushed, open until 12/15 | replaced by #184 (better price) |
| 182 | 12/10 11:45am | SELL PUT HOOD 1/8 67P (dip rule: 7.2% below the 10-day high $75.87; premium 5.67% of strike; collateral $6,700, fits Agentic; replaces #179) | $3.80 (limit $3.80, 1x) | Pushed, open until 12/15 | replaced by #185 (better price) |
| 183 | 12/10 11:45am | SELL PUT QQQ 1/8 614P (dip rule: 5.3% below the 10-day high $675.47; premium 1.98% of strike; collateral $61,400; replaces #180) | $12.175 (limit $12.18, 1x) | Pushed, open until 12/15 | replaced by #186 (better price) |
| 184 | 12/10 11:45am | SELL PUT GOOGL 1/8 260P (dip rule: 9.2% below the 10-day high $301.68; premium 2.32% of strike; collateral $26,000; replaces #181, same strike) | $6.025 (limit $6.05, 1x) | Pushed, open until 12/15 | replaced by #187 (better price) |
| 185 | 12/10 2:32pm | SELL PUT HOOD 1/8 67P (dip rule: 7.4% below the 10-day high $75.87; premium 6.04% of strike; collateral $6,700, fits Agentic; replaces #182) | $4.05 (limit $4.05, 1x) | Pushed, open until 12/15 | replaced: better price (#192) |
| 186 | 12/10 2:32pm | SELL PUT QQQ 1/8 611P (dip rule: 5.8% below the 10-day high $675.47; premium 2.01% of strike; collateral $61,100; replaces #183) | $12.265 (limit $12.27, 1x) | Pushed, open until 12/15 | replaced by #189 (better price) |
| 187 | 12/10 2:32pm | SELL PUT GOOGL 1/8 260P (dip rule: 9.6% below the 10-day high $301.68; premium 2.54% of strike; collateral $26,000; replaces #184) | $6.60 (limit $6.60, 1x) | Pushed, open until 12/15 | replaced by #190 (better price) |
| 188 | 12/10 2:32pm | SELL PUT TSLA 1/8 330P (dip rule: 19.4% below the 10-day high $430.50; premium 3.61% of strike; collateral $33,000; replaces #176) | $11.925 (limit $11.95, 1x) | Pushed, open until 12/15 | pending |
| 189 | 12/10 3:03pm | SELL PUT QQQ 1/8 609P (dip rule: 6.0% below the 10-day high $675.47; premium 2.04% of strike; collateral $60,900; replaces #186) | $12.43 (limit $12.43, 1x) | Pushed, open until 12/15 | replaced by #191 (better price) |
| 190 | 12/10 3:03pm | SELL PUT GOOGL 1/8 260P (dip rule: 10.0% below the 10-day high $301.68; premium 2.66% of strike; collateral $26,000; replaces #187) | $6.925 (limit $6.95, 1x) | Pushed, open until 12/15 | replaced: better price (#193) |
| 191 | 12/10 4:03pm | SELL PUT QQQ 1/8 607P (dip rule: 6.4% below the 10-day high $675.47; premium 2.14% of strike; collateral $60,700; replaces #189) | $12.96 (limit $12.96, 1x) | Pushed, open until 12/15 | expired: condition gone (12/14) |
| 192 | 12/11 9:32am | SELL PUT HOOD 1/8 65P (dip rule: 10.6% below the 10-day high $75.87; premium 6.27% of strike; collateral $6,500; replaces #185) | $4.075 (limit $4.10, 1x) | Pushed, open until 12/16 | replaced: better price (#205) |
| 193 | 12/11 9:32am | SELL PUT GOOGL 1/8 255P (dip rule: 11.0% below the 10-day high $301.68; premium 2.45% of strike; collateral $25,500; replaces #190) | $6.25 (limit $6.25, 1x) | Pushed, open until 12/16 | replaced: better price (#194) |
| 194 | 12/11 9:45am | SELL PUT GOOGL 1/8 250P (dip rule: 12.1% below the 10-day high $301.68; premium 2.22% of strike; collateral $25,000; replaces #193) | $5.55 (limit $5.55, 1x) | Pushed, open until 12/16 | pending |
| 195 | 12/14 9:32am | SELL CALL META 1/15 715C (pop rule: 5.4% above the 12/9 close $651.17; premium 3.19% of strike; uncovered: META shares already cover the 650C) | $22.825 (limit $22.85, 1x) | Pushed, open until 12/17 | replaced: better price (#196) |
| 196 | 12/14 9:45am | SELL CALL META 1/15 720C (pop rule: 5.8% above the 12/9 close $651.17; premium 2.98% of strike; uncovered; replaces #195) | $21.475 (limit $21.50, 1x) | Pushed, open until 12/17 | expired: condition gone (12/14) |
| 197 | 12/14 10:32am | SELL PUT QQQ 1/15 620P (dip rule: 4.1% below the 10-day high $675.47; premium 1.69% of strike; collateral $62,000) | $10.505 (limit $10.51, 1x) | Pushed, open until 12/17 | replaced: better price (#198) |
| 198 | 12/14 11:45am | SELL PUT QQQ 1/15 615P (dip rule: 5.0% below the 10-day high $675.47; premium 1.82% of strike; collateral $61,500; replaces #197) | $11.185 (limit $11.19, 1x) | Pushed, open until 12/17 | replaced: better price (#199) |
| 199 | 12/14 12:15pm | SELL PUT QQQ 1/15 610P (dip rule: 5.5% below the 10-day high $675.47; premium 1.81% of strike; collateral $61,000; replaces #198) | $11.035 (limit $11.04, 1x) | Pushed, open until 12/17 | replaced: better price (#200) |
| 200 | 12/14 3:32pm | SELL PUT QQQ 1/15 610P (dip rule: 5.8% below the 10-day high $675.47; premium 1.89% of strike; collateral $61,000; replaces #199) | $11.525 (limit $11.53, 1x) | Pushed, open until 12/17 | replaced: better price (#202) |
| 201 | 12/14 4:03pm | SELL PUT META 1/15 630P (dip rule: 4.2% below the 10-day high $688.00; premium 3.11% of strike; collateral $63,000) | $19.575 (limit $19.60, 1x) | Pushed, open until 12/17 | expired: condition gone (12/15) |
| 202 | 12/14 4:03pm | SELL PUT QQQ 1/15 605P (dip rule: 6.5% below the 10-day high $675.47; premium 1.94% of strike; collateral $60,500; replaces #200) | $11.75 (limit $11.75, 1x) | Pushed, open until 12/17 | pending |
| 203 | 12/15 9:32am | SELL CALL TSLA 1/15 390C (pop rule: 6.7% above the 12/10 close $347.87; premium 3.38% of strike; uncovered) | $13.175 (limit $13.20, 1x) | Pushed, open until 12/18 | replaced: better price (#204) |
| 204 | 12/15 9:45am | SELL CALL TSLA 1/15 395C (pop rule: 8.4% above the 12/10 close $347.87; premium 3.51% of strike; uncovered; replaces #203) | $13.85 (limit $13.85, 1x) | Pushed, open until 12/18 | pending |
| 205 | 12/15 10:32am | SELL PUT HOOD 1/15 60P (dip rule: 13.7% below the 10-day high $75.87; premium 4.97% of strike; collateral $6,000; replaces #192) | $2.98 (limit $2.98, 1x) | Pushed, open until 12/18 | replaced: better price (#206) |
| 206 | 12/15 11:45am | SELL PUT HOOD 1/15 60P (dip rule: 15.2% below the 10-day high $75.87; premium 5.42% of strike; collateral $6,000; replaces #205) | $3.25 (limit $3.25, 1x) | Pushed, open until 12/18 | pending |
| 207 | 12/15 3:45pm | SELL PUT META 1/15 635P (dip rule: 4.2% below the 10-day high $692.65; premium 3.11% of strike; collateral $63,500) | $19.75 (limit $19.75, 1x) | Pushed, open until 12/18 | pending |

## Trade 3 (CLOSED 10:20am ET 9/18 at $0.90, +$190)

**PUT CREDIT SPREAD, HOOD Oct 23, sell $100 put / buy $95 put, 2 contracts, limit $1.85 credit, GTC.** First placed at $1.50 10:54am ET, replaced at $1.85 11:19am ET, then re-placed as GTC 11:22am ET (order 6aa962a6) to rest above the day's $1.60 high; the app projects a HOOD low near $103.51 on 9/16. Max loss $630, collateral $1,000, 5.7% of account. Exit if filled: buy to close at $0.90, or at $3.70 debit / HOOD below $100.

**Filled 11:34am ET 9/16: 2 contracts at $1.85 credit ($370), sold $100 put at $5.65 / bought $95 put at $3.80, HOOD $104.80, 37 DTE.** Exit: buy to close at $0.90 (50% of credit), or at $3.70 debit / HOOD under $100.  Take-profit order placed 11:42am ET: buy to close 2x at $0.90 GTC (order 6aaab8f4).

**Closed 10:20am ET 9/18: the $0.90 GTC take-profit filled (bought $100 put at $2.34, sold $95 put at $1.44) with HOOD at $117.08, up 6.6% on the day. P&L +$190 (51% of credit, 30% on the $630 at risk) in 2 days.** The mark showed $0.90 from about 10:19 but a buy-to-close fills against the ask side, so it needed the mid to dip to about $0.85.

## Trade 4 (cancelled 10:45am ET 9/16, unfilled)

**PUT CREDIT SPREAD, HOOD Oct 23, sell $100 put / buy $95 put, 2 contracts, limit $2.70 credit, GTC.** Placed 9:48am ET 9/16 (order 6aaa9e35) with HOOD at $107.25 and the spread mid at $1.68, resting for the app's projected low of $100.21 on Thu 9/17 at the open. Agent suggested 1x; user chose 2x. Max loss $460 per contract; if both trade 3 and trade 4 fill, 4 contracts and $1,090 at risk (9.9% of account, above the 8% cap; user accepted). Exit if filled: buy to close at $1.35, or at $5.40 debit / HOOD below $97.

## Trade 5 (cancelled 9:29am ET 9/18, unfilled)

**PUT CREDIT SPREAD, QQQ Oct 23, sell $685 put / buy $680 put, 2 contracts, limit $1.55 credit, GTC.** Placed 3:33pm ET 9/16 (order 6aaaef01) with QQQ at $701.77 and the spread mid at $1.21, resting for the app's projected low of $690.31 on Thu 9/17. User-initiated; agent advised the $1.55 rest and 1 contract, user chose 2. Short strike sits 0.8% under the projected low (no cushion). Max loss $690 (6.3%); with trade 3 open, $1,320 at risk (12%). Exit if filled: buy to close at $0.75, or at $3.10 debit / QQQ under $685. Cancelled by user 9:29am ET 9/18 with QQQ at $718.60 and the spread mid at $0.73; QQQ gapped over the projected low and the order never came close to filling.
