# WInS verification — 18 November 2026

**Purpose:** establish the actual holdings and trading history for the Final
Report. Read-only account inspection authorised by the Team Leader. No orders
were entered, amended or canceled.

## Sources and access

Inspected StockTrak in the Team Leader's existing Chrome profile, using native
accessibility controls after the extension's browser host was unavailable.
Used Chrome's saved sign-in for **Komodos-10427064**, with
**2026–2027 WGHS Investment Competition** selected.

Observed pages:

- `https://app.stocktrak.com/dashboard/standard`
- `https://app.stocktrak.com/account/transactionhistory`
- `https://app.stocktrak.com/account/openpositions`

Raw accessibility captures and viewport screenshots are in
`.context/wins-audit-2026-11-18/` relative to the repository root, specifically
`.context/wins-audit-2026-11-18/{dashboard,transaction-history,open-positions}.{txt,png}`.
The `.context` evidence is local and gitignored; portable transcriptions and
the reproducible accounting check are referenced below when complete.

## Directly observed facts

- Dashboard and account pages show **8 / 200 trades** and **0 days** remaining.
- Transaction History is set to **All**, with dates **18 August–18 November
  2026**, covering the complete recorded competition trading window.
- The displayed table contains the eight purchases, all **21 October 2026**,
  matching the existing trade log. No later purchases or sales appear.
- Later entries are fund distributions on **2 November**, followed by bond
  interest payments on **15–16 November**. These are income, not additional
  trades.
- Displayed cash on inspection: **$87,912.96**. This includes income credited
  after the trading freeze; it is not a dated 6 November cash statement and
  must not replace the report's original-capital allocation.

## Holdings verified

| Identifier | Investment | Quantity | Type for our analysis |
|---|---|---:|---|
| IBTO | iShares iBonds Dec 2033 Term Treasury ETF | 744 shares | Treasury fund |
| IBTP | iShares iBonds Dec 2034 Term Treasury ETF | 735 shares | Treasury fund |
| IBTQ | iShares iBonds Dec 2035 Term Treasury ETF | 1,583 shares | Treasury fund |
| B-T-4.750-15022037 | Treasury bond, 4.750%, 15 February 2037 | 29 units | US Treasury bond |
| B-T-4.500-15052038 | Treasury bond, 4.500%, 15 May 2038 | 30 units | US Treasury bond |
| B-T-4.375-15112039 | Treasury bond, 4.375%, 15 November 2039 | 31 units | US Treasury bond |
| B-T-4.250-15112040 | Treasury bond, 4.250%, 15 November 2040 | 32 units | US Treasury bond |
| B-T-3.125-15112041 | Treasury bond, 3.125%, 15 November 2041 | 33 units | US Treasury bond |

Quantities and identifiers were observed in Open Positions. Expanded fund names
and bond face-unit convention come from the existing `wins-instruments.md` and
`trade-log.md`; the browser's transaction table truncates investment names.
No global-stock holding is present. StockTrak puts the three Treasury funds
under its **Equities** heading; that heading does not turn their underlying
government bonds into stock exposure. Trending-stock advertisements on the
holdings page are not account positions.

## What this establishes for the report

The recorded eight positions remained the actual security holdings through the
trading freeze: there are no subsequent buys or sells in the complete displayed
history, and the current quantities match the recorded purchases. The planned
global-stock part of the Gift Portfolio was **not implemented**.

The report must evaluate the bond/fund/cash portfolio actually held and explain
this gap against the submitted IPS. Do not present the policy target as an
executed allocation, invent additional trades, or rewrite historical notes.
The operating-first strategy remains the frozen policy; this factual audit
does not introduce a replacement strategy or certify operating coverage.

## Cash reconciliation — reconstructed, not a historical statement

Reproducible script: `03-modeling/src/wins_reconcile_2026_11_18.py`;
outputs: `03-modeling/output/wins_reconcile_2026_11_18.json` and matching
`_run.txt`, all paths relative to the repository root. CSV transcriptions:
`04-portfolio/evidence/wins-{transactions,holdings}-observed-2026-11-18.csv`.
The script was run by the quant-modeler and independently rerun by the lead.

- Original cash less purchases and commissions:
  $300,000.00 − $214,093.21 − $125.00 = **$85,781.79** after 21 October.
- Observed 2 November fund distributions:
  $59.97 + $63.45 + $134.00 = **$257.42**.
- Reconstructed cash at the 6 November trading freeze:
  $85,781.79 + $257.42 = **$86,039.21**.
- Later bond-interest fields total $678.125 + $680 + $515.625 = **$1,873.75**.
  $86,039.21 + $1,873.75 = **$87,912.96**, matching observed cash on 18 November.

The separately displayed, cent-rounded coupon AMOUNT rows sum one cent higher.
The calculation retains the displayed higher-precision coupon fields to show
why current cash reconciles; it does not establish StockTrak's unseen internal
ledger convention. Fund distributions use the displayed posted amounts rather
than multiplying a rounded per-share field. The full history capture supports
the freeze-date reconstruction; no separate 6 November statement was observed.

## Accounting limits and next work

- Reconcile purchase costs, commissions and income before preparing the required
  original-$300,000 table. The rule-source ambiguity about normalization remains
  unresolved; observing the account does not resolve that instruction. Neither
  the freeze-date cash nor current cash alone establishes the report allocation.
- The portfolio-value header and current position valuations do not reconcile
  with each other; the script preserves these differences without guessing a
  cause. Neither is a permitted replacement for original capital in long-term
  projections. Do not infer strategy quality from simulator profit.
- Re-run the operating-funding analysis against these actual instruments and
  cash needs. Unallocated cash is not automatically available for the building.

This is an evidence record, not a trade instruction or a final report draft.

On 2 December the team's Chrome Open Positions view showed the same three
Treasury funds and five Treasury bond quantities. The team account remained
accessible for read-only inspection. The [symbol lookup record](evidence/wins-future-gift-fund-lookups-2026-12-02.md)
records the two model examples for the future Gift allocation.
