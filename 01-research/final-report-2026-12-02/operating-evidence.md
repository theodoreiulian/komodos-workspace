# Operating-Commitment Evidence, Primary Mechanics, and Cash-First Fallback Audit

**Date:** 2 December 2026  
**Track / Author:** Operating-Commitment Research Memo (prepared for the model owner and lead strategist)  
**Governing Policy:** Frozen 4 November 2026 Investment Policy Statement (`05-deliverables/02-investment-policy-statement/submitted.md`)  
**Actual Portfolio Record:** `04-portfolio/trade-log.md`, `04-portfolio/wins-verification-2026-11-18.md`, `03-modeling/src/wins_reconcile_2026_11_18.py`  
**Client & Rules Authority:** `00-competition/RULE-AUTHORITY.md`, `00-competition/source-documents/2026_WGY_Gao Case Study-FINAL.pdf`, `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`  
**Prior Operating Audit Reference:** `03-modeling/src/operating_audit_2026_11_04.py`

> **Evidence Labels Used Throughout This Memo (`AGENTS.md` standard):**  
> - **CASE FACT:** Fixed client timeline, budgets, or obligations stated in the archived Wharton case or Final Report handout (`$300,000` on 1 Jan 2027, `$150,000` on 1 Jan 2028, ten fixed `$50,000` payments on 1 Jan 2033–2042, and exclusion of WInS gains/losses from client projections).  
> - **OBSERVED WInS DATA:** Actual executed orders, quantities, fills, cash, and income recorded in the team's StockTrak/WInS simulator account through 18 Nov 2026.  
> - **ISSUER/REGULATORY FACT:** Contractual bond terms, TreasuryDirect issuance data, 31 CFR Part 356 rules, or BlackRock/iShares legal prospectus/schedule disclosures verified from primary sources on 2 Dec 2026.  
> - **MARKET DATA:** Official U.S. Treasury Daily Par Yield Curve rates, Federal Reserve H.15/FRED series, and iShares fund NAV/holdings/yield figures as of their stated observation dates.  
> - **POLICY CHOICE:** Deliberate team rule established in the frozen 4 Nov IPS (for example, sizing operating protection for a `2%` cushion = `$51,000`/year cumulative target, `0%` assumed interest on cash, and zero borrowing or equity reliance for operations).  
> - **MODEL ASSUMPTION:** Explicit scenario assumptions about future prices, rate shifts, fund haircuts, distribution tiers, or Jan-1 crossing delays.  
> - **MODEL RESULT:** Deterministic ledger and optimization outputs computed from the stated inputs.

---

## Executive Summary (6 Decision-Ready Takeaways)

1. **Primary-Source Instrument Split (Contractual Bonds vs. Non-Guaranteed Funds):**  
   All five individual US Treasury bonds held in WInS (`912810PT9`, `912810PX0`, `912810QD3`, `912810QL5`, `912810QT8`) pay contractually fixed semi-annual coupons and `$1,000` principal per unit at maturity under **31 CFR §356.30(a)**: if a payment falls on a weekend or Federal Reserve holiday, Treasury pays on the **next business day without additional interest** (`17` of `60` Feb/May/Aug/Nov-15 dates shift `+1` to `+2` days over 2027–2041, and **zero bond payments ever cross 1 January**). By contrast, `IBTO`, `IBTP`, and `IBTQ` are defined-maturity exchange-traded funds (**ETFs** — funds traded on stock exchanges that hold baskets of bonds). They distribute income **monthly in cash** with **no issuer dividend reinvestment plan (DRIP)**, deduct a `0.07%` annual expense ratio, terminate **"on or about December 15"** (with Board authority to extend), deduct expected liquidation costs from final Net Asset Value (**NAV** — per-share value of underlying holdings minus liabilities), and explicitly **do not guarantee a predetermined payout at maturity**.

2. **Empirical Liquidation Timing & the Saturday 15 Dec 2035 (`IBTQ`) Cliff:**  
   BlackRock's official October 15, 2026 Prospectus Supplement (`IS-A-IBDR-IBTG-IBHF-1026`) for the currently terminating Dec 2026 fund (`IBTG`) establishes the live operational schedule: last trading day **Dec 15**, Nasdaq trading suspended prior to market open **Dec 16** (with no assured secondary market Dec 16–18), final NAV calculated at close on **Dec 15** net of liquidation costs, and cash proceeds sent **"on or about December 18, 2026, subject to their brokerage firm's processes."** Critically, **15 December 2035 (`IBTQ` — our largest holding, 1,583 shares covering both 2036 and 2037) falls on a Saturday**, pushing liquidation settlement into Christmas week (~Dec 19–20, 2035) with barely ~6–7 US business days before 1 Jan 2036. In addition, iShares' Dec 2, 2026 Distribution Schedule confirms year-end excise-tax distributions pay on **Jan 4–5 of the following calendar year**. Any brokerage lag or Board extension crossing 1 Jan causes an immediate **`$5,998–$11,690` cash deficit on 1 Jan 2036** in a tightly sized `1.5×` ETF-completed ladder — unless buffered by upfront cash or prevented by an early-December secondary-market sale rule.

3. **Exact Maturity Matching, the 2036 Gap, and the Late-2037 Bridge:**  
   Two calendar bridges shape our 10-year ladder:
   - **The 2036 Gap (Simulator Anomaly):** No held bond or fund matures in 2036. On 21 Oct 2026, the team skipped the Feb-2036 Treasury (`912810FT0`, `4.500%` due 15-Feb-2036) because WInS quoted it at `103.164` clean (`4.19%` yield) versus `96.082` (`5.036%` yield) on the Dec 1 curve — a `7.08`-point price distortion. Instead, `IBTQ` (`Dec 2035`) was double-sized to carry cash across **all 12.5 months of 2036** into 1 Jan 2037, making **1 Jan 2037** the deepest cash trough of bond-matched ladders.
   - **The Late-2037 Bridge (Market Issuance Reality):** Querying TreasuryDirect's full marketable security database (`TA_WS`) confirms **zero US Treasury bonds mature in August or November 2037** anywhere in the US market (only 15-Feb-2037 and 15-May-2037 exist, and WInS lists only 15-Feb-2037). Because 15-Feb-2037 falls on Sunday and Monday 16-Feb-2037 is Washington's Birthday, principal pays **Tuesday 17 Feb 2037** — 47 days *after* the 1 Jan 2037 bill and **318 days (~10.5 months) before** the 1 Jan 2038 bill, sitting in cash at `0%` assumed interest across mid- and late-2037. Likewise, 15-May-2038 (Saturday) pays **Monday 17 May 2038** (**229 days** before 1 Jan 2039).

4. **December 1, 2026 Treasury Curve — Anchor, Not Future Price:**  
   Official US Treasury Constant Maturity (**CMT**) par yields as of **1 December 2026** (published `2026-12-01T20:46:43.083Z`; 2 Dec had not posted as of ~15:46 ET on 2 Dec) sit at `4.32%` (3m), `4.69%` (1y), `4.84%` (2y), `4.89%` (5y), `4.96%` (7y), **`5.06%` (10y)**, `5.46%` (20y), and `5.41%` (30y) — 7 bps below 21 Oct (`5.13%` 10y) and 20 bps above the 6 Nov trading freeze (`4.86%` 10y). Pricing our exact 8 WInS holdings for 1 Jan 2027 settlement on the Dec 1 curve yields **`$214,422.70`** (including accrued interest and `$125` commissions), nearly identical to actual 21 Oct execution (`$214,218.21`). Because CMT rates are monotone-convex interpolations of indicative bid-side on-the-run quotes and 10y yields moved **40 bps in six weeks** (`5.26%` → `4.86%`), Dec 1 spot informs realistic initial costing and rate-shock bounds, **never guaranteed 2027 or 2028 transaction prices**.

5. **Cash-First Zero-Reinvestment Fallback Verdict (`YES`, Feasible — With a Superior Bond+Cash 2028 Alternative):**  
   Tying 2027 strictly to our **exact 1× WInS holdings** (`$214,422.70` on Dec 1 curve, leaving `$85,577.30` cash) and topping up in 2028 **purely with 0%-interest cash (`T1`/`T2`)** funds all ten `$50,000` bills plus a `2%` cushion (`$510,000` cumulative target) with zero borrowing, zero reinvestment, zero stock rescue, and complete immunity to simultaneous Jan-1 slips by all three ETFs:
   - Under the strictest audit floor (**`F0`**: `$0` interim ETF distributions + `10%` terminal NAV haircut), `T1` uses `$121,517.84` of the `$150,000` 2028 contribution, releasing **`$28,482.16`** of verified Gift surplus (`$38,482.16` at `0%` cushion), and survives parallel falling-rate shocks down to **`-144.6 bps`** (`2%` cushion) / **`-190.5 bps`** (`$50k` strict).
   - Under current-coupon zero-reinvestment ETF distributions (**`F2`** + `10%` NAV haircut), `T2` uses `$96,854.53` in 2028, releasing **`$53,145.47`** of Gift surplus and surviving **`-253.8 bps`**.
   - **Superior recommended build (`T3`/`T4`):** Completing the 2028 top-up with **additional 2037–2041 Treasury bonds (`[14, 14, 14, 21, 11]` units = `$68,643.05`) plus cash — and zero new ETFs** — adds **`+$42,051`** to Gift surplus (**`$70,533.25` under `F0` / `$95,195.25` under `F2`**), deepens falling-rate resilience to **`-252.2 bps` (`F0`) / `-326.2 bps` (`F2`)**, and **preserves 100% structural immunity to a Jan-1 crossing slip** (`$0` extra cash needed).

