# Final Holdings & Implementation Evidence Memo (WInS Account `Komodos-10427064`)

**Date:** 2 December 2026  
**Scope:** Independent accounting reconciliation, original-$300,000 allocation sensitivity, clean vs. all-in bond pricing analysis, implementation audit against the frozen 4 November Investment Policy Statement (IPS), and verified competition-experience facts for the Final Report.  
**Authority Boundaries:** Competition rules rely exclusively on repository records under `00-competition/RULE-AUTHORITY.md` (`00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`, `00-competition/deliverable-specs.md`, `00-competition/competition-brief.md`, `00-competition/evaluation-criteria.md`, and `00-competition/week-5-email-2026-10.md`). This memo contains research findings and decision implications only; it is **not** a Final Report draft, trade instruction, or IPS revision.

---

## 1. Plain-English Key Terms & Number Labels

Because the Final Report must be clear to non-specialist readers and judges, every accounting term used in this memo is defined below on first use:

| Term | Plain-English Meaning |
|---|---|
| **Face value (par value)** | The fixed principal amount a bond promises to repay at maturity ($1,000 per Treasury bond unit in WInS). |
| **Clean price** | The quoted market price of a bond *excluding* any interest earned since the last semi-annual coupon payment (`Price Paid` in StockTrak Open Positions). |
| **Accrued interest** | Interest earned by the previous bondholder from the last coupon date up to the purchase settlement date; the buyer advances this cash at purchase and gets it back inside the next full coupon payment. |
| **Dirty (invoice / settlement) price** | What actually leaves the cash account for a bond purchase before broker fees: `Clean Price + Accrued Interest` (`Amount` in StockTrak Transaction History). |
| **Commission capitalization** | Standard investment and tax accounting practice (per IRS Publication 550) of adding trade commissions to the purchase price to form each holding's **all-in acquisition cost basis**, rather than treating fees as unspent cash. |
| **Target-maturity Treasury ETF** | An exchange-traded fund (such as `IBTO`, `IBTP`, `IBTQ`) that holds U.S. Treasury bonds maturing in a single target year, distributes monthly interest, and closes in December of that year to pay out its net asset value. Its final payout is an estimate, not a contractual promise, and it carries a 0.07% annual fund fee. |
| **Proportional normalization** | Rescaling every holding and cash line by the same multiplier so a non-$300,000 subtotal (such as ex-commission spend plus cash = $299,875.00) sums to exactly $300,000.00. |
| **Largest-remainder rounding** | A deterministic rule (Hamilton method) for making rounded numbers add up to an exact target ($300,000 or 100.00%) by adjusting the entries with the largest fractional remainders. |

**Number Provenance Labels Used Throughout:**
- **Case fact:** Client cash flows or rules set in the competition case or archived handouts.
- **Observed WInS data:** Fields directly captured from StockTrak on 21 October or 18 November 2026 (`04-portfolio/evidence/*.csv`, `04-portfolio/trade-log.md`).
- **Reconstructed accounting figure:** Exact arithmetic derived deterministically from observed WInS rows (not a separately exported 6 November statement).
- **Presentation / accounting convention (choice):** An editorial accounting rule selected by the team where the Final Report handout is silent.
- **Dated scenario diagnostic:** Model output from `03-modeling/src/operating_audit_2026_11_04.py` under stated assumptions, not a live market quote or funding guarantee.
- **Primary issuer / market source:** Official external government or fund issuer documentation (TreasuryDirect, IRS, BlackRock iShares, SEC).

---

## 2. Independent Verification of `wins_reconcile_2026_11_18.py` and Trade-Log Cross-Check

A temporary copy of `03-modeling/src/wins_reconcile_2026_11_18.py` was executed independently with its output directory redirected to a temporary path (leaving the repository script and tracked outputs untouched). The independent run exited with code `0`, and its generated JSON, text report, and standard output matched the tracked files (`03-modeling/output/wins_reconcile_2026_11_18.json` and `wins_reconcile_2026_11_18_run.txt`) byte-for-byte.

Cross-checking the observed CSVs (`04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv` and `wins-holdings-observed-2026-11-18.csv`) against `04-portfolio/trade-log.md` and `04-portfolio/trading-notes.md` establishes:

1. **Complete trade count and dates (Observed WInS data):** Across the full displayed history (`08/18/2026 through 11/18/2026`, view `All`), there are **14 transaction rows** total: **8 buys** executed on **21 October 2026** (`3` Limit-Buy ETF trades between `09:44` and `09:47` ET; `5` Market-Buy Treasury bond trades between `12:42` and `12:44` ET), **3 ETF Dividend rows** on **2 November 2026**, **3 Bond CouponPayment rows** on **15–16 November 2026**, **0 sells**, and **0 trades after 21 October**.
2. **Exact quantity reconciliation (Reconstructed accounting figure):** Summing all buy quantities minus sells reproduces all 8 rows of `wins-holdings-observed-2026-11-18.csv` with zero discrepancy (`IBTO`: 744 shares; `IBTP`: 735 shares; `IBTQ`: 1,583 shares; 2037 bond: 29 units; 2038 bond: 30 units; 2039 bond: 31 units; 2040 bond: 32 units; 2041 bond: 33 units — 3,062 ETF shares and 155 bond units totaling $155,000 face value).
3. **Exact cost and post-trade cash match (Reconstructed accounting figure):** Total ex-commission purchases (`$214,093.21`) plus total commissions (`3 × $25 + 5 × $10 = $125.00`) equal **`$214,218.21`**, leaving `$300,000.00 − $214,218.21 = $85,781.79` unspent cash immediately after 21 October — matching `04-portfolio/trade-log.md` to the exact cent.
4. **Two clerical reporting cautions for the Final Report table:**
   - *Naming consistency:* `trade-log.md` prints readable labels (e.g., `T-BOND 4.750% 15-Feb-2037`), whereas WInS CSVs use internal identifiers (`B-T-4.750-15022037`) and truncated UI strings (`T-BOND 4.75% 1...`). The Final Report table should pair the exact WInS ticker/identifier (`IBTO`, `B-T-4.750-15022037`) with the unambiguous full name (and Treasury CUSIP where helpful).
   - *Asset-type classification:* StockTrak classifies `IBTO`, `IBTP`, and `IBTQ` under its UI heading `Equities` simply because ETFs trade on stock exchanges. As verified in `04-portfolio/wins-holdings-observed-2026-11-18.csv` (`Treasury ETF`) and official iShares prospectuses, these funds hold **100% U.S. Treasury securities**. Labeling them `Stock` or `Equity` in the Final Report would directly contradict the IPS and misrepresent a 0% equity portfolio as 24.4% equities. Label them **`ETF (U.S. Treasury)`** or **`Treasury ETF`**.