6. **Truthful Beginning-2033 Operating Reserve Definition:**  
   Per the Case Study (p. 3), Laura sets aside the **operating reserve** at the start of 2033 *before* paying Bill #1 (`$50,000`) or deciding the facility gift. Any single dollar number without a stated valuation lens is misleading. The Final Report and unified model must report **four reconciled views together**: (a) **Committed Original Capital** (2027+2028 dollars locked in), (b) **1 Jan 2033 Pre-Bill-1 Physical Holdings** (exact cash on hand + ETF shares + bond par), (c) **1 Jan 2033 Mark-to-Market Value across 2%–6% 2033 yields** (e.g., `$416k–$474k` pre-Bill-1 for `T3` — always below `$500k` at positive rates even when 100% funded), and (d) **Scheduled Undiscounted Cash-Flow Capacity** (`≥ $510,000` across 2033–2042).

---

## 1. Authoritative Primary-Source Verification of Held Instruments & Legal Conventions

### 1.1 The Five Held Individual US Treasury Bonds (and Skipped Feb-2036 Bond)

**Plain-English definition:** A **US Treasury bond** is a direct loan to the US government that pays a fixed dollar amount of interest (**coupon**) every six months and returns its face value (**par value**, `$1,000` per unit) on a fixed **maturity date**. **Accrued interest** is the portion of the next six-month coupon already earned by the seller between the last coupon date and the day a buyer settles the purchase; the buyer reimburses the seller for it upfront and then collects the full six-month coupon on the next payment date.

Verified directly against the US Treasury Bureau of the Fiscal Service (`TA_WS` marketable securities database) and **31 CFR Part 356** (the federal regulation governing marketable US Treasury securities):

| CUSIP (**ISSUER FACT**) | Security (WInS ID) | Orig Term / Dated Date | Oct 21 WInS Held (**OBS. DATA**) | Coupon / $1,000 (Semi-Annual) | Scheduled Maturity (**ISSUER FACT**) | Holiday-Adjusted Pay Date (`31 CFR §356.30(a)`) | Days Before Jan 1 Next Bill | Jan 1, 2027 AI / $1k (**CALC.**) | Jan 1, 2028 AI / $1k (**CALC.**) |
|---|---|---|---:|---:|---|---|---:|---:|---:|
| `912810FT0` | T-BOND 4.500% 15-Feb-2036 *(skipped)* | 30Y / 15-Feb-2006 | `0` units | `$22.500` (Feb 15 / Aug 15) | Fri 15-Feb-2036 | Fri 15-Feb-2036 (`+0d`) | **321 d** (to 2037) | `$16.9973` | `$16.9973` |
| `912810PT9` | `B-T-4.750-15022037` | 30Y / 15-Feb-2007 | **29** (`$29,000` par) | `$23.750` (Feb 15 / Aug 15) | **Sun 15-Feb-2037** | **Tue 17-Feb-2037** (`+2d`) | **318 d** (to 2038) | `$17.9416` | `$17.9416` |
| `912810PX0` | `B-T-4.500-15052038` | 29Y9M / 15-May-2008 | **30** (`$30,000` par) | `$22.500` (May 15 / Nov 15) | **Sat 15-May-2038** | **Mon 17-May-2038** (`+2d`) | **229 d** (to 2039) | `$5.8425` | `$5.8104` |
| `912810QD3` | `B-T-4.375-15112039` | 30Y / 15-Nov-2009 | **31** (`$31,000` par) | `$21.875` (May 15 / Nov 15) | Tue 15-Nov-2039 | Tue 15-Nov-2039 (`+0d`) | **47 d** (to 2040) | `$5.6802` | `$5.6490` |
| `912810QL5` | `B-T-4.250-15112040` | 30Y / 15-Nov-2010 | **32** (`$32,000` par) | `$21.250` (May 15 / Nov 15) | Thu 15-Nov-2040 | Thu 15-Nov-2040 (`+0d`) | **47 d** (to 2041) | `$5.5180` | `$5.4876` |
| `912810QT8` | `B-T-3.125-15112041` | 30Y / 15-Nov-2011 | **33** (`$33,000` par) | `$15.625` (May 15 / Nov 15) | Fri 15-Nov-2041 | Fri 15-Nov-2041 (`+0d`) | **47 d** (to 2042) | `$4.0573` | `$4.0350` |

**Verified Federal Payment & Accrued-Interest Rules (`ISSUER/REGULATORY FACT`):**
1. **Weekend / Federal Reserve Holiday Rule (`31 CFR §356.30(a)`):** Treasury pays principal and semi-annual interest on the scheduled date unless that day is a Saturday, Sunday, or a day on which the Federal Reserve System is closed, in which case payment occurs **on the next business day without additional interest**.
   - **Calendar Audit (2027–2041):** Out of `60` scheduled Feb/May/Aug/Nov-15 bond payment dates from 2027 through 2041, **`17` shift by `+1` or `+2` calendar days** (for example: `15-Feb-2027` Mon Washington's Birthday → `Tue 16-Feb-2027`; `15-May-2027` Sat → `Mon 17-May-2027`; `15-Feb-2037` Sun + `16-Feb-2037` Mon Washington's Birthday → `Tue 17-Feb-2037`; `15-May-2038` Sat → `Mon 17-May-2038`). **Crucially, zero Treasury bond coupon or maturity payments ever cross 1 January** — the latest annual bond payment occurs around 15–17 November, at least `45` calendar days ahead of the next 1 January bill.
2. **Accrued Interest Convention (`31 CFR Part 356, Appendix B`):** Accrued interest uses **Actual/Actual (ICMA)** day counts over the exact half-year period:
   $$\text{Accrued Interest per \$1,000} = \left(\frac{\text{Annual Coupon Rate}}{2}\right) \times \$1,000 \times \frac{\text{Days from Prior Coupon Date to Settlement}}{\text{Exact Days in Half-Year Period}}$$
   - *Worked Arithmetic (`912810PT9` for 1 Jan 2027):* Prior coupon `15-Aug-2026` to `1-Jan-2027` = `139` days; full half-year `15-Aug-2026` to `15-Feb-2027` = `184` days; semi-annual coupon = `$23.75`. Thus `$23.75 × (139 / 184) = $17.9416` per `$1,000` face (`29 × $17.9416 = $520.31`).
   - *Leap-Year Check (`912810PX0` for 1 Jan 2028):* `15-Nov-2027` to `1-Jan-2028` = `47` days; `15-Nov-2027` to `15-May-2028` = `182` days (2028 has Feb 29) versus `181` days in 2026–2027. Thus Jan 1, 2028 AI is `$22.50 × (47 / 182) = $5.8104` per `$1,000` vs `$5.8425` (`47/181`) in 2027.
   - Standard secondary US Treasury and US equity/ETF settlement is **T+1** (one business day after trade date).
3. **WInS 18 Nov 2026 Verification Check (`OBSERVED WInS DATA`):** On 15–16 Nov 2026, WInS posted the exact expected semi-annual coupons for our three Nov-15 bonds (`31 × $21.875 = $678.125`, `32 × $21.25 = $680.00`, `33 × $15.625 = $515.625`, totaling `$1,873.75`), bringing cash from the reconstructed 6 Nov freeze balance (`$86,039.21`) to observed 18 Nov cash (`$87,912.96`). Per the Final Report handout (p. 3–4), WInS balances and post-trade gains/income are **not** carried into Laura's 2027 projections.

---

### 1.2 The Three Held iShares iBonds Term Treasury ETFs (`IBTO`, `IBTP`, `IBTQ`) + Live Maturing Benchmark (`IBTG`)

**Plain-English definition:** A **target-maturity Treasury ETF** (here, BlackRock's *iShares iBonds Dec Term Treasury ETFs*) is a stock-exchange-traded fund that holds US Treasury notes maturing within a single target calendar year (`Jan 1 – Dec 15`), pays out bond interest monthly as cash dividends, and shuts down ("liquidates") around **December 15** of that target year, paying shareholders their share of whatever cash sits in the fund.

Verified from the **27 Feb 2026 Summary Prospectuses**, **27 Feb 2026 Statutory Prospectus + 15 Oct 2026 Supplement**, **30 Sep 2026 Fact Sheets**, **2 Dec 2026 Distribution Schedule**, and **1 Dec 2026 live daily holdings CSVs**:

| Metric (**ISSUER / MARKET DATA, as of Dec 1, 2026 unless noted**) | `IBTO` (Dec 2033) | `IBTP` (Dec 2034) | `IBTQ` (Dec 2035) | `IBTG` (Dec 2026 — live maturing comparator) |
|---|---|---|---|---|
| **CUSIP / Listing Exchange** | `46436E148` / Nasdaq | `46438G646` / Nasdaq | `46438G422` / Nasdaq | Product ID `312457` / Nasdaq |
| **Launch Date** | 27 Jun 2023 | 11 Jun 2024 | 25 Mar 2025 | 25 Feb 2020 |
| **Underlying Index** | ICE 2033 Maturity US Treasury Index | ICE 2034 Maturity US Treasury Index | ICE 2035 Maturity US Treasury Index | ICE 2026 Maturity US Treasury Index |
| **Expense Ratio (after waiver)** | `0.07%` | `0.07%` | `0.07%` | `0.07%` |
| **Prior-Year Portfolio Turnover (Prospectus)** | `2%` | `14%` | `88%` | — |
| **Held in WInS (`OBS. DATA`, 21 Oct 2026)** | **744 sh** @ `$23.21` (`$17,268.24`) | **735 sh** @ `$24.33` (`$17,882.55`) | **1,583 sh** @ `$23.95` (`$37,912.85`) | `0` sh *(benchmark only)* |
| **Shares Outstanding / AUM (Dec 1, 2026)** | `22,150,000` / `$513.70M` | `15,550,000` / `$378.57M` | `12,900,000` / `$309.14M` | `72,550,000` / `$1,655.4M` *(NAV×sh)* |
| **Official NAV / Closing Price (Dec 1, 2026)** | **`$23.1919`** (`$23.191894`) | **`$24.3451`** (`$24.345090`) / `$24.36` | **`$23.9647`** (`$23.964717`) / `$23.96` | **`$22.8176`** (`$22.817609`) / `$22.82` |
| **Treasury Notes Held (Dec 1, 2026)** | **15** (Jan 31 – Nov 15, 2033) | **4** (Feb/May/Aug/Nov 15, 2034) | **4** (Feb/May/Aug/Nov 15, 2035) | **1** (`91282CJP7`, 4.38% Dec 15, 2026) + `84.67%` Treasury MMF (`-64.21%` USD cash payable) |
| **Effective Duration / WAM (Dec 1, 2026)** | `5.63 yrs` / `6.59 yrs` | `6.35 yrs` / `7.58 yrs` | `6.99 yrs` / `8.58 yrs` | **`0.12 yrs` / `0.23 yrs`** |
| **Convexity (Sep 30, 2026 Fact Sheet)** | `0.38` | `0.49` | `0.60` | — |
| **Avg YTM (iShares / CSV MV-wt, Dec 1)** | `4.96%` (`4.961%`) | `4.99%` (`4.990%`) | `5.02%` (`5.025%`) | `4.01%` (note YTM `4.13%`, MMF `3.96%`) |
| **30-Day SEC Yield (Nov 30) / 12m Trailing** | `4.81%` / `4.24%` | `4.85%` / `4.13%` | `4.88%` / `n/a` | **`3.71%`** |
| **Weighted Avg Clean Px / Par-Wt Coupon** | `95.36` / `4.117%` | `94.59` / `4.128%` | `94.80` / `4.281%` | `100.01` / `4.380%` |
| **(Bond Par + Net Cash) / Share vs Dec 1 NAV** | **`$24.1344`** (`+4.06%`) | **`$25.5538`** (`+4.97%`) | **`$25.0805`** (`+4.66%`) | `$21.9785` (`-3.68%` incl. accrual/dist timing) |
| **Gross Annual Coupon/sh → Net of `0.07%` Fee** | `$0.9935` → **`$0.9773`/yr** (`$0.0814`/mo) | `$1.0545` → **`$1.0374`/yr** (`$0.0865`/mo) | `$1.0735` → **`$1.0567`/yr** (`$0.0881`/mo) | `$0.7625` → `$0.7465`/yr |
| **Nominal Termination Date (`Dec 15`)** | **Thu 15 Dec 2033** | **Fri 15 Dec 2034** | **Sat 15 Dec 2035** *(weekend!)* | **Tue 15 Dec 2026** *(live payout Dec 18)* |

**Mandatory Legal & Operational Disclosures Verified in Primary iShares Documents (`ISSUER/REGULATORY FACT`):**
1. **No Guaranteed Maturity Amount (Summary Prospectuses, p. S-2):** *"The Fund is a term fund that will terminate on or about December 15, [2033/2034/2035], at which time it will distribute its remaining net assets to shareholders pursuant to a plan of liquidation. The Fund does not seek to return any predetermined amount at maturity or in periodic distributions."*
2. **Final-6-Months Cash Transition & Declining Yield Risk (Summary Prospectuses, pp. S-2–S-3):** Qualifying holdings are fixed-coupon USD Treasury notes/bonds (`≥ $1B` outstanding ex-SOMA; no TIPS, T-bills, or STRIPS) maturing between **January 1 and December 15** of the target year. During the last six months, as bonds mature, proceeds move into remaining index notes or cash/money market funds (`BLK CSH FND TREASURY SL AGENCY`, incurring any underlying fund expenses unless waived for affiliated BFA funds). As `IBTG` demonstrates live on Dec 1, 2026 (14 days before termination), Effective Duration collapses to `0.12 yrs` and 30-day SEC yield drops to `3.71%` (`~60 bps` below 1-month Treasury bills).
3. **Board Right to Extend Termination Date (Summary Prospectuses, p. S-2):** Termination was approved upon establishment without requiring a future shareholder vote, *and* *"The Board may extend the termination date if a majority of the Board determines the extension to be in the best interest of the Fund."*
4. **Exact Liquidation Mechanics — Live Proof from `IBTG` Supplement (`IS-A-IBDR-IBTG-IBHF-1026`, 15 Oct 2026, p. 1):**
   - **Last day of Nasdaq trading:** December 15, 2026.
   - **Trading halt:** Nasdaq suspends trading before market open on **December 16, 2026**; between Dec 16 and Dec 18, *"we cannot assure you that there will be a trading market for your shares."*
   - **Final NAV & Liquidation Costs:** Final NAV calculated at close on **December 15, 2026** **includes any expected liquidation costs borne by the Fund** plus accrued distributions.
   - **Cash Settlement Date:** Proceeds are scheduled to be sent to shareholders **"on or about December 18, 2026, subject to their brokerage firm's processes."**
5. **No Issuer Dividend Reinvestment Plan (Statutory Prospectus, p. 116):** *"No dividend reinvestment service is provided by the Trust."* Broker-dealers may optionally offer a DTC book-entry Dividend Reinvestment Program (buying whole shares on the secondary market at investor-borne rules/costs).

---

## 2. Fund Distributions, Reinvestment, Stressed Payout Tiers, Exact Maturity Matching & the Late-2037 Bridge

### 2.1 How ETF Distributions & Reinvestment Work — and Reconciling Prior Model Divergence

Because iShares provides no issuer DRIP, monthly distributions are **paid out in cash** into the investor's brokerage cash balance. Page 2 of the **iShares 2026–2028 Fund Distributions Schedule** (dated Dec 2, 2026) confirms `IBTO`, `IBTP`, and `IBTQ` follow the monthly taxable-bond schedule (Feb through Dec, with **two December distributions** — in 2026: Ex-Date Dec 1 / Pay Dec 4 and Ex-Date Dec 18 / Pay Dec 23 — plus a potential Dec 29–30 excise-tax distribution paid **Jan 4–5 of the following calendar year**). Our WInS transaction history directly confirms cash payout: on 2 Nov 2026, WInS credited `$63.45` (`IBTO`, `$0.08528`/sh vs iShares published `$0.085279`), `$59.97` (`IBTP`, `$0.08160` vs `$0.081598`), and `$134.00` (`IBTQ`, `$0.08465` vs `$0.084650`), totaling `$257.42` cash with zero shares added.

Why did the repository's two earlier models differ so sharply on the exact same `3,062` WInS ETF shares?
- **`ladder_reprice_2026_10_21.py` (Oct 21)** credited each share with `price × (1 + (YTM − 0.0007) × years)` at liquidation (`~$34.91`/sh for `IBTQ`), assuming the full Dec-2026 yield-to-maturity held untouched to Dec 2035 with zero fee/rebalance drag or final-year yield decay.
- **`operating_audit_2026_11_04.py` (Nov 4)** credited **`$0` of interim monthly distributions** and assumed terminal proceeds equaled `ref_price × (1 − haircut)` (`$21.50`/sh for `IBTQ` at a `10%` haircut — a **`$13.41`/share gap**!). That extreme assumption created the `$29,799.10` (`0%` haircut) to `$37,089.32` (`10%` haircut) cash-earmark requirement on the 2/3-scale WInS snapshot.

**Why future fund payouts are NOT fixed like individual bonds:** Look at `IBTO` vs `IBTP`/`IBTQ` on Dec 1, 2026. `IBTP` and `IBTQ` currently hold only **4 Treasury Notes** (`94.6–94.8` clean price, `+4.66%` to `+4.97%` pull-to-par), while `IBTO` already expanded from 4 notes to **15 Treasury Notes** as new 7-year Treasury notes maturing in 2033 were auctioned during 2026. Over 2027–2033, ICE will rebalance newly auctioned 7-year, 5-year, 3-year, and 2-year notes into these funds at *whatever yields and coupons exist then*. If yields fall sharply before new notes enter, new par-priced notes dilute existing coupons and pull-to-par; if yields rise, new higher-coupon notes raise distributions.

**Recommended Three-Tier Distribution & Terminal-Payout Structure (`0%` Reinvestment Throughout):**
All three tiers respect the frozen IPS rule (`0%` interest on held cash, no DRIP compounding):
- **`F0` (Strict Audit Floor):** `$0` interim monthly distributions credited; terminal liquidation = `Dec 1 NAV × (1 − h)` (`h ∈ {0%, 5%, 10%, 15%, 20%, 30%}`). Zero reliance on future fund coupon streams.
- **`F1` (Stressed Cash-Distribution Midpoint, `0%` Reinvestment):** `50%` of Dec 1 net annual coupon distributions (`$0.489` / `$0.519` / `$0.528` per sh/yr; `0.5×` in termination year) collected in 0% cash + terminal liquidation `Dec 1 NAV × (1 − h)`. Represents severe multi-year coupon compression on future index additions plus final-year money-market yield collapse.
- **`F2` (Current-Coupon Cash Basis, `0%` Reinvestment):** `100%` of Dec 1 net annual coupon distributions (`$0.9773` / `$1.0374` / `$1.0567` per sh/yr; `0.5×` in termination year for Jan–Nov cash roll-off) collected in 0% cash + terminal liquidation `Dec 1 NAV × (1 − h)`, still conservatively **ignoring** the `+4.06%–4.97%` pull-to-par embedded in current below-par holdings.

---

### 2.2 Exact Maturity Matching, the 2036 Gap, and the Late-2037 Bridge

| Bill # | Bill Due Date (**CASE FACT**) | Assigned Covering Instrument(s) | Scheduled Maturity / Termination | Holiday-Adjusted Cash Arrival (`31 CFR §356.30` / iShares) | Lead Time Before Bill & Operational Bridge |
|---:|---|---|---|---|---|
| **1** | **1 Jan 2033** | Cash earmark + 2027–32 bond coupons (`$38,850` for 1× WInS; `$54,568.75` for `T3`) | Continuous through Nov 2032 | Last 2032 bond coupon: `Mon 15 Nov 2032` | **47 d** — paid directly from accumulated cash on hand (`$151k–$246k`). |
| **2** | **1 Jan 2034** | `IBTO` (744 sh in WInS) | Thu 15 Dec 2033 | ~Tue 20 Dec 2033 *(+3–5d)* | **~12 d** — short settlement window; vulnerable to Jan-1 slip if unbuffered. |
| **3** | **1 Jan 2035** | `IBTP` (735 sh in WInS) | Fri 15 Dec 2034 | ~Wed 20 Dec 2034 *(+3–5d)* | **~12 d** — short settlement window; vulnerable to Jan-1 slip if unbuffered. |
| **4** | **1 Jan 2036** | `IBTQ` (1,583 sh in WInS) | **Sat 15 Dec 2035** *(weekend)* | ~Wed/Thu 19–20 Dec 2035 | **~12 d (~6–7 US biz days)** — **highest Jan-1 crossing risk** due to Saturday Dec 15 + holiday week. |
| **5** | **1 Jan 2037** | **THE 2036 GAP:** Excess `IBTQ` proceeds (Dec 2035) + cash buffer *(since `912810FT0` Feb-2036 skipped)* | *None in 2036* (`912810FT0` skipped) | Held as cash from Dec 2035 across all of 2036 | **~377 d (~12.5 mo)** — `912810PT9` pays 47d *after* Jan 1, 2037, making **1 Jan 2037 the tightest cash trough** of bond-matched ladders. |
| **6** | **1 Jan 2038** | **THE LATE-2037 BRIDGE:** `912810PT9` (4.750% Feb-2037) | **Sun 15 Feb 2037** *(+Mon holiday)* | **Tue 17 Feb 2037** (`+2d`) | **318 d (~10.5 mo)** — **no US Treasury bond matures Aug or Nov 2037** anywhere in the US market (`TA_WS` verified). Principal sits idle at 0% across mid/late 2037. |
| **7** | **1 Jan 2039** | `912810PX0` (4.500% May-2038) | **Sat 15 May 2038** | **Mon 17 May 2038** (`+2d`) | **229 d (~7.5 mo)** — no 2038 Aug/Nov bond in WInS; sits idle ~7.5 months at 0%. |
| **8** | **1 Jan 2040** | `912810QD3` (4.375% Nov-2039) | Tue 15 Nov 2039 | Tue 15 Nov 2039 (`+0d`) | **47 d (~6.7 wks)** — tight match, zero Jan-1 slip risk. |
| **9** | **1 Jan 2041** | `912810QL5` (4.250% Nov-2040) | Thu 15 Nov 2040 | Thu 15 Nov 2040 (`+0d`) | **47 d (~6.7 wks)** — tight match, zero Jan-1 slip risk. |
| **10** | **1 Jan 2042** | `912810QT8` (3.125% Nov-2041) | Fri 15 Nov 2041 | Fri 15 Nov 2041 (`+0d`) | **47 d (~6.7 wks)** — tight match, zero Jan-1 slip risk. |

**Why the Late-2037 Bridge Cannot Be "Fixed" by Better Bond Selection (`ISSUER FACT`):**  
Querying TreasuryDirect's complete bond/note database confirms that the *only* US Treasury bonds maturing in 2037 are `912810PT9` (`4.750%`, 15-Feb-2037) and `912810PU6` (`5.000%`, 15-May-2037) — **there was no 30-year Treasury bond issued for August 2037 or November 2037** (and 10-year Treasury notes issued in late 2026 only reach November 2036). Furthermore, WInS lists only `912810PT9` (Feb 2037). Thus, carrying cash for **318 days across 2037** (and **229 days across 2038**) is a structural market fact, not a ladder mistake — and unlike `IBTO/P/Q` in December, that long lead time completely protects Bills #6 and #7 from year-end settlement delays.

---

## 3. Prioritized Timing Stress: Crossing January 1 (`IBTO`, `IBTP`, `IBTQ`)

### 3.1 Why a January-1 Crossing Is Operationally Plausible

Primary evidence establishes four concrete mechanisms by which ETF cash can miss a **1 January** payment deadline:
1. **Tight baseline lag (`IBTG` precedent):** Even when Dec 15 is a Tuesday (`2026`), cash is only *sent* by BlackRock on Dec 18 (`+3` calendar days), subject to each broker's posting delay and international wire cutoffs (Laura's residency is in Taiwan, requiring USD availability on Jan 1).
2. **Saturday 15 Dec 2035 (`IBTQ`):** When Dec 15 lands on a Saturday (`2035`), Nasdaq cannot hold the final trading day on Dec 15; shifting final trading/suspension/liquidation into Christmas week leaves barely ~6–7 US business days before 1 Jan 2036.
3. **Board termination extension:** Every Summary Prospectus (p. S-2) permits the Board to extend the termination date without a shareholder vote.
4. **Excise-tax distributions already cross Jan 1:** The Dec 2, 2026 iShares Distribution Schedule explicitly posts year-end excise-tax pay dates of **5 Jan 2027** (for 2026) and **4 Jan 2028** (for 2027).