---

## 3. Recommended Original-$300,000 Final Portfolio Table (**Presentation / Accounting Convention A**)

### What the Archived Final Report Handout Requires (Repo-Only Rules)
Under `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf` (p. 3) and `00-competition/deliverable-specs.md` §4:
- List **every holding in the final WInS portfolio**, including **Cash**, with: **Ticker or identifier**, **Name of Investment**, **Asset Type**, **Amount**, and **% of Portfolio**.
- Express composition using the **original $300,000 investment**. The table **must equal $300,000 and 100%**.
- **Do not** use the ending market value of the WInS portfolio, and **do not** incorporate WInS gains or losses into Laura's long-term financial projections.

### Recommended Convention: **Convention A — All-In Original Cash Outlay (Presentation / Accounting Choice)**
We recommend **Convention A**: measuring each holding at its **all-in original cash outlay** (`WInS dirty settlement amount + direct trade commission`) and pairing it with the **actual unspent original virtual cash (`$85,781.79`)** remaining after all 8 trades settled on 21 October 2026.

**Why Convention A is the cleanest accounting basis:**
1. Every dollar in the table is an actual observed cash outflow (`$214,218.21`) or actual unspent original cash (`$85,781.79`), totaling **`$300,000.00`** naturally with **zero rescaling or distortion**.
2. Capitalizing each trade's `$25` ETF commission or `$10` bond commission directly into that position's initial acquisition cost conforms with standard U.S. cost-basis accounting (IRS Publication 550) and prevents silently inflating Cash with `$125.00` that was actually spent on fees.
3. Excluding the `$257.42` of 2 November ETF distributions and `$1,873.75` of 15–16 November bond coupons prevents simulator investment income from leaking into "original $300,000" starting allocations.

| Ticker / Identifier | Name of Investment | Asset Type | Actual Quantity | Exact All-In Amount ($) | Whole-$ Rounded ($) | % of $300k (1-dec) | % of $300k (2-dec) | Exact % |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `IBTO` | iShares iBonds Dec 2033 Term Treasury ETF | Treasury ETF | 744 shares | $17,293.24 | $17,293 | 5.8% | 5.76% | 5.76441% |
| `IBTP` | iShares iBonds Dec 2034 Term Treasury ETF | Treasury ETF | 735 shares | $17,907.55 | $17,908 | 6.0% | 5.97% | 5.96918% |
| `IBTQ` | iShares iBonds Dec 2035 Term Treasury ETF | Treasury ETF | 1,583 shares | $37,937.85 | $37,938 | 12.6% | 12.65% | 12.64595% |
| *Subtotal: Treasury ETFs* | *3 target-maturity U.S. Treasury ETFs* | *Treasury ETF* | *3,062 shares* | *$73,138.64* | *$73,139* | *24.4%* | *24.38%* | *24.37955%* |
| `B-T-4.750-15022037` | U.S. Treasury Bond 4.750% 15-Feb-2037 (CUSIP 912810PT9) | Treasury Bond | 29 units ($29,000 face) | $28,508.82 | $28,509 | 9.5% | 9.50% | 9.50294% |
| `B-T-4.500-15052038` | U.S. Treasury Bond 4.500% 15-May-2038 (CUSIP 912810PX0) | Treasury Bond | 30 units ($30,000 face) | $28,625.10 | $28,625 | 9.5% | 9.54% | 9.54170% |
| `B-T-4.375-15112039` | U.S. Treasury Bond 4.375% 15-Nov-2039 (CUSIP 912810QD3) | Treasury Bond | 31 units ($31,000 face) | $28,992.22 | $28,992 | 9.7% | 9.66% | 9.66407% |
| `B-T-4.250-15112040` | U.S. Treasury Bond 4.250% 15-Nov-2040 (CUSIP 912810QL5) | Treasury Bond | 32 units ($32,000 face) | $29,221.39 | $29,221 | 9.7% | 9.74% | 9.74046% |
| `B-T-3.125-15112041` | U.S. Treasury Bond 3.125% 15-Nov-2041 (CUSIP 912810QT8) | Treasury Bond | 33 units ($33,000 face) | $25,732.04 | $25,732 | 8.6% | 8.58% | 8.57735% |
| *Subtotal: Treasury Bonds* | *5 individual U.S. Treasury bonds* | *Treasury Bond* | *155 units ($155,000 face)* | *$141,079.57* | *$141,079 (sum) / $141,080 (exact)* | *47.0%* | *47.02% (sum) / 47.03% (exact)* | *47.02652%* |
| *Subtotal: Invested* | *8 U.S. Treasury holdings (0% stocks)* | *Fixed Income* | *—* | *$214,218.21* | *$214,218* | *71.4%* | *71.40% (sum) / 71.41% (exact)* | *71.40607%* |
| `N/A` | Cash (unspent original virtual capital) | Cash | — | $85,781.79 | $85,782 | 28.6% | 28.59% | 28.59393% |
| **Total** | **Original WInS Portfolio Capital** | **Total** | **—** | **$300,000.00** | **$300,000** | **100.0%** | **99.99% (raw sum) / 100.00% (exact)** | **100.00000%** |

### Rounding Precision Analysis & Recommended Display Format
- **Exact cents (`$XX,XXX.XX`) + 1-decimal percentages (`XX.X%`) — RECOMMENDED:**
  - Dollars add up naturally to **`$300,000.00`** across all 9 lines and every subtotal (`$73,138.64 + $141,079.57 = $214,218.21`; `$214,218.21 + $85,781.79 = $300,000.00`).
  - Percentages rounded normally (`ROUND_HALF_UP`) to 1 decimal place add up naturally to **`100.0%`** with **zero rounding adjustment**, and every printed subtotal matches (`5.8 + 6.0 + 12.6 = 24.4%`; `9.5 + 9.5 + 9.7 + 9.7 + 8.6 = 47.0%`; `24.4 + 47.0 = 71.4%`; `71.4 + 28.6 = 100.0%`).