### 3.2 Tested Numerical Impact of a January-1 Crossing Slip (`pay_date = Jan 5` vs `Dec 18`)

| Portfolio / Scenario (**MODEL RESULT**, Dec 1 Curve Base) | On-Time Earmark (`2%` cush) | On-Time Gift Surplus | If **Only `IBTQ` Slips** Past Jan 1, 2036 | If **ALL 3 (`IBTO/P/Q`) Slip** Past Jan 1 | Extra Earmark Needed to Absorb Slip | Verdict on Jan-1 Slip |
|---|---:|---:|---:|---:|---:|---|
| **1.5× ETF-Completed Ladder** (`1×` WInS in 2027 + `0.5×` Bonds+ETFs in 2028, `F2`, `0%` hc) | `$15,489.13` | `$110,778.37` | **`-$11,689.95` DEFICIT** (2036) | **`-$11,689.95` DEFICIT** (2036) | `+$15,689.95` (cuts Gift to `$95,088`) | **FAILS unless pre-buffered** |
| **1.5× ETF-Completed Ladder** (`F2`, `10%` hc) | `$26,454.23` | `$99,813.27` | **`-$5,998.33` DEFICIT** (2036) | **`-$5,998.33` DEFICIT** (2036) | `+$9,998.33` (cuts Gift to `$89,815`) | **FAILS unless pre-buffered** |
| **1.5× ETF-Completed Ladder** (`F0`, `10%` hc) | `$61,875.36` | `$64,392.14` | **`-$5,998.33` DEFICIT** (2036) | **`-$5,998.33` DEFICIT** (2036) | `+$9,998.33` (cuts Gift to `$54,394`) | **FAILS unless pre-buffered** |
| **WInS 2/3-Scale Diagnostic** (Oct 21 ref, `F0`, `10%` hc, `$85,781.79` cash) | `$37,089.32` *(2037 bot.)* | `$48,692.47` *(rem. cash)* | — | **`$43,600.40`** earmark needed *(2036 bot.)* | `+$6,511.08` (cuts rem. cash to `$42,181`) | **Shifts bottleneck 2037→2036** |
| **WInS 2/3-Scale Diagnostic** (Dec 1 NAV, `F2`, `0%` hc, `$85,781.79` cash) | `$4,426.32` *(2037 bot.)* | `$81,355.47` *(rem. cash)* | **`$14,837.46`** earmark needed *(2036 bot.)* | **`$14,837.46`** *(2036 bot.)* | `+$10,411.14` | **Shifts bottleneck 2037→2036** |
| **`T1` Cash-Only 2028 Fallback** (`1×` WInS + Cash, `F0`, `10%` hc) | `$207,095.15` | **`$28,482.16`** | **`+$97,003.72` surplus** (2036) | **`+$97,003.72` surplus** (2036) | **`$0.00`** | **100% IMMUNE (cash bridge)** |
| **`T3` Recommended 2028 Bond+Cash Top-Up** (`1×` WInS + 2028 Bonds, `F0`, `10%` hc) | `$96,401.00` | **`$70,533.25`** | **`+$11,459.57` surplus** (2036) | **`+$11,459.57` surplus** (2036) | **`$0.00`** | **100% IMMUNE (cash bridge)** |
| **`T4` Recommended 2028 Bond+Cash Top-Up** (`1×` WInS + 2028 Bonds, `F2`, `10%` hc) | `$71,739.00` | **`$95,195.25`** | **`+$11,460.89` surplus** (2036) | **`+$11,460.89` surplus** (2036) | **`$0.00`** | **100% IMMUNE (cash bridge)** |