- **Whole dollars (`$XX,XXX`) caveat:** The 9 individual lines sum naturally to **`$300,000`** (`17,293 + 17,908 + 37,938 + 28,509 + 28,625 + 28,992 + 29,221 + 25,732 + 85,782 = 300,000`), but printing an intermediate whole-dollar Treasury Bond subtotal shows `$141,079` (sum of rounded bond lines) vs. `$141,080` (rounded exact `$141,079.57`). Using exact cents eliminates that `$1` subtotal mismatch.
- **2-decimal percentages (`XX.XX%`) caveat:** Naturally rounded 2-decimal percentages sum to **`99.99%`** (`-0.01%` residual). If 2-decimal percentages are forced to total `100.00%`, largest-remainder rounding adds `+0.01%` to `IBTO` (`5.76441%`, upward remainder `+0.00441%`, changing `5.76%` → `5.77%` and ETF subtotal `24.38%` → `24.39%`), which introduces a minor visual mismatch with exact `24.37955%` (`24.38%`). Using **exact cents + 1-decimal percentages** avoids all rounding plugs.

---

## 4. Clean vs. All-In Bond Prices, Accrued Interest, Commissions & Observed Simulator Anomaly

Every dollar of the `$214,218.21` spent on 21 October decomposes cleanly into three economic pieces using the 5-decimal `price_paid_ui`, `amount_signed_usd`, and `commission_signed_usd` fields in `04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`:

| Identifier | Qty | Clean Price Paid (5-dec UI) | Clean Principal (`qty × px`, $) | Implied Accrued Interest Paid ($) | WInS Settlement Ex-Comm ($) | Commission ($) | All-In Cash Outlay ($) | Implied Accrued Days (Act/365) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `IBTO` | 744 | 23.21000 | $17,268.24 | $0.00 | $17,268.24 | $25.00 | $17,293.24 | n/a |
| `IBTP` | 735 | 24.33000 | $17,882.55 | $0.00 | $17,882.55 | $25.00 | $17,907.55 | n/a |
| `IBTQ` | 1,583 | 23.95000 | $37,912.85 | $0.00 | $37,912.85 | $25.00 | $37,937.85 | n/a |
| `B-T-4.750-15022037` | 29 | 974.25903 | $28,253.51 | $245.31 | $28,498.82 | $10.00 | $28,508.82 | 65.00 / 365 ($8.45890/unit) |
| `B-T-4.500-15052038` | 30 | 945.82310 | $28,374.69 | $240.41 | $28,615.10 | $10.00 | $28,625.10 | 65.00 / 365 ($8.01357/unit) |
| `B-T-4.375-15112039` | 31 | 916.21185 | $28,402.57 | $579.65 | $28,982.22 | $10.00 | $28,992.22 | 156.00 / 365 ($18.69847/unit) |
| `B-T-4.250-15112040` | 32 | 894.57524 | $28,626.41 | $584.98 | $29,211.39 | $10.00 | $29,221.39 | 157.00 / 365 ($18.28070/unit) |
| `B-T-3.125-15112041` | 33 | 766.01388 | $25,278.46 | $443.58 | $25,722.04 | $10.00 | $25,732.04 | 157.00 / 365 ($13.44188/unit) |
| **Subtotal Invested** | — | — | **$211,999.28** | **$2,093.93** | **$214,093.21** | **$125.00** | **$214,218.21** | — |
| **Unspent Cash** | — | — | — | — | — | — | **$85,781.79** | — |
| **Total Capital** | — | — | — | — | — | — | **$300,000.00** | — |

### Why Clean Price, Purchased Accrued Interest, and Commissions Differ
- **Clean principal cost (`$211,999.28`):** Equals `sum(round(qty × 5-decimal price_paid_ui))`. StockTrak Open Positions computes unrealized profit/loss against clean principal (`$216,953.07 − $211,999.28 = $4,953.79`, matching the sum of `profit_loss_ui` on 18 Nov to the exact cent). For `B-T-4.750-15022037`, `29 × 974.25903 = $28,253.51187 → $28,253.51`.
- **Purchased accrued interest (`$2,093.93`):** Because marketable U.S. Treasury bonds pay interest semi-annually (TreasuryDirect; IRS Pub 550), buying between coupon dates requires advancing the seller the interest accrued since the last coupon (`$214,093.21 − $211,999.28 = $2,093.93`). Economically and for tax basis (IRS Pub 550), purchased accrued interest is a short-term advance recovered inside the next coupon payment. However, in the `$300,000` cash-outlay snapshot on 21 October, that `$2,093.93` had already left Cash (`$300,000 − $214,218.21 = $85,781.79`), so keeping dirty settlement inside each bond's allocation (with a transparent footnote disclosing `$2,093.93` accrued interest and `$125.00` commissions) keeps Cash honest at `$85,781.79` without inventing an extra "Accrued Interest Receivable" line.
- **Direct commissions (`$125.00`):** `3 ETF trades × $25 = $75.00` plus `5 Treasury bond trades × $10 = $50.00`, totaling `$125.00` (`0.04167%` of `$300,000`). Note that `trade-log.md` line 18 prints 2-decimal clean prices (`974.26 / 945.82 / 916.21 / 894.58 / 766.01`), whereas StockTrak executed at 5-decimal clean prices (`974.25903 / 945.82310 / 916.21185 / 894.57524 / 766.01388`) and deducted exact settlement amounts (`$214,093.21`).

### Forensic Finding: Observed WInS Simulator Anomaly on `B-T-4.500-15052038`
Checking the implied accrued-interest days in StockTrak against actual U.S. Treasury schedules reveals an important simulator quirk:
1. **Primary TreasuryDirect facts:** Querying U.S. TreasuryDirect's securities database confirms the five held bonds are:
   - `912810PT9` (`4.750% 15-Feb-2037`, dated `2007-02-15`) — pays Feb 15 & Aug 15
   - `912810PX0` (`4.500% 15-May-2038`, dated `2008-11-15`, original issue `2008-08-15`, reopening `Yes`) — pays **May 15 & Nov 15**
   - `912810QD3` (`4.375% 15-Nov-2039`, dated `2009-11-15`) — pays May 15 & Nov 15
   - `912810QL5` (`4.250% 15-Nov-2040`, dated `2010-11-15`) — pays May 15 & Nov 15
   - `912810QT8` (`3.125% 15-Nov-2041`, dated `2011-11-15`) — pays May 15 & Nov 15