**Why `T1`–`T4` Are Structurally Immune While `1.5×` Breaks:**  
In `T3` and `T4`, because we add **zero extra `IBTQ` shares in 2028** and instead fund 2037 and later years using upfront cash + 2037–2041 bonds, `$45,602` of cash is already sitting inside the reserve on 1 Jan 2036 to survive the **2036→2037 gap**. Even if *every* ETF liquidation (`IBTO`, `IBTP`, and `IBTQ`) slips past 1 January simultaneously, post-bill cash on 1 Jan 2036 simply dips from `+$45,602` to **`+$11,460`** (`T3`/`T4`), never turning negative and requiring **`$0`** extra Gift capital.

**Operational Mitigation Rule (Recommended for Implementation & Monitoring):**  
Do not wait passively for December 15–18 liquidation. Instruct Laura's asset manager to **sell `IBTO` (Dec 2033), `IBTP` (Dec 2034), and `IBTQ` (Dec 2035) via Nasdaq limit orders in early December (e.g., Dec 1–10)** of each termination year. As `IBTG` proves on Dec 1, 2026 (`Dur = 0.12 yrs`), price risk in the final two weeks is tiny; selling early guarantees **T+1 cash settlement** ~3 weeks before 1 Jan at the cost of a small bid-ask spread (`5–25 bps` stress-tested).

---

## 4. December 1, 2026 US Treasury Yield Curve — What It Informs & Its Limits

### 4.1 Official Daily Treasury Par Yield Curve & Historical Context (`MARKET DATA`)

The latest published official US Treasury Constant Maturity (**CMT**) par yield curve at inspection (`~15:46 ET / 21:46 CET`, 2 Dec 2026) is **1 December 2026** (published `2026-12-01T20:46:43.083Z`; 2 Dec close had not yet published):

| Date | Source | 1 Mo | 3 Mo | 6 Mo | 1 Yr | 2 Yr | 3 Yr | 5 Yr | 7 Yr | **10 Yr** | 20 Yr | 30 Yr |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **09/29/2026** *(Initial thesis)* | FRED H.15 / CSV | 4.04 | 4.25 | 4.36 | 4.58 | 4.89 | 4.98 | 5.06 | 5.16 | **5.26** | 5.64 | 5.59 |
| **10/21/2026** *(WInS trades)* | FRED H.15 | 4.09 | 4.25 | 4.35 | 4.52 | 4.81 | 4.89 | 4.95 | 5.03 | **5.13** | 5.47 | 5.42 |
| **11/06/2026** *(Trading freeze)* | FRED H.15 | 4.02 | 4.19 | 4.23 | 4.33 | 4.51 | 4.59 | 4.64 | 4.74 | **4.86** | 5.29 | 5.26 |
| **11/18/2026** *(WInS audit)* | FRED H.15 | 4.10 | 4.34 | 4.43 | 4.62 | 4.80 | 4.84 | 4.89 | 4.96 | **5.07** | 5.44 | 5.41 |
| **11/30/2026** *(Prior close)* | FRED H.15 | 4.28 | 4.32 | 4.50 | 4.64 | 4.74 | 4.74 | 4.76 | 4.83 | **4.93** | 5.35 | 5.31 |
| **12/01/2026** *(Latest official)* | **Treasury.gov API** | **4.30** | **4.32** | **4.52** | **4.69** | **4.84** | **4.85** | **4.89** | **4.96** | **5.06** | **5.46** | **5.41** |

*(Full 12/01/2026 Treasury.gov tenors also include `1.5 Mo: 4.32%`, `2 Mo: 4.30%`, `4 Mo: 4.41%`.)*

### 4.2 Bootstrapped Zero Rates, 1-Year Implied Forwards & Bond Curve Repricing (Dec 1, 2026)

Bootstrapping semi-annual zero-coupon discount factors from the 1 Dec 2026 par curve (linear par interpolation between nodes) produces the zero-coupon yields and 1-year forward benchmarks relevant for 2028 top-up modeling:
- **Zero / 1Y-Forward Rates (`MODEL RESULT`):** `1Y` Zero `4.690%` (1Y-Fwd `5.001%`); `2Y` Zero `4.845%` (`4.936%`); `5Y` Zero `4.896%` (`4.984%`); `7Y` Zero `4.974%` (`5.058%`); `10Y` Zero `5.091%` (`5.186%`); `12Y` Zero `5.192%` (`5.290%`); `15Y` Zero `5.353%` (`5.458%`); `20Y` Zero `5.657%` (`5.685%`).
- **Model-Implied Dec 1 Clean Prices (Settle Dec 2, T+1) vs. 21 Oct WInS Execution:**
  - `912810FT0` (Feb 2036, skipped): `96.082` (`5.036%` YTM, ModDur `7.31`) vs Oct 21 WInS **`103.164`** → **`-7.08` pts difference** (confirms WInS mispriced the Feb-2036 bond).
  - `912810PT9` (Feb 2037): `97.458` (`5.070%` YTM, ModDur `7.86`) vs Oct 21 fill `97.426` (`+0.03`).
  - `912810PX0` (May 2038): `94.668` (`5.122%` YTM, ModDur `8.75`) vs Oct 21 fill `94.582` (`+0.09`).
  - `912810QD3` (Nov 2039): `92.425` (`5.185%` YTM, ModDur `9.61`) vs Oct 21 fill `91.621` (`+0.80`).
  - `912810QL5` (Nov 2040): `90.389` (`5.228%` YTM, ModDur `10.18`) vs Oct 21 fill `89.458` (`+0.93`).
  - `912810QT8` (Nov 2041): `77.849` (`5.286%` YTM, ModDur `11.27`) vs Oct 21 fill `76.601` (`+1.25`).

**1 Jan 2027 Acquisition Cost of Exact 1× WInS Holdings Across Parallel Rate Shifts (Dec 1 Curve Base + Jan 1 Accrued Interest + `$125` Commissions):**

| Parallel Yield Shift (Jan 1, 2027) | 5 Held Bonds (Dirty) | 3 Held ETFs (`IBTO/P/Q`) | Total + `$125` Comm. | % Change vs Dec 1 Spot | Residual of `$300,000` |
|---:|---:|---:|---:|---:|---:|
| **`-200 bps`** | `$171,555.07` | `$83,365.14` | **`$255,045.20`** | `+18.95%` | `$44,954.80` |
| **`-150 bps`** | `$163,271.14` | `$80,652.17` | **`$244,048.31`** | `+13.82%` | `$55,951.69` |
| **`-100 bps`** | `$155,473.21` | `$78,034.42` | **`$233,632.63`** | `+8.96%` | `$66,367.37` |
| **`-50 bps`** | `$148,130.20` | `$75,511.88` | **`$223,767.08`** | `+4.36%` | `$76,232.92` |
| **`0 bps` (Dec 1 Spot)** | **`$141,213.14`** | **`$73,084.56`** | **`$214,422.70`** | `0.00%` | **`$85,577.30`** |
| **`+50 bps`** | `$134,695.01` | `$70,752.45` | **`$205,572.47`** | `-4.13%` | `$94,427.53` |
| **`+100 bps`** | `$128,550.64` | `$68,515.56` | **`$197,191.20`** | `-8.04%` | `$102,808.80` |
| **`+200 bps`** | `$117,290.72` | `$64,327.43` | **`$181,743.16`** | `-15.24%` | `$118,256.84` |