2. **Actual 21 October WInS settlement anomalies:**
   - First, StockTrak charged accrued interest using an Act/365 integer-day formula (`65/365` on `15-Feb-2037`, `156–157/365` on the Nov-2039/2040/2041 bonds) rather than true U.S. Treasury Actual/Actual semi-annual period fractions (`67/184` on `2026-10-21`, `68/184` on `T+1` `2026-10-22`, `159–160/184` for May–Nov bonds).
   - Second, and more materially, on `B-T-4.500-15052038` (`912810PX0`), WInS charged only **`$8.01357`/unit** (`$240.41` total) — exactly `65/365 × $45.00 = $8.01370`, matching the **Feb/Aug** schedule of `15-Feb-2037` rather than a May/Nov schedule (`~156–157` days = `~$19.23–$19.36`/unit). Consistently with that, **no** `CouponPayment` row appeared for `B-T-4.500-15052038` on 15–16 November 2026, while all three Nov-15 bonds (`2039`, `2040`, `2041`) posted semi-annual coupons! *(Note: `03-modeling/src/ladder_reprice_2026_10_21.py` inherited StockTrak's quoted `0.801` accrued interest on 21 Oct, whereas `03-modeling/src/operating_audit_2026_11_04.py` already models `912810PX0` properly on its May 15 / Nov 15 Treasury calendar.)*
3. **Boundary on inference:** Whether StockTrak's engine mistakenly read `originalIssueDate: 2008-08-15` (a reopening artifact) instead of `datedDate: 2008-11-15` is an **unverified hypothesis** about StockTrak's internal code. The directly observed fact is simply that WInS charged 65 days of accrued interest on 21 Oct and posted no Nov 15 coupon for `B-T-4.500-15052038`.
4. **Decision implication:** In Laura's long-term 2027–2042 modeling and cash-flow schedule, always use actual U.S. Treasury **May 15 / Nov 15** coupon dates for `912810PX0` (`$675.00` semi-annual on 30 units), never StockTrak's simulator quirk.

---

## 5. Legitimate Handout Uncertainty & Sensitivity Across Alternative `$300,000` Conventions

Under `00-competition/RULE-AUTHORITY.md`, we must state plainly where the repository rules leave room for choice and never invent an external rule. The Final Report handout (`2026_WGY_Final Report-FINAL.pdf`, p. 3) requires an original-$300,000 table totaling `$300,000` and `100%` without using ending market value, **but is silent on**:
1. Whether trade commissions (`$125.00`) are capitalized into each holding, shown on a separate line, or rescaled out;
2. Whether Treasury bonds are shown at dirty settlement cost (including `$2,093.93` purchased accrued interest) or clean principal cost (`$211,999.28`);
3. Whether the `$300,000` baseline uses post-trade original cash (`$85,781.79` on 21 Oct) or freeze-date cash (`$86,039.21` including `$257.42` of 2 Nov ETF dividends); and
4. Rounding precision (exact cents vs whole dollars; 1-decimal vs 2-decimal percentages).

The table below compares all five coherent conventions (all **Presentation / Accounting Conventions**) alongside the **prohibited** 18 November market-value view:

| Convention (Accounting Choice) | Sum Before Rescale ($) | ETFs Total ($ / %) | Bonds Total ($ / %) | Invested Total ($ / %) | Cash ($ / %) | Extra Line ($) | Assessment |
|---|---:|---:|---:|---:|---:|---:|---|
| **A (Recommended): All-in outlay (dirty + comm) + Oct 21 cash** | **$300,000.00** | **$73,138.64** (24.38% / 24.4%) | **$141,079.57** (47.03% / 47.0%) | **$214,218.21** (71.41% / 71.4%) | **$85,781.79** (28.59% / 28.6%) | $0.00 | **Best.** Exact $300k & 100.0% naturally; zero cash inflation; IRS Pub 550 cost basis. |
| **B: Dirty ex-comm + Oct 21 cash + separate Commissions line** | $300,000.00 | $73,063.64 (24.35%) | $141,029.57 (47.01%) | $214,093.21 (71.36%) | $85,781.79 (28.59%) | $125.00 (0.04%) | Exact ($300,000.00 & 100.00% even at 2 dec), but adds a non-holding line absent from handout example. |
| **C: Dirty ex-comm + Oct 21 cash, rescaled to $300k** | $299,875.00 | $73,094.10 (24.36%) | $141,088.36 (47.03%) | $214,182.45 (71.39%) | $85,817.55 (28.61%) | — | Slightly inflates Cash (+$35.76) and holdings (+0.0417%) via proportional normalization. |
| **D2: Clean principal + Oct 21 cash, rescaled to $300k** | $297,781.07 | $73,608.08 (24.54%) | $139,970.93 (46.66%) | $213,579.00 (71.19%) | $86,421.00 (28.81%) | — | **Worst distortion:** omits $2,093.93 cash paid for accrued interest, inflating Cash +$639.21 & ETFs +$544.44. |
| **E: All-in + Nov 6 freeze cash ($86,039.21), rescaled to $300k** | $300,257.42 | $73,075.94 (24.36%) | $140,958.62 (46.99%) | $214,034.55 (71.34%) | $85,965.45 (28.66%) | — | Mixes $257.42 of simulator income into original capital, diluting invested weights slightly. |
| *Prohibited Comparator: 18 Nov ending market value* | *$304,866.03 (sum) / $305,370.05 (UI hdr)* | *$74,156.10* | *$142,796.97* | *$216,953.07 (UI long: $219,330.84)* | *$87,912.96* | — | **Explicitly forbidden** by Final Report handout p. 3. |

**Key sensitivity insight:** Across all four reasonable cost/freeze conventions (`A`, `B`, `C`, `E`), Cash stays within a `0.06` percentage-point band (`28.59%` to `28.66%`), ETFs within `0.03` pp (`24.35%` to `24.38%`), and Bonds within `0.04` pp (`46.99%` to `47.03%`). Even clean-principal rescaling (`D2`) shifts weights by at most `0.21` pp. Thus, choosing Convention A does not materially alter any investment conclusion, while eliminating artificial rescaling.

---

## 6. Original Cost Cash vs. Statement Cash Bridge (21 Oct → 6 Nov Freeze → 18 Nov)

Separating **original unspent capital** from **simulator income** and **mark-to-market UI fluctuations** prevents double-counting or using prohibited simulator gains in Laura's 2027–2042 projections:

| Date | Event / Item | Amount ($) | Running Cash ($) | Number Type & Role in Report |
|---|---|---:|---:|---|
| Start | Virtual starting capital | +$300,000.00 | $300,000.00 | **Case fact / Observed WInS data** |
| 21 Oct | 3 Limit-Buy ETF trades (`IBTO`, `IBTP`, `IBTQ`), ex-comm | −$73,063.64 | $226,936.36 | **Observed WInS data** |
| 21 Oct | 5 Market-Buy Treasury bonds (`2037–2041`), dirty ex-comm | −$141,029.57 | $85,906.79 | **Observed WInS data** |
| 21 Oct | Trade commissions (`3 × $25 + 5 × $10`) | −$125.00 | **$85,781.79** | **Observed WInS data** → **Original-capital Cash for $300k table** |
| 2 Nov | Pre-freeze ETF monthly distributions (`IBTP $59.97`, `IBTO $63.45`, `IBTQ $134.00`) | +$257.42 | $86,039.21 | **Observed WInS data** (income, *not* new trade or original capital) |
| **6 Nov** | **Trading freeze cutoff cash balance** | — | **$86,039.21** | **Reconstructed accounting figure** *(derived from All-view history; not an independently captured 6 Nov statement)* |
| 15–16 Nov | Post-freeze Treasury coupon credits (`price_paid_ui` 5-dec: `$515.62500 + $680.00000 + $678.12500`) | +$1,873.75 | **$87,912.96** | **Observed WInS data** *(note: displayed cent-rounded `amount_signed_usd` rows sum to `$1,873.76`, creating a `+$0.01` display rounding difference; kept explicit without guessing StockTrak's internal ledger)* |
| **18 Nov** | **Observed WInS statement cash** | — | **$87,912.96** | **Observed WInS data** (exact match to `$86,039.21 + $1,873.75`) |

**Additional 18 Nov UI Valuation & Dividend Verification Notes (Observed WInS data):**
- *2 Nov ETF dividend per-share rounding:* `735 × $0.08160 = $59.97600` (posted `$59.97`), `744 × $0.08528 = $63.44832` (posted `$63.45`), and `1,583 × $0.08465 = $134.00095` (posted `$134.00`). Using posted `amount_signed_usd` values yields the exact `$257.42` cash credit.
- *Unreconciled 18 Nov market-value displays (preserve without guessing):* Sum of the 8 Open Positions `market_value_usd` = `$216,953.07` (`$74,156.10` ETFs + `$142,796.97` bonds = `$211,999.28` clean cost + `$4,953.79` unrealized P&L), which plus `$87,912.96` cash equals `$304,866.03` — **`−$504.02`** below the UI `Portfolio Value` header (`$305,370.05`), while the UI `Total Market Value Long` (`$219,330.84`) exceeds the sum of open positions by **`+$2,377.77`**. None of the `$2,131.17` simulator income (`$257.42 + $1,873.75`) or `+$4,953.79` unrealized market gain may enter Laura's 2027 (`$300,000`) + 2028 (`$150,000`) projections.

---

## 7. Implementation Evaluation vs. Frozen 4 November IPS (0% Global Stocks & Staging Nuance)

Comparing actual WInS holdings (`04-portfolio/wins-verification-2026-11-18.md`) against the frozen 4 November IPS (`05-deliverables/02-investment-policy-statement/submitted.md`) yields a clear, balanced evaluation:

### What Was Implemented Faithfully
- **Operating-first U.S. Treasury foundation:** `71.4%` (`$214,218.21`) of the `$300,000` account was deployed into 3 target-maturity U.S. Treasury ETFs (`2033–2035` closing dates) and 5 individual U.S. Treasury bonds (`2037–2041` maturities), explicitly avoiding reliance on stock gains to pay fixed bills.
- **Permitted instruments & fee discipline:** Zero prohibited instruments (`0` margin, shorting, crypto, derivatives, individual TIPS, or individual STRIPS); low turnover (`8/200` trades used; `$125.00` = `0.04%` commissions); limit orders used on all 3 ETFs to avoid ~8% closed-market placeholder spreads; disciplined repricing on 21 Oct dropped the rich `15-Feb-2036` bond (`4.19%` yield vs `5.19%–5.37%` neighbors) in favor of `IBTQ`; zero thematic AI, arts, or Taiwan stock tilt.

### The Confirmed Implementation Gap: 0% Global Stocks in WInS
The frozen 4 November IPS states that through 2030, **"the Gift Portfolio targets 40% global stocks and 60% US Treasury bonds nearing repayment, funds holding those bonds, or cash"** — specifically on **verified surplus**, not the entire account. At the 6 November freeze, actual global stocks held in WInS were **`$0.00` (`0.0%`)**.

Because the IPS applies `40% / 60%` only to **verified Gift surplus** (not the `$300,000` total), the exact dollar shortfall depends on how much of the `$85,781.79` unspent cash is truly surplus after operating protection:

| Gift-Capital Definition in $300,000 Account | Source / Nature | Identified Gift Capital ($ / % of $300k) | IPS 40% Global-Stock Target ($ / % of $300k) | IPS 60% Short Tsy / Cash Target ($) | Actual Global Stocks Held ($) | Equity Implementation Gap ($ / % of $300k) |
|---|---|---:|---:|---:|---:|---:|
| 1. Superseded 21 Oct framing (all unspent cash treated as Gift) | Historical (`trade-log.md`, superseded 4 Nov) | $85,781.79 (28.59%) | $34,312.72 (11.44%) | $51,469.07 | $0.00 (0.00%) | **−$34,312.72 (−11.44%)** |
| 2. 4 Nov diagnostic, **0% fund haircut** ($29,799.10 operating earmark) | Dated scenario diagnostic (`operating_audit_2026_11_04.py`) | $55,982.69 (18.66%) | $22,393.08 (7.46%) | $33,589.61 | $0.00 (0.00%) | **−$22,393.08 (−7.46%)** |
| 3. 4 Nov diagnostic, **5% fund haircut** ($33,444.21 operating earmark) | Dated scenario diagnostic (`operating_audit_2026_11_04.py`) | $52,337.58 (17.45%) | $20,935.03 (6.98%) | $31,402.55 | $0.00 (0.00%) | **−$20,935.03 (−6.98%)** |
| 4. 4 Nov diagnostic, **10% fund haircut** ($37,089.32 operating earmark) | Dated scenario diagnostic (`operating_audit_2026_11_04.py`) | $48,692.47 (16.23%) | $19,476.99 (6.49%) | $29,215.48 | $0.00 (0.00%) | **−$19,476.99 (−6.49%)** |
| 5. **Laura's real 2027 Year-1 staging** ($300k first protects operations; Gift funded by 2028 $150k surplus) | Frozen 4 Nov IPS framework (`strategy-2026-11-04.md` & audit) | $0.00 (0.00% in Year 1) | $0.00 (0.00% in Year 1) | $0.00 | $0.00 (0.00%) | **$0.00 in Year 1** *(40/60 activates on 2028 verified surplus)* |

**How to handle this honestly in the Final Report (without hiding the gap):**
1. **Acknowledge the WInS implementation gap plainly:** Under the 2/3-scale simulator setup executed on 21 October, `$85,781.79` remained in cash awaiting Q4 Gift Portfolio sizing (`04-portfolio/trading-notes-drafts.md` line 31). After the strategy framework and IPS were finalized on 4 November, the required operating-earmark verification and global-equity ETF trade(s) were not completed before trading closed on 6 November. Under the 4 November operating diagnostics, roughly `$19,477–$22,393` (`6.5%–7.5%` of the `$300,000` simulator) — or `$34,313` (`11.4%`) under the older 21 October framing — remained uninvested in global stocks, leaving the simulator's surplus sleeve at `100%` cash (`0%` stocks vs. `40%` target).
2. **Distinguish simulator scale from real two-contribution staging:** Separately explain that in Laura's real-world financial plan (`$300,000` in Jan 2027 + `$150,000` in Jan 2028), the 4 November IPS explicitly commits the initial `$300,000` to operating protection first (`$299,999` allocated in the `operating_audit_2026_11_04.py` staged example) before deploying verified surplus from the 2028 `$150,000` contribution into the 40/60 Gift Portfolio. Thus, the real-client projections apply the full frozen **40% global stocks / 60% short Treasuries-or-cash** Gift rule starting from verified 2028 surplus (and never borrow simulator cash or WInS returns), while honestly evaluating the simulator's `0%` equity gap in Section 2.

---

## 8. Authentic Competition-Experience & Reflection Facts (Strictly Verified; Zero Invented Attribution)

Evaluation Criterion 4 (*Articulation of Competition Experience*) requires explaining how research, collaboration, disagreements, decision-making, uncertainty, and learning shaped the final recommendation, without repeating the three Trading Notes reflections (`IBTO`, `IBTQ`, `T-BOND 3.125% 15-Nov-2041`). Below is the strictly sourced factual chronology from repository logs and git history:

| Date | Verified Fact / Milestone | Actor Attribution (Repo-Verified) | Source in Repo |
|---|---|---|---|
| **16 Sep 2026** | Workspace established, source competition docs archived, knowledge base & core annuity-due model created; six differentiation angles mapped without committing early. | AI research setup (`Claude Opus 5`) | `df9a1b8`, `99-admin/ai-use-log.md` |
| **23 Sep 2026** | Team rejected five specialist roles in favor of polyvalence plus an administrative Team Leader so all members could defend the entire strategy; adopted Angle B ("engineer the certainty") and chose to proceed on a Treasury ladder before verifying WInS listings. | **Human team** (4 founding members) | `git show 68ae88e:99-admin/decision-log.md` |
| **29 Sep 2026** | Team Leader transferred lead-strategist & decision authority to AI and cancelled all 23 Sep team decisions (retaining research as evidence only). AI checked WInS live and discovered **no US Treasury maturities between 15-Feb-2031 and 15-Feb-2036**, no STRIPS, and `~8%` closed-market placeholder ETF spreads (forcing limit orders). First roster submitted (`Team Komodos`). | **Team Leader** (governance transfer & roster); **AI** (`Claude Opus 5.5` WInS audit) | `99-admin/decision-log.md`, `04-portfolio/wins-instruments.md`, `99-admin/roster-confirmation-email.md` |
| **30 Sep 2026** | AI selected Thesis S1 ("Promise Portfolio" at 2/3 WInS scale, 2% buffer, 2033 covered by pre-2033 coupons) and generated a team session pack + 4 plain-English primers (`A–D`). | **AI** (`Claude Opus 5.5`); student session outputs (`P2/P5`) not recorded in repo | `99-admin/decision-log.md`, `06-team/sessions/2026-09-30-session.md` |
| **7 Oct 2026** | Fifth member Marc (born 2011) added to the roster and re-submitted inside the 9 Oct editing window (resolved after Team Leader produced Wharton's 29 Sep confirmation email overriding an initial inquiry draft). Repo-only competition-rule authority (`RULE-AUTHORITY.md`) and full AI drafting/decision authority codified. | **Team Leader** (platform re-submission & email evidence); **AI** (`Claude Opus 5.5` & `Codex` repo audit) | `99-admin/decision-log.md`, `99-admin/state.md`, `99-admin/ai-use-log.md`, `00-competition/RULE-AUTHORITY.md` |
| **20–21 Oct 2026** | Week 4 email recorded (IPS changed to SurveyMonkey Apply form; TIPS/STRIPS restriction). Account check on 21 Oct found `0/200` trades (2 Oct 9-order plan never placed). Repricing showed `15-Feb-2036` bond yielded `4.19%` vs `5.19%–5.37%` neighbors → Decision B dropped Feb-2036 and scaled `IBTQ` to cover 2036+2037 (`$1,588` saved; 1 fewer trade). Discovered WInS 300-character note box cap. **Humans entered all 8 orders** on 21 Oct (`$214,093.21` + `$125` fees = `$214,218.21`, `+$242` vs morning estimate due to intraday moves). | **Team Leader** (email paste & trade execution); **AI** (repricing, note drafting, browser text check) | `00-competition/week-4-email-2026-10.md`, `99-admin/decision-log.md`, `04-portfolio/trade-log.md`, `04-portfolio/trading-notes.md` |
| **22 Oct 2026** | Trading Notes Analysis (`IBTO`, `IBTQ`, `T-BOND 3.125% 15-Nov-2041`) submitted via SurveyMonkey Apply (`00:46 CEST`). | **Team Leader** approval & submission; **AI** drafting/checks | `05-deliverables/01-trading-notes-analysis/draft.md`, `99-admin/state.md` |
| **1 Nov 2026** | Week 5 email recorded: ban narrowed to *individual* TIPS/STRIPS (permitting TIPS ETFs), team leader locked, School Documentation reminder noted. | **Team Leader** (email paste); **AI** rule recording | `00-competition/week-5-email-2026-10.md` |
| **4 Nov 2026** | **Major self-audit reversal:** Model audit caught that the 30 Sep `$319,892` full-scale ladder exceeded `$300,000` available 2027 cash by `$19,892` (implicitly borrowing until 2028) and failed to validate the 2% fund cushion. Withdrew "all ten locked on day one" & "100% validated" claims; dropped unsupported "Laura is short AI" thesis; adopted staged 2027/2028 protection + 40/60 Gift Portfolio + 75% 2031 cash lock / 25% unpromised; flagged that recorded WInS cash could not all be treated as Gift money (`$37,089.32` conservative 10% haircut earmark leaving `$48,692.47`). Planned 4 Nov student rehearsal **cancelled by Team Leader**. Team Leader confirmed distributed IPS handout matched archived PDF. Final IPS (`46/498` words) submitted via SurveyMonkey Apply (`22:08–22:09 CET`) under Team Leader authorization. | **AI** (`Codex` strategy overhaul, operating audit, adversarial/judge/rules checks, Safari submission execution); **Team Leader** (cancelled meeting, confirmed handout, authorized submission) | `99-admin/decision-log.md`, `02-strategy/strategy-2026-11-04.md`, `03-modeling/src/operating_audit_2026_11_04.py`, `05-deliverables/02-investment-policy-statement/submission-record.md`, `06-team/sessions/2026-11-04-session.md` |
| **6 Nov 2026** | WInS trading window closed (`5:00 p.m. ET / 23:00 France`); Gift equity trades unplaced before freeze. | Platform deadline | `00-competition/deliverable-specs.md`, `04-portfolio/wins-verification-2026-11-18.md` |
| **18 Nov 2026** | Read-only Chrome inspection of WInS (authorized by Team Leader) confirmed 8 holdings, zero post-21 Oct trades, `0%` stocks, `$257.42` Nov 2 distributions, `$1,873.75` Nov 15–16 coupons, `$87,912.96` ending cash, and Final Report handout archived. | **Team Leader** (authorized inspection & provided handout); **AI** (`Codex` audit & reconciliation script) | `04-portfolio/wins-verification-2026-11-18.md`, `05-deliverables/03-final-report/working-plan.md` |
| **2 Dec 2026** | Research plan states Mr Vachon provided the school letter according to Team Leader (`state.md` earlier noted readiness unconfirmed in repo); first-hand student reflections remain open. | **Team Leader / Advisor** | `01-research/final-report-2026-12-02/research-plan.md`, `99-admin/state.md` |

### Strict Guardrails Against Fabricated Student Participation
To maintain academic integrity and comply with `05-deliverables/03-final-report/working-plan.md` and `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf` (p. 2 APA generative AI citation requirement), Final Report authors **must observe these red flags**:
1. **Empty team artifact folders:** `06-team/journal/` contains only `TEMPLATE.md`, `06-team/reading-laura/` contains only `.gitkeep`, and `06-team/questions-2026-09-30.md` and `06-team/sessions/2026-11-04-results.md` do not exist. Punchlist items `P2–P7` and `P9` remain `Open` in `06-team/punchlist.md`.
2. **Cancelled meeting:** `06-team/sessions/2026-11-04-session.md` was explicitly **cancelled** on 4 November; never describe it as a completed rehearsal.
3. **Do not invent student attributions:** Do **not** credit individual students with discovering the `$19,892` financing error, rejecting the AI-income thesis, or authoring specific model edits unless verified human testimony is collected first.
4. **Authentic reflection material already available (AI/human split kept honest):** The strongest verified competition-experience themes are: (a) shifting governance from a student polyvalence model (23 Sep) to AI-led quantitative research under Team Leader oversight (29 Sep / 7 Oct), plus adding a fifth teammate mid-window; (b) platform execution realities (`0/200` trades on 21 Oct, ~8% after-hours ETF spreads, 300-character note caps, intraday fill drift, and the `B-T-4.500-15052038` accrued-interest/coupon quirk); (c) the rigorous **4 November self-audit reversal** correcting the `$19,892` 2027 cash feasibility error before locking the IPS; and (d) honestly owning the **0% global-stock implementation gap** at the 6 November freeze rather than hiding it behind market-value profit.
5. **Mandatory open human inputs:** Collect genuine first-hand reflections from the five students before drafting the Team Reflection section, and disclose actual generative AI use (`Claude` and `Codex`) in APA format as explicitly required by `2026_WGY_Final Report-FINAL.pdf` (p. 2).

---

## 9. Decision Implications, Primary Sources, Assumptions & Limitations

### Decision Implications for Final Report Drafting
1. **Adopt Convention A for the Section 2 Table (pending Team Leader sign-off):** Present all 8 holdings plus `$85,781.79` original unspent Cash at all-in outlay (`$214,218.21` invested + `$85,781.79` cash = `$300,000.00`), formatted with exact cents and 1-decimal percentages (`100.0%` exact sum). Explicitly label the table as a presentation/accounting convention and disclose `$2,093.93` purchased accrued interest and `$125.00` capitalized commissions in a table note.
2. **Enforce strict label discipline:** Classify `IBTO`, `IBTP`, and `IBTQ` as `Treasury ETF` (never `Stock` or `Equity` despite StockTrak's UI header). Record `0%` global stocks explicitly.
3. **Segregate statement cash and prohibit WInS gains in Laura's projections:** Report `$85,781.79` (21 Oct original cash), `$86,039.21` (reconstructed 6 Nov freeze cash including `$257.42` 2 Nov distributions), and `$87,912.96` (18 Nov cash including `$1,873.75` coupons) separately, and keep all `$2,131.17` of WInS income and `+$4,953.79` unrealized gains out of Laura's 2027 (`$300,000`) + 2028 (`$150,000`) modeling.
4. **Use true Treasury schedules, not WInS quirks, in long-term projections:** Model `912810PX0` (`4.500% 15-May-2038`) on its real May 15 / Nov 15 coupon schedule (as `operating_audit_2026_11_04.py` already does), ignoring WInS's anomalous 65-day accrued interest and missing Nov 15 coupon.
5. **Explain the 0% stock gap honestly alongside Year-1 real-case staging:** Do not pretend the WInS portfolio implemented the 40% Gift equity allocation (`-$19,477` to `-$34,313` gap depending on operating earmark), while separately showing why Laura's real `$300,000` (2027) + `$150,000` (2028) plan deploys Year-1 capital to operating protection before funding the 40/60 Gift Portfolio from 2028 surplus.
6. **Complete human gates before drafting:** Record Team Leader confirmation of Convention A in the repository (`deliverable-specs.md` / `state.md`), confirm school-letter readiness, and collect authentic student reflections to combine with the APA generative AI disclosure.

### Primary & Repository Sources (All External URLs Verified HTTP 200 on 2 December 2026)
- **Repository records & scripts:**
  - `00-competition/RULE-AUTHORITY.md`; `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`; `00-competition/deliverable-specs.md`; `00-competition/competition-brief.md`; `00-competition/evaluation-criteria.md`; `00-competition/week-4-email-2026-10.md`; `00-competition/week-5-email-2026-10.md`
  - `04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`; `04-portfolio/evidence/wins-holdings-observed-2026-11-18.csv`; `04-portfolio/trade-log.md`; `04-portfolio/trading-notes.md`; `04-portfolio/trading-notes-drafts.md`; `04-portfolio/wins-instruments.md`; `04-portfolio/wins-verification-2026-11-18.md`
  - `03-modeling/src/wins_reconcile_2026_11_18.py`; `03-modeling/output/wins_reconcile_2026_11_18.json`; `03-modeling/output/wins_reconcile_2026_11_18_run.txt`; `03-modeling/src/operating_audit_2026_11_04.py`; `03-modeling/output/operating_audit_2026_11_04_run.txt`; `03-modeling/src/ladder_reprice_2026_10_21.py`
  - `05-deliverables/01-trading-notes-analysis/draft.md`; `05-deliverables/02-investment-policy-statement/submitted.md`; `05-deliverables/02-investment-policy-statement/submission-record.md`; `05-deliverables/03-final-report/working-plan.md`
  - `02-strategy/strategy-2026-11-04.md`; `99-admin/decision-log.md`; `99-admin/state.md`; `99-admin/ai-use-log.md`; `99-admin/roster-confirmation-email.md`; `06-team/punchlist.md`; `06-team/sessions/2026-09-30-session.md`; `06-team/sessions/2026-11-04-session.md`
- **External primary market, issuer, and tax accounting sources (never used for competition rules):**
  - Internal Revenue Service (IRS). *Publication 550: Investment Income and Expenses* (treatment of accrued interest on bonds bought between interest dates and capitalized commissions in cost basis). Accessed 2 December 2026: https://www.irs.gov/publications/p550
  - U.S. Department of the Treasury / TreasuryDirect. *Treasury Bonds* (semi-annual interest schedule and principal repayment at maturity). Accessed 2 December 2026: https://www.treasurydirect.gov/marketable-securities/treasury-bonds/
  - U.S. Department of the Treasury / TreasuryDirect Securities Search API (accessed 2 December 2026 for CUSIPs, dated dates, original issue dates, and maturities):
    - `912810PT9` (4.750% 15-Feb-2037): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810PT9
    - `912810PX0` (4.500% 15-May-2038): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810PX0
    - `912810QD3` (4.375% 15-Nov-2039): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810QD3
    - `912810QL5` (4.250% 15-Nov-2040): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810QL5
    - `912810QT8` (3.125% 15-Nov-2041): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810QT8
  - U.S. Securities and Exchange Commission (SEC), Investor.gov. *Bonds* (accrued interest and interest-rate price sensitivity). Accessed 2 December 2026: https://www.investor.gov/introduction-investing/investing-basics/investment-products/bonds-or-fixed-income-products/bonds
  - BlackRock / iShares official Fact Sheets & Summary Prospectuses (0.07% expense ratio, ~15 December target termination dates, non-guaranteed payout mechanics). Accessed 2 December 2026:
    - `IBTO` Fact Sheet: https://www.ishares.com/us/literature/fact-sheet/ibto-ishares-ibonds-dec-2033-term-treasury-etf-fund-fact-sheet-en-us.pdf
    - `IBTP` Fact Sheet: https://www.ishares.com/us/literature/fact-sheet/ibtp-ishares-ibonds-dec-2034-term-treasury-etf-fund-fact-sheet-en-us.pdf
    - `IBTQ` Fact Sheet: https://www.ishares.com/us/literature/fact-sheet/ibtq-ishares-ibonds-dec-2035-term-treasury-etf-fund-fact-sheet-en-us.pdf
    - `IBTO` Summary Prospectus: https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2033-term-treasury-etf-10-31.pdf
    - `IBTP` Summary Prospectus: https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2034-term-treasury-etf-10-31.pdf
    - `IBTQ` Summary Prospectus: https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2035-term-treasury-etf-10-31.pdf

### Key Assumptions & Limitations
1. **Freeze-date cash is reconstructed, not an observed 6 November statement:** Assumes the `All` view captured 18 November (`08/18/2026–11/18/2026`) captures every posted ledger entry through 6 November.
2. **Unobserved StockTrak internal ledger precision and valuation:** Retaining the 5-decimal `price_paid_ui` coupon fields reconciles 18 November cash to `$87,912.96`, whereas cent-rounded `amount_signed_usd` rows sum `$0.01` higher (`$87,912.97`). Likewise, the `-$504.02` gap to the UI `Portfolio Value` header and `+$2,377.77` gap to `Total Market Value Long` cannot be explained without StockTrak's internal pricing code and are left unadjusted.
3. **Dated scenario diagnostics are not live certifications:** The `$29,799.10–$37,089.32` operating earmarks in Section 7 come from `operating_audit_2026_11_04.py` under specific conservative rules (`0%` coupon reinvestment, `0%` prior fund distributions, `2%` cushion, `0%–10%` terminal fund haircuts) and are not live quotes or final reserve prescriptions.
4. **Handout accounting silence:** Because `00-competition/RULE-AUTHORITY.md` forbids consulting outside rule interpretations, selecting Convention A (`$300,000.00` all-in cost + `$85,781.79` cash) remains an internal presentation/accounting choice requiring Team Leader approval.