*(For comparison, pricing the same 1× holdings at Oct 21 WInS fill clean prices plus Jan 1, 2027 accrued interest and `$125` commissions equals `$213,306.41`, leaving `$86,693.59`.)*

### 4.3 What the Dec 1 Curve Can Inform — and Why Spot Cannot Equal Future Prices

- **What it informs:** (1) Current realistic cost anchor for 1 Jan 2027 (`$214,422.70` vs `$214,218.21` Oct 21 actual execution); (2) objective verification of why WInS's Oct 21 quote on `912810FT0` (`103.164`) was an off-market outlier; (3) calibrated duration/convexity stress bounds (`-150` to `-200 bps` = `+13.8%` to `+19.0%` cost surge); (4) 1-year implied forward yields (`~5.19%–5.46%` at 10y–15y) as a market-implied central anchor for 2028 top-up pricing; and (5) current short-end rates (`4.30%–4.84%` across 1m–2y) informing the Gift Portfolio's `60%` short-Treasury return assumption.
- **What it CANNOT establish (`ISSUER FACT`):** Official **Treasury Yield Curve Methodology** (revised 18 Feb 2025) builds CMT rates via monotone-convex interpolation of **indicative bid-side quotes** on **on-the-run** (most recently auctioned) securities near 3:30 PM ET — not live ask/offer quotes on seasoned off-the-run 30-year bonds (`2007–2011` issues). More fundamentally, spot yields move daily: 10-year yields fell **40 bps** from `5.26%` (29 Sep) to `4.86%` (6 Nov) and jumped **`+13 bps` in a single day** (`4.93%` 30 Nov → `5.06%` 1 Dec). Future 1 Jan 2027 and 1 Jan 2028 prices remain uncertain; Dec 1 spot is an anchor for stress-tested projections, never a lock.

---

## 5. Cash-First Zero-Reinvestment Fallback Assessment (2027 Actual Holdings + 2028 Top-Up)

### 5.1 Master Architecture Comparison (`$300,000` in 2027 + `$150,000` in 2028; `0%` Reinvestment; Dec 1 Curve)

All models below strictly enforce the Case Study budgets (`$300,000` 1 Jan 2027, `$150,000` 1 Jan 2028), `0%` cash interest, `0%` ETF dividend reinvestment, zero borrowing, and zero equity rescue:

| Architecture (`MODEL RESULT`, Dec 1 Curve, `10%` ETF Haircut unless noted) | 2027 Sec. Spend | 2027 Cash Held | 2028 Sec. Spend | 2028 Cash Held | Total Op. Committed | **Verified Gift Surplus (`2%` cush)** | Gift Surplus (`0%` cush) | Bottleneck Year (Min Surp.) | Jan-1 Slip (`ALL 3`) Extra Cash | Falling-Rate Break-Even (`2%` cush) |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| **`T1`: Cash-First Fallback** (`1×` WInS in 2027 + **Cash-Only** 2028, **`F0`**) | `$214,422.70` | `$85,577.30` | `$0.00` | `$121,517.84` | `$421,517.85` | **`$28,482.16`** | `$38,482.16` | **2042** (`+$10,000`) | **`$0.00`** | **`-144.6 bps`** *(0%: `-190.5`)* |
| **`T2`: Cash-First Fallback** (`1×` WInS in 2027 + **Cash-Only** 2028, **`F2`**) | `$214,422.70` | `$85,577.30` | `$0.00` | `$96,854.53` | `$396,854.53` | **`$53,145.47`** *(F1: `$40,814`)* | `$63,145.47` | **2042** (`+$10,000`) | **`$0.00`** | **`-253.8 bps`** |
| **`T1-Scaled`: Pro-Rata `1.3971×` WInS** (2027) + Cash-Only 2028 (`F0`) | `$299,982.41` | `$17.59` | `$0.00` | `$86,107.04` | `$386,107.04` | `$63,892.96` *(F2: `$98,352`)* | `$73,892.96` | **2042** (`+$10,000`) | `$0.00` | *(hits `$300k` 2027 cap)* |
| **`T3`: Recommended 2028 Bond+Cash Top-Up** (`1×` WInS + `[14,14,14,21,11]` Bonds, **`F0`**) | `$214,422.70` | `$85,507.00` | `$68,643.05` | `$10,894.00` | `$379,466.75` | **`$70,533.25`** | `$78,019.18` | **2037** (`+$5,220.85`) | **`$0.00`** | **`-252.2 bps`** |
| **`T4`: Recommended 2028 Bond+Cash Top-Up** (`1×` WInS + `[14,14,14,21,11]` Bonds, **`F2`**) | `$214,422.70` | `$71,739.00` | `$68,643.05` | `$0.00` | `$354,804.75` | **`$95,195.25`** *(0%hc: `$102,505`)* | — | **2037** (`+$5,222.17`) | **`$0.00`** | **`-326.2 bps`** |
| **`T5`: Bonds+Cash MILP Benchmark** (`[43,44,45,53,44]` Bonds, 0 ETFs) | `$209,264.75` | `$9,051.00` | `$0.00` | `$149,982.00` | `$368,297.75` | `$81,702.25` | — | **2037** (`+$5,220.50`) | `n/a (0 ETFs)` | — |
| **`1.5×` ETF-Completed Ladder** (`1×` in 2027 + `0.5×` Bonds+ETFs in 2028, `F0`) | `$214,422.70` | `$11,845`.. | `$109,309.81` | `$50,030`.. | `$385,607.86` | `$64,392.14` *(slip: `$54,394`)* | — | **2036** on slip | **`+$9,998.33`** | — |

### 5.2 Tested Rate-Shock and Extreme ETF Haircut Stress Bounds (`T1`, `T2`, `T3`, `T4`)

**Parallel 2027 Rate-Shift Stress on Cash-Only 2028 Fallback (`T1` `F0` vs `T2` `F2`, `10%` ETF Haircut):**

| 2027 Rate Shift | 2027 Sec. Spend | 2027 Residual Cash | `T1` (`F0`) 2028 Top-Up (`2%`) | `T1` (`F0`) Gift (`2%` cush) | `T1` (`F0`) Gift (`0%` strict) | `T2` (`F2`) 2028 Top-Up (`2%`) | `T2` (`F2`) Gift (`2%` cush) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **`-200 bps`** | `$255,045.20` | `$44,954.80` | `$162,140.35` *(INFEASIBLE)* | **`-$12,140.35`** | **`-$2,140.35`** *(breaches `$150k`)* | `$137,477.04` | **`+$12,522.96`** |
| **`-150 bps`** | `$244,048.31` | `$55,951.69` | `$151,143.46` *(INFEASIBLE 2%)* | **`-$1,143.46`** | `+$8,856.54` *(FEASIBLE 0%)* | `$126,480.14` | **`+$23,519.86`** |
| **`-100 bps`** | `$233,632.63` | `$66,367.37` | `$140,727.77` | `+$9,272.23` | `+$19,272.23` | `$116,064.46` | `+$33,935.54` |
| **`-50 bps`** | `$223,767.08` | `$76,232.92` | `$130,862.23` | `+$19,137.77` | `+$29,137.77` | `$106,198.91` | `+$43,801.09` |
| **`0 bps` (Dec 1)** | `$214,422.70` | `$85,577.30` | **`$121,517.84`** | **`+$28,482.16`** | **`+$38,482.16`** | **`$96,854.53`** | **`+$53,145.47`** |
| **`+100 bps`** | `$197,191.20` | `$102,808.80` | `$104,286.35` | `+$45,713.65` | `+$55,713.65` | `$79,623.03` | `+$70,376.97` |

**Extreme Terminal ETF NAV Haircut Sensitivity (`0%` to `30%`, Dec 1 Curve, `2%` Cushion):**  
Because total Dec 1 NAV of the `3,062` held ETF shares is exactly `$73,084.56`, **each additional `+5%` terminal NAV haircut requires `0.05 × $73,084.56 = $3,654.23` of extra cash**:
- `0%` haircut: `T1` Gift `$35,790.61` | `T3` Gift `$77,841.71` | `T4` Gift `$102,503.71`
- `10%` haircut *(audit base)*: `T1` Gift `$28,482.15` | `T3` Gift `$70,533.25` | `T4` Gift `$95,195.25`
- `20%` haircut: `T1` Gift `$21,173.69` | `T3` Gift `$63,224.79` | `T4` Gift `$87,886.79`
- `30%` haircut *(catastrophic)*: `T1` Gift **`$13,865.24`** | `T3` Gift **`$55,916.34`** | `T4` Gift **`$80,578.34`**

**Severe 2028-Only Rate Drop + ALL-3 Jan-1 Slip (`T3` Joint Stress `C3d`):**  
If 2027 executes at Dec 1 spot (`$214,422.70`), then rates collapse **`-150 bps` in 2028**, *and* all three ETFs suffer a `10%` haircut **plus** a simultaneous Jan-1 crossing slip, re-optimizing 2028 bonds to `[14, 14, 15, 15, 16]` units + `$11,424` cash (`$89,409.97` 2028 spend) still keeps all ten bills `100%` covered with the `2%` cushion (`$5,325.85` min surplus in 2037) and preserves **`$60,590.34`** of Gift capital.

**Decision Implication for Model Owner:**  
1. **Primary Operating Baseline (`T3` / `T4`):** Anchor Laura's integrated model on **`1×` actual WInS holdings in 2027 + 2028 Treasury Bond (`[14,14,14,21,11]` units of 2037–41 bonds) + cash completion, adding ZERO extra ETFs**. That preserves the exact WInS architecture in Stage 1, locks in `$70,533` (`F0`) to `$95,195` (`F2`) of verified Gift surplus, beats a `1.5×` ETF-completed ladder on both surplus and slip-safety, and keeps operations funded even under `-252 bps` falling-rate shocks or `30%` ETF haircuts.
2. **Strict Cash-Only Fallback Floor (`T1` / `T2`):** Separately document `T1`/`T2` (`$28,482` `F0` / `$53,145` `F2` Gift surplus) to prove that even if 2028 purchases **no additional securities at all**, all ten bills remain covered purely in `0%` cash without borrowing or equity reliance.

---

## 6. Truthful Beginning-2033 Operating Reserve Definition & Run-Down Schedule

Per the Case Study (p. 3), at the **beginning of 2033 — before paying Bill #1 (`$50,000`) or making the facility contribution — Laura must set aside the operating reserve**, and we must specify its **size, initial asset composition, and evolution over time**.

### 6.1 Why Four Reconciled Lenses Are Required (No Single Number Suffices)

Reporting a single dollar figure without specifying its accounting lens creates confusion:
- Calling the reserve `"$500,000"` confuses undiscounted future bills with 2033 cash value or committed 2027–28 capital.
- Calling the reserve `"$379,467"` (committed original dollars) hides `$54,569` of 2027–2032 coupons that sit in cash on 1 Jan 2033.
- Calling the reserve `"$429,197"` (mark-to-market at `5%` yields) fluctuates by `$58,300` across `2%–6%` 2033 yields *even though every future bond coupon and maturity payment is unchanged* — and sits below `$500,000` at every positive interest rate even when 100% funded!

| Beginning-2033 Reserve Lens (`1 Jan 2033, Pre-Bill-1`, Dec 1 Curve) | `T1`: Cash-Only 2028 (`F0`, 10% hc) | `T3`: Recommended Bond+Cash (`F0`, 10% hc) | `T4`: Recommended Bond+Cash (`F2`, 10% hc) | `T5`: Bonds+Cash MILP (0 ETFs) |
|---|---:|---:|---:|---:|
| **A. Committed Original Capital (2027 + 2028)** | `$421,517.85` *(Gift `$28,482`)* | **`$379,466.75`** *(Gift `$70,533`)* | **`$354,804.75`** *(Gift `$95,195`)* | `$368,297.75` *(Gift `$81,702`)* |
| **B1. Cash Already Held on 1 Jan 2033 (Pre-Bill-1)** | **`$245,945.15`** (`$207,095` earmark + `$38,850` coupons) | **`$150,969.75`** (`$96,401` earmark + `$54,569` coupons) | **`$145,281.89`** (`$71,739` earmark + `$54,569` cpn + `$18,974` ETF dist) | **`$216,745.50`** (`$159,033` earmark + `$57,713` coupons) |
| **B2. Securities Held on 1 Jan 2033** | `3,062` ETF sh + `$155,000` face bonds | `3,062` ETF sh + `$229,000` face bonds | `3,062` ETF sh + `$229,000` face bonds | `0` ETF sh + `$229,000` face bonds |
| **C. MTM Value @ `2%` 2033 Yield (Pre / Post Bill #1)** | `$484,908` / `$434,908` | `$474,346` / `$424,346` | `$474,167` / `$424,167` | `$477,209` / `$427,209` |
| **C. MTM Value @ `4%` 2033 Yield (Pre / Post Bill #1)** | `$462,970` / `$412,970` | `$443,249` / `$393,249` | `$442,898` / `$392,898` | `$448,808` / `$398,808` |
| **C. MTM Value @ `5%` 2033 Yield (Pre / Post Bill #1)** | `$453,037` / `$403,037` (`54.3%` Cash / `13.0%` ETF / `32.7%` Bond) | **`$429,197` / `$379,197`** (`35.2%` Cash / `13.7%` ETF / `51.1%` Bond) | `$428,764` / `$378,764` (`33.9%` Cash / `15.0%` ETF / `51.1%` Bond) | `$436,046` / `$386,046` (`49.7%` Cash / `0%` ETF / `50.3%` Bond) |
| **C. MTM Value @ `6%` 2033 Yield (Pre / Post Bill #1)** | `$443,727` / `$393,727` | `$416,045` / `$366,045` | `$415,531` / `$365,531` | `$424,145` / `$374,145` |
| **D. Scheduled Undiscounted Cash Inflows (2033–2042)** | `$510,000.00` *(+`$10,000` post-2042)* | **`$510,003.35`** *(+`$10,003` post-2042)* | **`$510,004.67`** *(+`$10,005` post-2042)* | `$510,003.00` *(+`$10,003` post-2042)* |

### 6.2 Complete 10-Year Cash-Flow Run-Down & Reserve Composition Evolution (`T3` vs. `T1`)

| Payment Date (`1 Jan`) | `T3` Prior-Yr Inflow (On-Time) | `T3` After-Bill Cash (On-Time) | `T3` After-Bill Cash (**ALL 3 Slip Jan 1**) | `T1` Prior-Yr Inflow (On-Time) | `T1` After-Bill Cash (On-Time) | `T1` After-Bill Cash (**ALL 3 Slip Jan 1**) | Reserve Composition After Bill |
|---|---:|---:|---:|---:|---:|---:|---|
| **2033** | `$150,969.75` | `$100,969.75` | `$100,969.75` | `$245,945.15` | `$195,945.15` | `$195,945.15` | Cash + 3 ETFs (`IBTO/P/Q`) + 5 Treasury maturities |
| **2034** | `$25,148.04` | `$76,117.79` | `$60,588.50` | `$22,004.29` | `$167,949.44` | `$152,420.15` | `IBTO` closed; 2 ETFs + 5 Treasury maturities |
| **2035** | `$25,723.03` | `$51,840.82` | `$35,736.54` | `$22,579.28` | `$140,528.72` | `$124,424.44` | `IBTP` closed; 1 ETF (`IBTQ`) + 5 Treasury maturities |
| **2036** | `$43,761.28` | `$45,602.10` | **`$11,459.57`** | `$40,617.53` | `$131,146.25` | **`$97,003.72`** | **100% Direct US Treasuries + Cash** *(zero ETFs left!)* |
| **2037** | `$9,618.75` | **`$5,220.85`** | **`$5,220.85`** | `$6,475.00` | `$87,621.25` | `$87,621.25` | *2036-gap trough passed*; Feb-2037 bond pays Feb 17 |
| **2038** | `$51,597.50` | `$6,818.35` | `$6,818.35` | `$34,786.25` | `$72,407.50` | `$72,407.50` | Cash + 2038–41 Treasury bonds (4 issues) |
| **2039** | `$50,586.25` | `$7,404.60` | `$7,404.60` | `$34,422.50` | `$56,830.00` | `$56,830.00` | Cash + 2039–41 Treasury bonds (3 issues) |
| **2040** | `$50,596.25` | `$8,000.85` | `$8,000.85` | `$34,747.50` | `$41,577.50` | `$41,577.50` | Cash + 2040–41 Treasury bonds (2 issues) |
| **2041** | `$56,627.50` | `$14,628.35` | `$14,628.35` | `$34,391.25` | `$25,968.75` | `$25,968.75` | Cash + Nov-2041 Treasury bond (1 issue) |
| **2042** | `$45,375.00` | `$10,003.35` | `$10,003.35` | `$34,031.25` | `$10,000.00` | `$10,000.00` | Final `$50k` paid; `$10,000+` residual cash left |

**Operating-Repair Hierarchy (`POLICY CHOICE`, Frozen 4 Nov IPS):**  
If an adverse shock prior to Gift disbursement weakens operating coverage beyond the base buffer (for example, `>10%` ETF shortfall or higher 2028 bond costs): (1) the 2028 contribution repairs the reserve before releasing Gift capital; (2) 2029–2030 annual checks repair shortfalls from the Gift Portfolio before rebalancing; (3) the 2031 pre-announcement check deducts needed repairs *before* allocating `75%` to cash for the sponsor lower bound; and (4) 2031–2033 shortfalls consume the `25%` unpromised Gift slice first, then reduce the building budget with updated sponsor disclosure before the gift is paid. Once the 2033 facility gift is paid, it cannot be clawed back; the `$10,000` terminal cushion (`2%` of `$500,000`) plus annual post-2033 reviews remain the reserve's defense, without replenishing risky equity exposure inside the reserve.

---

## 7. Ready-to-Use Parameter & Stress Bounds Pack for the Model Owner (`quant-modeler`)

| Parameter / Rule | Verified Value / Formula | Stress Bounds for Unified Model | Classification |
|---|---|---|---|
| **Contribution Budgets & Dates** | `$300,000` on `2027-01-01`; `$150,000` on `2028-01-01`; no WInS gains/losses | Fixed in main case | **CASE FACT** |
| **Operating Payments & Target** | `$50,000` on `1 Jan 2033–2042` (`10` bills = `$500,000`); model target `$51,000/yr` cumulative (`2%` cushion) | Test `0%` cushion (`$50k`) vs `2%` (`$51k`) | **CASE FACT / POLICY** |
| **Base Yield Curve Anchor** | US Treasury CMT Dec 1, 2026 (`1m 4.30%` .. `2y 4.84%` .. `10y 5.06%` .. `20y 5.46%`) | Parallel rate shocks: **`-200`, `-150`, `-100`, `-50`, `0`, `+50`, `+100`, `+200 bps`** | **MARKET DATA / ASSUMP.** |
| **5 Held Bonds (CUSIPs & Costs)** | `PT9` (29u), `PX0` (30u), `QD3` (31u), `QL5` (32u), `QT8` (33u); Actual/Actual AI (`31 CFR Pt 356 App B`); `$10`/bond trade | 2028 top-up `[14, 14, 14, 21, 11]` (`$68,643.05` on Dec 1 curve); test `-150 bps` 2028 shock | **ISSUER FACT / RESULT** |
| **Holiday Payment Shifts** | `31 CFR §356.30(a)` next Fed biz day, `$0` extra interest; `15-Feb-2037 → 17-Feb-2037`; `15-May-2038 → 17-May-2038` | Exact shifted dates implemented (`0` cross Jan 1) | **ISSUER FACT** |
| **3 Held ETFs (`IBTO/P/Q`)** | `744`, `735`, `1,583` sh; Dec 1 NAVs `$23.1919`, `$24.3451`, `$23.9647`; Dur `5.63/6.35/6.99`; Conv `0.38/0.49/0.60`; Fee `0.07%`; `$25`/trade | Net annual cash dists: `$0.9773`, `$1.0374`, `$1.0567`/sh (`0.5×` in term yr). Tiers: **`F0` (`0%`), `F1` (`50%`), `F2` (`100%`)**, `0%` reinv. | **MARKET DATA / ASSUMP.** |
| **ETF Terminal NAV Haircut** | `10%` baseline stress on Dec 1 NAV (no predetermined maturity payout; liquidation costs borne by fund) | Sweep **`0%, 5%, 10%, 15%, 20%, 30%`** (`$3,654.23` per `+5%` on 3,062 sh) | **MODEL ASSUMPTION** |
| **Jan-1 Crossing Timing Stress** | `IBTQ` nominal `Sat 15 Dec 2035` + broker/Board extension risk (`IBTG` precedent: +3d Dec 18) | Switch `pay_date` from `Dec 18` to **`Jan 5 (next yr)`**; early-Dec sale friction `5–25 bps + $25` | **MODEL ASSUMPTION** |
| **Cash & Reinvestment Rate** | `0%` interest on held cash, coupons, and fund distributions inside operating reserve | Fixed conservative baseline | **POLICY CHOICE** |

**Explicit Scope Limits:** Per competition case instructions, personal income/capital gains taxes and Taiwanese legal establishment costs are excluded. Fixed-dollar matching secures **nominal USD bills** (`$50,000`); inflation/purchasing-power risk in TWD/USD affects real residency capacity and the building gift separately (tracked by the client/returns track). Technical sovereign default or US debt-ceiling payment delays are acknowledged per iShares prospectus disclosures (`U.S. Treasury Obligations Risk`).

---

## 8. Primary Sources & Citations (APA Format — Verified 2 December 2026)

1. BlackRock / iShares Trust. (2026, February 27). *Summary Prospectus: iShares iBonds Dec 2033 Term Treasury ETF (IBTO)*; *iShares iBonds Dec 2034 Term Treasury ETF (IBTP)*; *iShares iBonds Dec 2035 Term Treasury ETF (IBTQ)*. Retrieved December 2, 2026, from https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2033-term-treasury-etf-10-31.pdf, https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2034-term-treasury-etf-10-31.pdf, and https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2035-term-treasury-etf-10-31.pdf
2. BlackRock / iShares Trust. (2026, February 27; Supplement dated October 15, 2026). *Prospectus for iShares U.S. Treasury and iBonds ETFs, with Supplement IS-A-IBDR-IBTG-IBHF-1026 (IBTG planned liquidation, pp. 1–2; Dividend Reinvestment Service, p. 116)*. Retrieved December 2, 2026, from https://www.ishares.com/us/literature/prospectus/p-ishares-trust-us-treasury-ibonds-non-ibonds-10-31.pdf
3. BlackRock / iShares. (2026, December 2). *2026–2028 Fund Distributions Schedule: iShares and BlackRock Exchange Traded Funds* (p. 2). Retrieved December 2, 2026, from https://www.ishares.com/us/literature/shareholder-letters/isharesandblackrocketfsdistributionschedule.pdf
4. BlackRock / iShares. (2026, December 1). *Product Pages, Sep 30, 2026 Fact Sheets, and Dec 1, 2026 Daily Holdings CSVs for IBTO, IBTP, IBTQ, and IBTG*. Retrieved December 2, 2026, from:
   - IBTO: https://www.ishares.com/us/products/332291/ishares-ibonds-dec-2033-term-treasury-etf, https://www.ishares.com/us/products/332291/ishares-ibonds-dec-2033-term-treasury-etf/latest-holdings.csv, https://www.ishares.com/us/literature/fact-sheet/ibto-ishares-ibonds-dec-2033-term-treasury-etf-fund-fact-sheet-en-us.pdf
   - IBTP: https://www.ishares.com/us/products/337745/ishares-ibonds-dec-2034-term-treasury-etf, https://www.ishares.com/us/products/337745/ishares-ibonds-dec-2034-term-treasury-etf/latest-holdings.csv, https://www.ishares.com/us/literature/fact-sheet/ibtp-ishares-ibonds-dec-2034-term-treasury-etf-fund-fact-sheet-en-us.pdf
   - IBTQ: https://www.ishares.com/us/products/342105/ishares-ibonds-dec-2035-term-treasury-etf, https://www.ishares.com/us/products/342105/ishares-ibonds-dec-2035-term-treasury-etf/latest-holdings.csv, https://www.ishares.com/us/literature/fact-sheet/ibtq-ishares-ibonds-dec-2035-term-treasury-etf-fund-fact-sheet-en-us.pdf
   - IBTG: https://www.ishares.com/us/products/312457/ishares-ibonds-dec-2026-term-treasury-etf, https://www.ishares.com/us/products/312457/ishares-ibonds-dec-2026-term-treasury-etf/latest-holdings.csv
5. Board of Governors of the Federal Reserve System / Federal Reserve Bank of St. Louis (FRED). (2026, December 1). *H.15 Selected Interest Rates (Daily) & Constant Maturity Treasury Series (`DGS1MO`–`DGS30`)*. Retrieved December 2, 2026, from https://www.federalreserve.gov/releases/h15/ and https://fred.stlouisfed.org/series/DGS10
6. U.S. Department of the Treasury. (2026, December 1). *Daily Treasury Par Yield Curve CMT Rates* (effective `2026-12-01`, published `2026-12-01T20:46:43.083Z`). Retrieved December 2, 2026, from https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve and https://home.treasury.gov/api/rates/daily_treasury_yield_curve/current.json
7. U.S. Department of the Treasury. (2025, February 18). *Treasury Yield Curve Methodology*. Retrieved December 2, 2026, from https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology
8. U.S. Department of the Treasury, Bureau of the Fiscal Service. (2026). *Treasury Bonds — Marketable Securities* & *TreasuryDirect Securities Search API (`TA_WS`)*. Retrieved December 2, 2026, from https://www.treasurydirect.gov/marketable-securities/treasury-bonds/ and https://www.treasurydirect.gov/TA_WS/securities/search?type=Bond&format=json
9. U.S. Department of the Treasury. *Sale and Issue of Marketable Book-Entry Treasury Bills, Notes, and Bonds*, **31 CFR §356.30** & **31 CFR Part 356, Appendix B** (Formulas and Tables). Retrieved December 2, 2026, via Legal Information Institute from https://www.law.cornell.edu/cfr/text/31/356.30 and https://www.law.cornell.edu/cfr/text/31/appendix-B_to_part_356
10. Repository internal competition & portfolio authorities: `00-competition/RULE-AUTHORITY.md`, `00-competition/source-documents/2026_WGY_Gao Case Study-FINAL.pdf`, `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`, `05-deliverables/02-investment-policy-statement/submitted.md`, `04-portfolio/trade-log.md`, `04-portfolio/wins-verification-2026-11-18.md`, and `03-modeling/src/operating_audit_2026_11_04.py`.
