# Independent Red-Team Review — Proposed Final Report Quantitative Recommendation

**Review Date:** 2 December 2026  
**Target Audited:** `03-modeling/src/final_report_model_2026_12_02.py` (473 lines, snapshot timestamp `2026-12-02 21:47 CET`) and `03-modeling/output/final_report_model_2026_12_02.json` (1,027 lines)  
**Governing Authorities Checked:**  
- Competition rules (repo-only under `00-competition/RULE-AUTHORITY.md`): `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`, `00-competition/deliverable-specs.md`, `00-competition/client-brief-laura-gao.md`, `00-competition/evaluation-criteria.md`, `00-competition/week-4-email-2026-10.md`, `00-competition/week-5-email-2026-10.md`  
- Frozen client policy & actual WInS records: `05-deliverables/02-investment-policy-statement/submitted.md`, `04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`, `04-portfolio/evidence/wins-holdings-observed-2026-11-18.csv`, `04-portfolio/wins-verification-2026-11-18.md`, `04-portfolio/wins-instruments.md`, `05-deliverables/01-trading-notes-analysis/draft.md`, `02-strategy/strategy-2026-11-04.md`  

**Independence Statement:** This review was conducted strictly from the archived handout, the submitted IPS, observed WInS records, the model code/JSON, independent Python counterfactual recalculations, and primary external market/issuer records (without adopting the lead strategist's framing). This document contains adversarial findings and required fixes only — **not** Final Report prose.

---

## 1. Verdict & Executive Summary

### **Verdict: `SURVIVES WITH MAJOR CHANGES`**

- **What survives (and cannot be changed):** The **frozen 4 November 2026 IPS framework** (`05-deliverables/02-investment-policy-statement/submitted.md`) survives as a client-tailored strategic architecture: prioritize the ten fixed nominal `$50,000` payments (`2033–2042`) across the actual `$300,000` (`2027`) and `$150,000` (`2028`) contributions (`Case facts`), grow genuinely surplus capital in a `40%` global-stock / `60%` short-Treasury-or-cash mix through `2030`, back `75%` of remaining `2031` Gift capital in cash after costs before Laura quotes co-sponsors, leave `25%` unpromised, enforce operating priority over building commitments, and cap extra giving at gains above the initial unpromised `2031` balance. Under the archived Final Report handout (p. 1), the Final Report may not revise the IPS.
- **What fails red-team scrutiny as currently modeled:** The **proposed numerical recommendation** (`$80,141` `2028` Gift start, `$91,199` modeled `2031` wealth, `$68,331–$75,000` illustrative quote with `97.0%` conditional coverage, locking the eight 2/3-scale `21 Oct` WInS quantities as the full-scale `2027` operating template while leaving `$86,782` in `0%` cash, buying `11` units of the rejected `4.09%`-yield Feb-2036 bond in `2028`, deleting `100%` of `IBTO/IBTP/IBTQ` distributions, and cutting terminal ETF NAV by `20%` plus `60 days` of delay with `2%` cumulative slack through `2042`). If presented to finance-professional Wharton judges in its current form, the numerical package exposes multiple self-contradictions, causal/timing bugs, misleading confidence metrics, and a **`$33,601` (`+41.9%`) efficiency loss** relative to a cleaner WInS-permitted direct-Treasury operating schedule.

### Plain-English Terms & Number-Provenance Key

| Term | Plain-English Definition |
|---|---|
| **Face value (par value)** | The fixed principal amount a bond promises to repay when it matures (`$1,000` per U.S. Treasury bond unit in WInS; underlying bond par inside an iBonds ETF). |
| **Weighted-average coupon (WAC)** | The average yearly interest rate paid by the bonds inside a fund, measured as a percentage of their face value. |
| **Yield to maturity (YTM)** | The annualized return an investor earns if a bond (or fund basket) is held until maturity and all payments arrive on time, incorporating both coupons and any gap between market price and face value. |
| **Pull-to-par** | When a bond trades below face value because its coupon is lower than current market yields, its price naturally rises toward `100%` of face value as maturity approaches. |
| **Annuity-due present value** | Today's lump-sum value of a stream of fixed payments where the first payment occurs immediately at the start of Year 1 (`1 Jan 2033`), discounted at a stated interest rate. |
| **Conditional vs. unconditional coverage** | *Conditional coverage* measures how often the `2033` gift lands inside the range **assuming** Laura reaches `2031` with a specific wealth number (`$91,199`). *Unconditional coverage* measures how often the `2033` gift lands inside that range starting from `2028` before `2028–2030` returns are known. |
| **Duration** | Approximate percentage price drop (or rise) of a bond or fund if interest rates rise (or fall) by `1` percentage point (`100 bps`). |
| **Clawback** | Taking back money after it has already been paid out — explicitly impossible once the `1 Jan 2033` building gift is disbursed (`02-strategy/strategy-2026-11-04.md`). |

**Number Provenance Labels Used Below:** **Case fact** (from `2026 WGY Gao Case Study` / archived handouts); **Observed WInS data** (from StockTrak CSVs/logs); **Model output** (directly from `final_report_model_2026_12_02.py` / `.json`); **Independent counterfactual** (recomputed in Python from model/primary inputs); **Primary external source** (BlackRock/iShares, FRED, TreasuryDirect, MSCI, IRS, verified 2 Dec 2026); **Assumption / Model choice**.

### Summary Ranking of Objections (By Consequence)

| Rank | Objection | Dollar / Probability Consequence | IPS-Bound vs. Model-Fixable | Required Fix |
|---:|---|---|---|---|
| **1** | **Fund proxy & 2027 template self-contradiction** (`0%` ETF distributions + `20%` NAV haircut + `$86,782` idle `2027` cash vs. direct Treasuries) | Suppresses `2028` Gift capital by **`$17,334–$33,601`** and lowers the `2031` floor by **`$14,779–$28,649`**; pure direct Treasuries yield **`$113,742`** Gift start (`$96,980–$106,000` quote) with **zero ETF risk**. | **Model-fixable** (IPS does not mandate holding ETFs or leaving `$86.8k` idle in `2027`) | Either bridge Section 2's 2/3-scale WInS demo to a clean direct-Treasury `2027–2028` client schedule, or deploy `$86,782` `2027` carry immediately and replace the `0%`-dist/`20%`-haircut plug with primary iShares cash-flow/NAV mechanics. |
| **2** | **Clairvoyance clawback bug, degenerate `365d` delay bucket, & `prefund_before_gift` contradiction** | Falsely reports **`0.0%` operating-gap probability** by pulling post-`2033` ETF shortfalls out of an already-paid `1 Jan 2033` gift (true no-clawback default = **`50.9%–100%`**, up to **`$30,197` median unfunded gap**); `365d` delay adds **`$0`** stress beyond `14d`; `380d` Board extension triples shortfall to **`$31,946`**. | **Model-fixable** (causal timeline error in script) | Strictly separate pre-`2033` repairs from post-`2033` non-clawback operating defaults; replace degenerate `365d` with explicit bill-slip thresholds (`>13d`, `>378d`); resolve hold-to-closing vs. `1 Jan 2033` ETF sale contradiction. |
| **3** | **Misleading `97%` / `100%` confidence, skipped `$18k–$30k` top-up cliff, `20.3%` unconditional coverage, & unpropagated yield risk** | Coverage **jumps from `97.0%` to `100.0%`** under `$9,255` distress; floor breaks steeply across `$18k–$30k` (`0.1% → 98.1%`); `$68.3k–$75k` has **`20.3%` unconditional coverage** from `2028`, **`3.0%`** chance of `≥$75k`, and drops to **`$29,287–$42,000`** under `-150 bps` yield shifts. | **Model & communication-fixable** | Ban single `whole_interval_coverage` under distress; publish separate floor-preservation, upper-end attainability (`$70.4k` median vs. `$75k` 97th pct), and unconditional yield+market ranges. |
| **4** | **Original-capital accounting mismatch (`-$999.74`), Oct/Dec rate stitching (`-$4,030`), & re-buying rejected `4.09%` Feb-2036 bond** | `2027` spend (`$213,218`) differs by **`-$999.74`** from observed WInS (`$214,218`); mixed Oct/Dec anchors re-buy `11` units of Feb-2036 at `4.087%` (contradicting Trading Note #2); consistent `30 Nov` FRED curve cuts `gift_start` by **`-$4,030`** (`$76,111`, quote `$64,895–$71,000`). | **Model-fixable** | Write explicit Section 2→3 reconciliation bridge; price all bonds on one dated primary Treasury curve; stop re-buying Feb-2036 at `4.087%`. |
| **5** | **Reserve ambiguity, dead `2042` slack (`$10,000`), valuation distortion, & `$12.3k` compounded `0%`-cash drag** | Post-`2037` `2%` slack locks **`$5,634`** for zero `2038–2042` ETF risk; `2033` reserve exceeds clean `4%` annuity-due PV by **`+$20,974–+$34,669`** while understating ETF market value by **`-$10,938` to `-$24,633`**; `0%` cash rules cost **`$12,322`** (`$4,647` on `2031–2033` lock > `+$2,129` `40/60` floor gain). | **Partially IPS-bound** (2031–33 `0%` cash is IPS-mandated; `2027` carry, post-`2037` slack & valuation are model-fixable) | Drop post-`2037` cumulative slack; value ETFs on coupon-bearing terms; state one unambiguous reserve schedule + `2027–2032` ETF distributions; disclose IPS `0%`-cash drag candidly. |
| **6** | **Short-Treasury `-1%` floor, bull-market `2012–2025` replays, unverified WInS Gift tickers, & truncated 2-yr FX/CPI window** | `GS3M` (`+2.10%` in `2022`) misses `SHY`'s actual **`-3.90%`** by `6.00 pp` (`-$3,291` in `2020–24`); `2012–25` omits `2001–02`/`2008` bears (where `gift_2031` falls to `$73.4k–$80.0k`); `6-yr` purchasing power falls **`-21.6%` (`$55.6k–$58.9k` USD real)** vs. `2-yr` `-14.1%`; Gift ETFs lack WInS verification. | **Model & Team-Leader gate** | Allow realistic `-4%` short-Treasury duration risk or verify/name a `0–3 mo` T-bill ETF; add `2001–2011` MSCI ACWI + `SHY` replays; show `6-yr` purchasing power; flag WInS ticker verification gap to Team Leader. |
| **7** | **Frozen-IPS tradeoffs: asymmetric retained cap (`$22,800`), thin `40/60` 3-yr payoff, & `0%` WInS equity gap** | `40/60` gains **`+$2,129`** median `2031` floor vs. all-short-Treasuries at a **`-$7,543`** p5 cost (`13.8%` nominal loss chance); `$22,800` cap fixes upside retention while Laura absorbs `100%` of downside/repairs; WInS actually holds `$0` equities (`-$19.5k` to `-$34.3k` gap). | **IPS / WInS frozen** (cannot change; must be owned openly) | Own the `0%` WInS equity gap honestly in Section 2; explain `40/60` as deliberate restrained growth; frame `$68.3k` as backed base and `$75k` as strong-market upside, not equal midpoint. |

---

## 2. Detailed Ranked Objections & Independent Arithmetic

### Rank 1 (Critical) — Fund Proxy & 2027 Template Contradiction: Crippling `$73k` of iBonds ETFs Instead of Direct Treasuries (`$17k–$34k` Impact)

**What the proposal does (`final_report_model_2026_12_02.py` lines 25–28, 68–73, 107–144):**  
1. It takes the exact **2/3-scale** quantities executed on `21 October 2026` in WInS (`744` `IBTO`, `735` `IBTP`, `1,583` `IBTQ`, and `29–33` units of five `2037–2041` Treasuries) and freezes them as the **full-scale (`$300,000`) 2027 Stage-1 purchase**, leaving **`$86,781.53`** (`carry`) sitting idle in **`0%` cash** for all of `2027`.
2. In `receipts()` (lines 68–73), it explicitly deletes **all** monthly distributions from `IBTO`, `IBTP`, and `IBTQ` (`"Fund distributions are excluded throughout"`), slashes their terminal NAV by **20%** (`quantity * asset.ref * 0.80`), and pushes the payout back **60 days** (`mat + 3 + 60` days), converting a `$72,902.15` pre-trade (`$73,063.64` actual ex-commission) ETF outlay into **`$58,321.72`** of single lump-sum `2034/2035/2036` cash (`-$14,580` to `-$14,613` loss).
3. Then, in `2028`, it uses the second `$150,000` contribution + `$86,782` carry (`$236,782`) to buy `75` units of `Treasury 5.375% Feb2031` (`BRIDGE`), `11` units of `Treasury 4.500% Feb2036`, and `14–16` more units each of the `2037–2041` Treasuries, releasing only **`$80,141.15`** (`Model output`) to the Gift Portfolio.

**Why primary issuer data refutes this proxy:**  
Official BlackRock/iShares Fact Sheets (as of 30 Sep 2026) and late-November 2026 product pages, cross-checked against observed `2 November 2026` WInS dividends (`04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`), establish the true economics of these three funds (`Primary external source` / `Observed WInS data`):

| Fund | Net Assets (30 Sep 2026) | Holdings | Expense Ratio | 30-Day SEC Yield (30 Sep 2026) | Effective Duration | Weighted Avg Coupon (late Nov 2026) | Observed 2 Nov WInS Div (Annualized / Paid Px) | Implied Par/Share & Pull-to-Par (21 Oct) |
|---|---|---|---|---|---|---|---|---|
| **IBTO** (Dec 2033) | `$473.31M` | 13 Treasuries | `0.07%` | `4.93%` | `5.69 yrs` | `4.04%` | `$0.08528` (`$1.023/yr` = `4.41%`) | `$24.55` (`+6.0%`), **`$18,266`** total par |
| **IBTP** (Dec 2034) | `$314.94M` | 4 Treasuries | `0.07%` | `5.00%` | `6.40 yrs` | `4.13%` | `$0.08160` (`$0.979/yr` = `4.02%`) | `$25.87` (`+6.5%`), **`$19,012`** total par |
| **IBTQ** (Dec 2035) | `$258.80M` | 4 Treasuries | `0.07%` | `5.02%` | `7.03 yrs` | `4.28%` | `$0.08465` (`$1.016/yr` = `4.24%`) | `$25.36` (`+6.2%`), **`$40,150`** total par |

Two structural facts follow immediately:
1. Because each fund's **weighted-average coupon (`4.04%–4.28%`) is ~75–90 bps below its yield to maturity (`4.93%–5.02%`)**, the underlying U.S. Treasuries trade at **discount prices (`~93.9%–94.4%` of par)**. Held to closing, NAV does **not** fall by `20%` — it pulls **up** by `+6.0%` to `+6.5%` toward an implied terminal par of **`$77,428`**, which is **`+$19,106` above** the model's `$58,322` `20%`-haircut figure!
2. Simultaneously, `IBTO/IBTP/IBTQ` distribute monthly U.S. Treasury interest (`0.07%` fee deducted). Even conservatively valuing annual net distributions at `(WAC − 0.07%) × Oct 21 reference price` (`~$2.96k/yr` before `IBTO` closes in 2033 — conservative because observed 2 Nov dividends already annualize higher at `~$3.02k/yr`), total `2027–2035` net distributions equal **`$24,916`** (**`$18,006`** before `1 Jan 2033`). Deleting `$24,916` of coupons **and** taking a `-$14,580` price haircut implicitly assumes a `~41%` combined cash-flow impairment (`-$39,496` vs. `$97,818` gross economic cash flows = `$72,902 + $24,916`) on a basket of full-faith-and-credit U.S. Treasuries. No primary source supports anything close to a `41%` haircut.

**Independent Counterfactual Proofs (Exact Same `$300k`/`$150k` Budgets, Bond Yields, & `2%` Slack):**  
Running the exact same MILP optimizer under identical `20%` haircut, `60-day` delay, and `2%` cumulative slack rules proves how destructive the proposed operating template is (`Independent counterfactual`):

| Alternative Operating Schedule | 2027 Strategy / ETF Treatment | Released `2028` Gift Capital | Gain vs. Proposed (`$80,141.15`) | Modeled `2031` Wealth (Central Med) | Illustrative `2031` Quote (Central / Fav 90% Upper) |
|---|---|---:|---:|---:|---|
| **Proposed Base Plan** | Freeze 8 WInS quantities; `$86,782` idle `0%` cash in 2027; `0%` ETF dists + `20%` NAV hc + `60d` delay | **`$80,141.15`** | — | `$91,199` | **`$68,331–$75,000`** |
| **5A: Keep 8 WInS quantities, deploy `$86,782` carry on `1 Jan 2027`** | Add `14/14/15/15/16` units of `2037–41` bonds + `19` units of `Feb2031` in `2027`; only `52` `Feb2031` + `11` `Feb2036` + `$781` cash in `2028` | **`$83,938.44`** | **`+$3,797.29`** | `$95,520` | **`$71,569–$78,000`** (`+$3,238` floor) |
| **5D-20: Keep 8 WInS quantities, credit 80% of ETF dists (`20%` hc on BOTH dists & NAV, `60d` delay)** | Credits `$19,933` (`$14,405` pre-2033) of ETF distributions at `0%` reinvestment | **`$97,474.81`** | **`+$17,333.66`** | `$110,924` | **`$83,110–$91,000`** (`+$14,779` floor) |
| **5D-10: Credit 90% of ETF dists (`10%` hc on both, `60d` delay)** | Credits `$22,424` (`$16,206` pre-2033) of ETF distributions | **`$105,299.28`** | **`+$25,158.13`** | — | — |
| **5D-0: Credit 100% of ETF dists (`0%` hc, `60d` delay)** | Credits `$24,916` (`$18,006` pre-2033) of ETF distributions | **`$113,337.42`** | **`+$33,196.27`** | — | — |
| **5B: Better Alternative — Pure Direct-Treasury Ladder (`0` ETFs)** | Use only WInS-listed US Treasuries in 2027 (`42/45/45/48/49` of `2037–41` + `21` `Feb2036` + `68` `Feb2031`) and 2028 (`20` `Feb2036` + `15` `Feb2031`, `$0` cash) | **`$113,742.34`** | **`+$33,601.19` (`+41.9%`)** | `$129,437` | **`$96,980–$106,000`** (`+$28,649` floor; **zero ETF risk!**) |

*Note on the model's unintegrated `optional_2027_short_bond` (`lines 88–100, 415`):* Buying `85` units of `Treasury 6.125% Nov2027` yields `+$3,499.28` (`$3,797.29` is still `+$298` higher) **and** leaves the entire `$90,206` proceeds exposed to `2028` interest-rate risk when buying `2031–2041` bonds — whereas **5A** locks in half of `2028` bond duration in `2027` while freeing more capital.

**Required Fix:** End the contradiction between the WInS simulator portfolio and Laura's client plan. Under `2026_WGY_Final Report-FINAL.pdf` (p. 3–4), Section 2 reports the actual `$300,000` WInS holdings (`IBTO/IBTP/IBTQ` + 5 bonds + `$85,781.79` cash), while Section 3 projects Laura's real `$300k + $150k` plan under the IPS (`submitted.md` prefers *"Treasury repayments and interest"* and explicitly calls fund payouts *"estimates, not fixed promises"*). Either (a) adopt **5B** (a pure WInS-listed direct-Treasury `2027–2028` schedule for Laura's real plan — gaining `+$33,601` Gift capital and eliminating post-`2033` ETF termination/extension risk entirely while explaining honestly why WInS used `IBTO/IBTP/IBTQ` at `2/3` scale on 21 Oct), **or** (b) if keeping the 8 WInS quantities as Stage 1, deploy `$86,782` of `2027` cash immediately into `2027` operating bonds (**5A**) and replace the incoherent "`0%` distributions + `20%` NAV haircut" plug with a primary-source iShares distribution + pull-to-par model.

---

### Rank 2 (Critical) — Causal Impossibility (Clairvoyance Clawback), Degenerate `365d` Delay Bucket, & `prefund_before_gift` Contradiction

#### A. The Clairvoyance / Hindsight Clawback Bug (`lines 210–220, 366–376, 381–395`)
In the real timeline, Laura pays the `1 Jan 2033` building gift **before** `IBTO` closes (`Dec 2033`, 11.5 months later), **2 years before** `IBTP` closes (`Dec 2034`), and **3 years before** `IBTQ` closes (`Dec 2035`). The team's own strategy (`02-strategy/strategy-2026-11-04.md` lines 140–143) states unequivocally: *"After the gift is paid, it cannot be reclaimed... Show any unresolved shortfall honestly rather than assuming a gift clawback or outside rescue."*

Yet `conditional_2031_quote_tests` (`40pct_haircut_and_365d_delay`, `fund_cash_absent`) and `stresses` (`2032_drawdown_and_fund_cash_absent`, `2032_drawdown_and_40pct_haircut_365d_delay`) feed **post-2033** fund shortfalls (`$9,255` and `$52,996`) into `repair_and_give(backed_cash, end, reference, topup)`. When `topup = $52,996` exceeds `unpromised` (`~$22,800`), lines 214–215 subtract **`~$30,197` directly from `backed_cash`** (`base` drops from `$68,538` to **`$35,594`** in `stresses["2032_drawdown_and_fund_cash_absent"]`) and report **`operating_gap_probability = 0.0%`** (`Model output`)!

**Independent No-Clawback Recalculation (`Independent counterfactual`):**  
If the `1 Jan 2033` building gift is already paid and Laura holds `IBTO/IBTP/IBTQ` to termination (so only `retained` capital survives to rescue post-`2033` operating shortfalls):

| Post-2033 Operating Shock | Required Top-Up | Model's Reported `operating_gap_probability` (With Illegal Clawback) | True Post-2033 Default Prob if **Max Gift Paid** (`retained ≤ $22,800`) | Median Unfunded Operating Gap (Max Gift Paid) | True Post-2033 Default Prob if **Base Gift Only** (`retained` grows in 40/60) | Median Unfunded Gap (Base Gift Only) |
|---|---:|---:|---:|---:|---:|---:|
| `40%` haircut (`delay ≤ 365d`) | `$9,255` | `0.0%` | `0.0%` | `$0` | `0.0%` | `$0` |
| `20%` haircut + `380d` extension | `$24,929` | *(untested)* | **`100.0%`** | **`$2,129`** | **`50.9%` (Cent) / `71.0%` (Adv)** | `$49` (Cent) / `$1,234` (Adv) |
| `40%` haircut + `380d` extension | `$31,946` | *(untested)* | **`100.0%`** | **`$9,146`** | **`99.7%` (Cent) / `99.9%` (Adv)** | `$7,066` (Cent) / `$8,251` (Adv) |
| `all_fund_receipts_unavailable` | `$52,996` | **`0.0%`** *(false)* | **`100.0%`** | **`$30,197`** | **`100.0%` (Cent & Adv)** | `$28,116` (Cent) / `$29,302` (Adv) |

Reporting `0.0%` operating-gap risk when `all_fund_receipts_unavailable` occurs after `1 Jan 2033` is a **bug**: if Laura holds those funds past `1 Jan 2033`, she defaults on `2036–2037` residency bills by `~$28k–$30k` (`100%` of paths).

#### B. The Degenerate `365d` Delay Bucket (`lines 71–72, 331–334`)
Because `IBTQ` terminates on `2035-12-15` and `2035-12-15 + 3 + 365 days = 2036-12-17`, which is **still before `2037-01-01`**, every delay between `14` days and `365` days falls into the **exact same annual bill bucket** (`cumulative_cash()` checks only `day < date(year, 1, 1)`):
- At `20%` haircut (`Independent counterfactual`): `delay = 0d..13d` gives `min_surplus = $5,325.35` (`topup = $0`); **`delay = 14d, 15d, 30d, 60d, 180d, and 365d` all produce the exact same `min_surplus = $4,259.80` (`topup = $0`, weakest year `2036`)!**
- At `40%` haircut: **`delay = 0d, 30d, 60d, and 365d` all produce the exact same `-$9,255.08` deficit to the penny (`topup = $9,255.08`, weakest year `2037`)!**
- **Why this matters:** The JSON label `"40pct_haircut_and_365d_delay"` gives the false impression of surviving a full-year termination delay, when in code `365d` adds **zero** stress beyond `0d`! Yet the primary `IBTO` Summary Prospectus explicitly warns: *"The Board may extend the termination date if a majority of the Board determines the extension to be in the best interest of the Fund"* without shareholder approval (`Primary external source`). Adding just **15 more days** (`delay = 380d`, pushing `2033/2034/2035` closing receipts past `1 Jan 2035/2036/2037`) causes a discontinuous cliff:
  - At `20%` haircut: `delay = 379d` requires `$10,016.84`; `delay = 380d` requires **`$24,928.95`** (breaching Laura's entire `$22,800` unpromised cushion!).
  - At `40%` haircut: `delay = 380d` triples the shortfall from `$9,255.08` to **`$31,945.81`**.

#### C. The `prefund_before_gift` Escape Hatch Contradicts the Strategy & Still Fails Under Costly Completion (`lines 181–207, 384–412`)
To patch the post-`2033` clawback problem, `prefund_before_gift()` models selling all `IBTO/IBTP/IBTQ` shares on `1 Jan 2033` before paying the gift. That patch introduces three new contradictions:
1. **Strategy contradiction:** Executed Trading Notes #1–#3 explicitly tell Wharton *"we hold to the end, so only the final payout matters"* (`05-deliverables/01-trading-notes-analysis/draft.md`), and the submitted IPS (`05-deliverables/02-investment-policy-statement/submitted.md`) states *"Thereafter, upcoming payments remain in cash, later matched holdings supply later bills."* Liquidating `2033–2035` holdings on `1 Jan 2033` abandons maturity matching for **4+ years** of bills, ballooning idle `0%` cash on `1 Jan 2033` to **`$204,338–$212,617`** (`41%–43%` of the entire `$500k` liability).
2. **Valuation bug inside `prefund_before_gift`:** `estimated_fund_value` uses `operating_path(plan, 0, 0)["reserve_before_first_bill"]["4%"]["treasury_funds"] = $66,742.35`, which prices `IBTO/IBTP/IBTQ` as **zero-coupon bonds maturing at `$23.17/$24.28/$23.89`**. Recomputing their actual coupon-bearing (`4.04%–4.28%` WAC less `0.07%` fee) value on `1 Jan 2033` at `4%` yields **`$77,681`** — a **`-$10,938` (`-14.1%`) understatement** of sale value!
3. **Failure under joint stress:** Even with `prefund_before_gift`, `stresses["costly_completion_and_2032_drawdown_and_fund_sale_unavailable"]` (`2027/28` rates `-150 bps`, `2027` ETFs `+10%`, `2032` `-40%` equity crash, ETF sale unavailable) leaves `gift_2031 = $42,180`, wipes out `base = $0` and `retained = $0`, and still hits an **`$17,472` operating gap** (`$12,147` excluding the `2%` cushion).

**Required Fix:** Remove post-`2033` clawbacks from `repair_and_give`; report pre-`2033` observable repairs separately from post-`2033` non-clawback operating defaults; replace `"365d"` (and stale key `"design_10pct_haircut_and_30d_delay"`) with explicit bill-boundary slip tests (`>13d`, `>378d`); and either drop ETFs from Laura's `2027–2028` operating plan (Rank 1, **5B**) or resolve unambiguously whether `IBTO/IBTP/IBTQ` are held to termination vs. sold in `2033`.

---

### Rank 3 (Critical) — Conditional Confidence Illusion (`97.0%` / `100.0%`), Skipped `$18k–$30k` Top-Up Cliff, `20.3%` Unconditional Coverage, & Unpropagated Yield Risk

#### A. The `100.0%` Distress Coverage Paradox (`lines 268–287, 366–371`)
Under `conditional_2031_quote_tests` (`wealth = $91,199.08`, quote = `$68,330.91–$75,000.00`):
- At `late_topup = $0` (base): `whole_interval_coverage = 97.00%`, `might_undershoot = 0.00%`, `might_exceed = 3.00%`.
- At `late_topup = $5,056` (`funds_sold_at_20pct_below_valuation_proxy`, adverse returns): `whole_interval_coverage` **RISES to `99.999%`**!
- At `late_topup = $9,255` (`40pct_haircut_and_365d_delay`, adverse returns): `whole_interval_coverage` **JUMPS TO `100.00%`** (`might_undershoot = 0.0%`, `might_exceed = 0.0%`)!

**Why this happens (`Independent counterfactual`):** Late operating top-ups drain `unpromised` first (`repair_and_give` lines 212–214). As `topup` rises from `$0` to `$9,255`, the probability of Laura earning **zero extra gift above `$68,331`** (`P(extra = 0)`) explodes from `17.5%` (central) / `34.0%` (adverse) to **`99.7%–99.9%`**, pushing `might_exceed` to `0.00%` while `unpromised` still absorbs the `$9,255` bill so `might_undershoot` stays `0.00%`. Thus `whole_interval_coverage` rewards operating failures that destroy upside and eat half of Laura's retained flexibility (`median retained` drops from `$22,800` to `$15,625` central / `$14,440` adverse)!

#### B. Independent Late Top-Up Sweep — The Hidden `$18,000–$30,000` Cliff (`$91,199` Wealth, `$68,331–$75,000` Quote)
The model jumps from `$9,255` straight to `$50,000`, completely hiding the exact dollar cliff where Laura's `$68,331` sponsor promise breaks (`Independent counterfactual`):

| Late Operating Top-Up (`2031–2033`) | Central Interval Coverage | Central Floor Undershoot | Central `>$75k` | Central `P(extra = 0)` | Central Median Retained | Adverse Interval Coverage | Adverse Floor Undershoot | Adverse `P(extra = 0)` | Adverse `p5` Retained |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`$0`** (Base) | `97.00%` | `0.00%` | `3.00%` | `17.5%` | `$22,800` | `99.00%` | `0.00%` | `34.0%` | `$20,045` |
| **`$2,000`** | `99.52%` | `0.00%` | `0.48%` | `48.6%` | `$22,800` | `99.87%` | `0.00%` | `69.0%` | `$18,045` |
| **`$5,056`** (20% fund sale disc.) | `99.99%` | `0.00%` | `0.01%` | `89.7%` | `$19,824` | `100.00%` | `0.00%` | `95.9%` | `$14,989` |
| **`$9,255`** (40% fund hc) | **`100.00%`** | `0.00%` | `0.00%` | `99.7%` | `$15,625` | **`100.00%`** | `0.00%` | `99.9%` | `$10,790` |
| **`$15,000`** | `100.00%` | `0.00%` | `0.00%` | `100.0%` | `$9,880` | `100.00%` | `0.00%` | `100.0%` | `$5,045` |
| **`$18,000`** *(cliff begins)* | `99.88%` | `0.12%` | `0.00%` | `100.0%` | `$6,880` | `99.53%` | `0.47%` | `100.0%` | `$2,045` |
| **`$20,000`** | `98.33%` | `1.67%` | `0.00%` | `100.0%` | `$4,880` | `95.20%` | `4.80%` | `100.0%` | `$45` |
| **`$22,000`** | `89.86%` | `10.14%` | `0.00%` | `100.0%` | `$2,880` | `78.20%` | `21.80%` | `100.0%` | **`$0`** |
| **`$23,000`** | `80.19%` | `19.81%` | `0.00%` | `100.0%` | `$1,880` | `62.49%` | `37.51%` | `100.0%` | `$0` |
| **`$25,000`** | `47.90%` | **`52.10%`** | `0.00%` | `100.0%` | **`$0`** | `28.01%` | **`71.99%`** | `100.0%` | `$0` |
| **`$28,000`** | `9.30%` | `90.70%` | `0.00%` | `100.0%` | `$0` | `3.66%` | `96.34%` | `100.0%` | `$0` |
| **`$30,000`** | `1.91%` | `98.09%` | `0.00%` | `100.0%` | `$0` | `0.60%` | `99.40%` | `100.0%` | `$0` |
| **`$50,000 / $52,996`** | `0.00%` | `100.00%` | `0.00%` | `100.0%` | `$0` | `0.00%` | `100.00%` | `100.0%` | `$0` |

**Three structural lessons from the sweep:**
1. Above `$18,000`, the lower bound fails rapidly: a `$24,929` `20%-haircut + 380d` extension breaches the `$68,331` promise in **over half of central paths and ~70% of adverse paths** while wiping out median retained capital (`$0`).
2. `might_undershoot = 0.0%` at `late_topup = $0` is **true by construction** (`75%` is cash at `0%` interest), while `might_exceed = 3.00%` is **not a failure risk** — Laura can simply cap giving at `$75,000` (`40%` of the IPS allows keeping gains).
3. `choose_upper_bound()` (`lines 290–293`) sets `$75,000` using the `90th` percentile of the **favorable (`9.5%`)** scenario (`$74,330` rounded up, vs. `$73,427` central `q90` and `$72,216` adverse `q90`). Under central assumptions, the **median max gift is only `$70,411`** (`+$2,080` above floor), and the probability of reaching `$75,000` is just **`3.00%` central / `1.00%` adverse / `6.17%` favorable**.

#### C. Unconditional `20.3%` Reality & Unpropagated 2027–2028 Yield Risk
- **Unconditional `2028→2033` coverage (`final_report_model_2026_12_02.json` lines 802–807; `Independent counterfactual`):** Even holding `$80,141` fixed in `2028`, the `$68,331–$75,000` quote captures only **`20.28%`** (`0.20278`) of paths (`50.00%` have a `2031` floor below `$68,331`; `29.88%` have a `2033` ceiling above `$75,000`). The script's own `92.16%` unconditional `2028` planning range is **`$55,000–$86,000`** — **`4.6×` wider** (`$31,000` vs. `$6,669`).
- **Unpropagated `2027–2028` interest-rate risk (`Independent counterfactual`):** In 2026 alone (`01-research/market-context/us-treasury-par-yield-curve-2026.csv`), the `10-Yr` Treasury par yield moved **`129 bps`** in seven months (`3.97%` on `27 Feb 2026` → `5.26%` on `29 Sep 2026`). Yet the model's `92.16%` unconditional range (`$55k–$86k`) fixes `gift_start = $80,141` at `Oct/Dec 2026` yields! Propagating the model's own rate-drop scenarios through the Gift simulation (`Independent counterfactual`):

| Yield & ETF Price Scenario (`completion_comparisons`) | Released `2028` Gift Start | Central `2031` Wealth (Med) | `p5` `2031` Floor | Illustrative `2031` Quote (Central Returns) | Illustrative `2031` Quote (Adverse Returns) |
|---|---:|---:|---:|---|---|
| **Base (`Oct/Dec 2026` anchors)** | `$80,141` | `$91,199` | `$55,964` | `$68,331–$75,000` | `$68,331–$75,000` |
| **`2028` yields `-150 bps`** | `$65,869` | `$74,958` | `$45,997` | **`$56,162–$62,000`** | — |
| **`2027 & 2028` yields `-150 bps`** | `$44,244` | `$50,349` | `$30,896` | **`$37,724–$42,000`** | **`$35,065–$39,000`** |
| **Both `-150 bps` + `2027` ETFs `+10%`** | `$36,954` | `$42,053` | `$25,805` | **`$31,508–$35,000`** | **`$29,287–$32,000`** |

- Finally, `coverage_lower_bound_if_floor_breaking_event_probability_assumed` (`97% − 1%/5%/10%`) is arbitrary arithmetic subtraction, not a modeled joint failure probability.

**Required Fix:** Never publish `97%` or `100%` `whole_interval_coverage` as a single headline confidence number. Separate: (1) **conditional floor preservation** (explicitly mapping the `$18k–$30k` late-top-up cliff and post-`2033` no-clawback default risk), (2) **upper-end attainability** (showing `$70,411` central median and `~3%` odds of hitting `$75,000`), and (3) **today's unconditional `2028→2033` planning range**, including `2027–2028` Treasury yield sensitivity (`~$29k–$89k+` across regimes vs. `$55k–$86k` at fixed rates).

---

### Rank 4 (High Consequence) — Original-Capital Accounting Mismatch (`-$999.74`), Oct/Dec Curve Stitching (`-$4,030`), & Re-Buying Rejected `4.09%` Feb-2036 Bond

1. **Section 2 vs. Section 3 Original-Capital Mismatch (`-$999.74`):**  
   Observed WInS outlay (`04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`) is **`$214,218.21` invested (`$214,093.21` + `$125` commissions) + `$85,781.79` original cash = `$300,000.00`** (`wins-verification-2026-11-18.md` also documents `$86,039.21` reconstructed `6 Nov` freeze cash and `$87,912.96` `18 Nov` cash). Yet `final_report_model_2026_12_02.py` (`first_spend`) computes **`$213,218.47`** (`carry = $86,781.53`) — creating **`+$999.74` of extra "2027 carry"** that never existed in WInS (`Independent counterfactual`):
   - **`-$161.49`** comes from importing `21 Oct` morning pre-trade ETF prices (`$23.17 / $24.28 / $23.89`) from `operating_audit_2026_11_04.py` instead of actual WInS fills (`$23.21 / $24.33 / $23.95`), while never updating ETF prices to Dec 2026/Jan 2027;
   - **`-$838.25`** comes from repricing the 5 bonds forward from `21 Oct 2026` to `1 Jan 2027` at frozen `21 Oct` yields after `15 Nov 2026` coupons roll off (`Feb2037 +$281.43`, `May2038 -$64.54`, `Nov2039 -$397.87`, `Nov2040 -$399.58`, `Nov2041 -$257.68`).
   Without an explicit reconciliation table, a judge comparing Section 2 (`$85,781.79` cash) to Section 3 (`$86,781.53` carry) will spot a `$999.74` discrepancy immediately.

2. **Mixed-Date Yield Anchors & Trading-Note #2 Contradiction (`lines 29–34, 54–65`):**  
   - The five held bonds (`2037–2041`) are anchored via `quote_yield()` to **`21 Oct 2026` pre-trade WInS quotes** (`5.074%`, `5.135%`, `5.278%`, `5.331%`, `5.421%`) — near the 2026 yield peak (`Primary external source`, FRED: `DGS10 = 5.13%` on 21 Oct → `4.86%` on 6 Nov → `4.93%` on 30 Nov; `DGS20 = 5.47%` → `5.29%` → `5.35%`; `DGS3 = 4.89%` → `4.59%` → `4.74%`).
   - Simultaneously, inside the **same** `2028` MILP, `BRIDGE` (`Treasury 5.375% Feb2031`, CUSIP `912810FP8` per TreasuryDirect) uses a **`1 Dec 2026`** 3-year par benchmark (`4.85%`) — six weeks later, and a hypothetical par rate rather than a `3.125-year` high-coupon bond yield — while `FIRST_YEAR_BRIDGE` (`Nov2027`) uses a `1 Dec` 1-year benchmark (`4.69%`).
   - **Worst of all:** `TOPUP_BONDS` forces the `2028` optimizer to price `Treasury 4.500% Feb2036` (CUSIP `912810FT0` per TreasuryDirect) at its anomalous `21 Oct` WInS price `103.164`, which `quote_yield()` anchors at **`4.087%`** — **`76 bps` below `Feb2031` (`4.85%`) and `99 bps` below `Feb2037` (`5.074%`)!** And the optimizer buys **`11` units (`$11,498`)** of it! Yet in **submitted Trading Note #2** (`05-deliverables/01-trading-notes-analysis/draft.md`), the team explicitly told Wharton: *"WInS prices the Feb-2036 bond we planned for 2037 at a 4.2% yield vs about 5.2% for similar bonds, so we skip it."* Re-buying `Feb2036` at an even lower `4.087%` yield in the Final Report directly contradicts the team's own Trading Notes Analysis.

3. **Independent Repricing on a Single Consistent Curve (`30 Nov 2026` FRED Primary Rates):**  
   Interpolating linearly across `30 Nov 2026` primary FRED constant-maturity yields (`DGS3 = 4.74%`, `DGS5 = 4.76%`, `DGS7 = 4.83%`, `DGS10 = 4.93%`, `DGS20 = 5.35%`) eliminates both the Oct/Dec date splice and the broken `4.087%` `Feb2036` yield (`Feb2036` normalizes to `4.87%`, `Feb2031` to `4.74%`, `2037–2041` to `4.90%–5.09%`). Even holding ETF prices constant at their October quotes (`Independent counterfactual`):
   - `first_spend` rises from `$213,218.47` to **`$216,056.19`** (`+$2,837.72`);
   - `add_spend` rises from `$156,502.38` to **`$157,694.96`** (`+$1,192.58`; exact same `2028` quantities);
   - `gift_start` drops by **`-$4,030.30`** (`$80,141.15 → $76,110.85`), shifting central `med_2031` to `$86,613` and the illustrative `2031` quote to **`$64,895–$71,000`** (`-$3,436` floor) — before even adding `~$950` for the corresponding Nov ETF price rise (`~6.5 yr` duration × `~20 bps`).

**Required Fix:** Add an explicit Section 2→Section 3 reconciliation bridge (`$214,218.21` actual WInS vs. modeled `2027` cost); reprice every modeled Treasury on **one consistent, dated primary curve**; remove the broken `4.087%` `Feb2036` WInS quote (using normalized market yield `~4.87%` if `Feb2036` is retained in `2028`, and explicitly explaining why `Feb2036` was skipped in Oct 2026 WInS but is usable at normalized market pricing in `2028`).

---

### Rank 5 (High Consequence) — Operating Reserve Ambiguity, Dead `2042` Slack (`$10,000`), Valuation Distortion, & `$12.3k` Compounded `0%`-Cash Drag

1. **Arbitrary Post-2037 `2%` Cumulative Slack (`lines 22, 129`):**  
   The model imposes `cumulative_cash >= PAYMENTS * 1.02` (`$510,000` by `2042`) across **all ten years**. Because `2038–2042` bills rely **0%** on `IBTO/IBTP/IBTQ` (they are paid strictly by contractual U.S. Treasury coupons and principal), forcing `$10,000` of cumulative slack through `2042` buys extra `2037–2041` Treasuries solely to strand **`$10,000.34`** of unused cash **after the final 2042 payment** (`$24,580.78` under on-time receipts)!  
   - *Independent MILP proof:* Removing post-`2037` slack (`5C1`, keeping `$1k–$5k` slack through ETF-exposed `2033–2037` and `$0` dead cash after `2042`) frees **`+$5,634.06`** (`gift_start = $85,775.21`) with zero loss of `2033–2037` ETF safety. Removing the redundant `2%` slack altogether on top of `20%/60d` (`5C2`) frees **`+$6,832.70`** (`$86,973.85`).

2. **Reserve Size Ambiguity & Valuation Distortion (`lines 156–178`):**  
   The model does not state a single crisp `1 Jan 2033` reserve figure; its `reserve_before_first_bill` varies by **`$59,356`** across `2%–6%` rates (`$414,362–$473,718` under `20%/60d`; `$427,642–$487,846` on-time) and exceeds a clean ten-payment annuity-due PV at every rate (`Independent counterfactual`):

| Valuation Basis (`1 Jan 2033`, before 1st `$50k` bill) | `@ 2%` | `@ 4%` | `@ 6%` | What Is Included / Distorted |
|---|---:|---:|---:|---|
| **Clean 10-yr `$50k` annuity-due PV** | `$457,917` | `$421,090` | `$388,756` | Exact benchmark for `$50,000 × 10` |
| **Model `on_time_anchor_proceeds`** | `$487,846` (`+$29,929`) | **`$455,759`** (`+$34,669`) | `$427,642` (`+$38,886`) | `$146,016` cash + `$243,000` bonds + `$66,742` zero-cpn ETF proxy (`@4%`) |
| **Model `20% haircut + 60d delay`** | `$473,718` (`+$15,801`) | **`$442,064`** (`+$20,974`) | `$414,362` (`+$25,606`) | `$146,016` cash + `$243,000` bonds + `$53,048` zero-cpn ETF proxy (`@4%`) |

   At the same time, the zero-coupon ETF proxy understates `1 Jan 2033` ETF market value (`$77,681` coupon-bearing at `4%` vs. `$66,742` on-time / `$53,048` `20%/60d`, a **`-$10,938` to `-$24,633` distortion**) while omitting **`~$18,006`** of real `2027–2032` ETF distributions that arrive in cash before `2033`!

3. **Compounded `0%`-Cash Opportunity Costs (`Independent counterfactual` at model's own `3.5%` short rate, `3.345%` net of `0.15%` fee):**
   - `$86,781.53` `2027` idle carry held 1 year (`2027→2028`): **`$2,903`** (`$4,209` at `4.85%` bridge yield);
   - `$75,000` `Feb-2031` bridge principal sitting `22.5 months` in `0%` cash before `1 Jan 2033`: **`$4,772`** (contributing to a **`$146,016.13`** cash pile on `1 Jan 2033` — nearly **three full years** of `$50,000` bills sitting in `0%` cash!);
   - `$68,330.91` `2031–2033` Gift cash lock held 2 years at `0%` (mandated by the frozen IPS): **`$4,647` net (`$4,867` gross)** — **more than double** the entire `+$2,129` median `2031` floor gain of `40/60` over `100%` short Treasuries (`$68,331` vs. `$66,202`)! Total uncredited `0%`-cash drag = **`$12,322`** (`$2,903 + $4,772 + $4,647`), *excluding* `2033–2042` post-first-bill idle bond/ETF cash.

**Required Fix:** Define the `2033` operating reserve cleanly as an exact holding list (`cash + bonds + ETFs`) plus a coupon-bearing valuation range; remove post-`2037` cumulative slack (`+$5,634` freed); deploy `2027` cash rather than leaving `$86.8k` idle; track `2027–2032` ETF distributions transparently; and disclose the IPS-mandated `2031–2033` `0%`-cash drag candidly.

---

### Rank 6 (Medium-High Consequence) — Weak Return Assumptions, Duration-Risk Erasure, Bull-Market Replays, Truncated Purchasing Power, & Unverified WInS Gift Tickers

1. **Short-Treasury Duration Risk Erased (`lines 232–233, 296–320`):**  
   - `simulate_returns` sets `rates = short_rate + .015 * (...)` and hard-floors them at **`-1.0%`** (`np.maximum(-.01, rates)`), implying short Treasuries can practically never suffer a bond bear market. Likewise, `historical_replays` proxies the `60%` short-Treasury sleeve with **FRED `GS3M`** (3-month T-bill yields: **`+2.10%`** in `2022`).
   - *Primary-source refutation (`ishares.com`):* If the `60%` sleeve holds `1–3` year Treasuries (like `SHY`, iShares 1–3 Year Treasury Bond ETF), `SHY` suffered **`-3.90%` NAV (`-3.88%` market)** in `2022` — a **`6.00 percentage-point` error** vs. `GS3M`! Swapping `SHY`'s `-3.90%` into `2022` drops `2020–2024` `gift_2031` by **`-$3,291`** (`$85,830 → $82,539`) and `max_gift` by **`-$2,656`** (`$69,279 → $66,623`). Allowing realistic `1–3 yr` duration volatility in Monte Carlo (`σ = 2.5%`, `ρ = +0.50`, no `-1%` floor → `p1` short return `-2.31%`) drops `p5` `2031` floor from `$55,964` to **`$54,915`** and raises nominal loss probability (`floor < 75% × start`) from `13.80%` to **`16.27%`** (`Independent counterfactual`). Conversely, if the `60%` sleeve is strictly `0–3` month T-bill ETFs (`SGOV`), `GS3M` fits closely — but then `SGOV` (not generic "short Treasuries") must be verified in WInS and named!

2. **Bull-Market Sample Bias in `historical_replays` (`2012–2025` Only, `lines 43–47`):**  
   All ten rolling 5-year windows in `2012–2025` avoid severe bear markets (`min gift_2031 = $82,983 > $80,141` start — **zero** windows lose nominal capital before `2031`!). Yet primary MSCI ACWI USD Net factsheets confirm the index launched `1 Jan 2001` and experienced two major bear markets in `2001–2011` (`2001: -16.21%`, `2002: -19.32%`, `2008: -42.19%`, `2007–2009` max drawdown `-58.38%`; `Primary external source`). Extending `historical_replays` back to `2001–2011` using primary MSCI ACWI USD Net + primary FRED `GS3M` (`Independent counterfactual`):
   - `2006–2010`: `gift_2031 = $80,034` (`floor = $59,966`, `max_gift = $63,858`);
   - `2007–2011`: `gift_2031 = $81,893` (`floor = $61,358`, `max_gift = $61,724`);
   - `2008–2012`: `gift_2031 = $80,179` (`floor = $60,074`, `max_gift = $60,694` — **below** the `$68,331` base quote!);
   - If `2001–2002` (`-16.21%`, `-19.32%`) hits in `2029–2030` after steady `2028`: `gift_2031 = $74,422` (`floor = $55,761`); if `2008` (`-42.19%`) hits in `2030`: `gift_2031 = $73,359` (`floor = $54,964`);
   - If `2001–2002` or `2008` hits in `2031–2032`, unpromised `$22,800` drops **`-11.1%` (`$20,273`)** or **`-12.4%` (`$19,983`)** with `$0` extra gift.

3. **Unverified WInS Gift Tickers (`2026_WGY_Final Report-FINAL.pdf` p. 2):**  
   The archived handout mandates: *"For all long-term portfolio modeling, teams may use only... Stocks available on WInS, Exchange-traded funds available on WInS, Government or Treasury bonds available on WInS."* `04-portfolio/wins-instruments.md` only verified `IBTM/IBTO/IBTP/IBTQ` and `43` US Treasury bonds — **no global-equity ETF (`VT`/`ACWI`) or short-Treasury ETF (`SGOV`/`SHV`/`SHY`) was ever recorded from WInS before trading closed**, and on `2 Dec` the WInS equity trade screen returned `"Tournament Has Ended"` (`repo-audit.md`). Under `RULE-AUTHORITY.md`, the team cannot assert an external ETF is on WInS; this gap must be flagged to the Team Leader / framed cleanly using WInS-verified short Treasuries (`1–3 yr` Treasury bonds are in `wins-instruments.md`) and explicit disclosure for the equity sleeve.

4. **Truncated Purchasing-Power Window (`lines 453–461`):**  
   `purchasing_power_example` applies `2.33%` Taiwan CPI over only **2 years** (`2031→2033`, `-14.1%` including `-10%` FX) — ignoring **4 prior years of inflation (`2027–2031`)**! Over the full **6 years (`2027→2033`)**, `0.90 / 1.0233^6 = 78.4%` (**`-21.6%`** local power); and in pure USD terms at `2.5%–3.5%` annual CPI (`Independent counterfactual`), `$68,331` buys **`$55,587–$58,922`**, `$75,000` buys **`$61,013–$64,672`**, and the `$22,800` nominal retained cap buys only **`$18,548–$19,660`** in `2027` dollars.

**Required Fix:** Specify the short-sleeve asset precisely (verify/use WInS-listed `1–3 yr` Treasuries with realistic `-4%` duration risk or obtain Team Leader / documented WInS confirmation for T-bill ETFs); extend historical replays across `2001–2025` using `SHY`/duration-adjusted returns where applicable; report full `6-year` (`2027→2033`) purchasing power.

---

### Rank 7 (Medium Consequence) — Frozen-IPS Structural Tradeoffs That Must Be Owned Candidly

1. **Payout Cap & Asymmetric Retained Flexibility:** Because extra giving is capped at gains above `$22,800`, Laura's nominal retained capital **never exceeds `$22,800`** (`$18.5k–$19.7k` real) if she funds the maximum gift, while Laura bears **100%** of `2031–2033` unpromised losses (`$21,112` p5 central; `$20,045` p5 adverse; `$19,983` under `2008` crash) and **100%** of late operating repairs (`$14,440–$15,625` at `$9,255`; `$0` at `$25k+`). Moreover, quoting **`$68,330–$75,000`** when the central median max gift is **`$70,411`** and `$75,000` is a **97th-percentile tail** invites sponsor disappointment if Laura delivers near the bottom 90% of the time; sponsor language must explicitly label `$68,300` as the backed commitment, `~$70,400` as expected outcome, and `$75,000` as favorable-market upside.
2. **Thin `40/60` Pre-2031 Reward-to-Downside Ratio vs. `100%` Short Treasuries:** In `final_report_model_2026_12_02.json` (`lines 500–568`), adding `40%` equities increases median `2031` floor by only **`+$2,129`** (`$68,331` vs. `$66,202`) and median max gift by **`+$2,921`** (`$70,619` vs. `$67,698`), while cutting the `p5` floor by **`-$7,543`** (`$55,964` vs. `$63,507`) and lifting the chance of `floor < 75% × start` from **`0.004%` to `13.80%`** (`31.91%` adverse) — all while the `2031–2033` `0%` cash lock throws away `~$4,647` of interest. Because the 4 Nov IPS is frozen, the report **cannot** switch to `0%` stocks or drop the cash lock; it must defend `40/60` honestly as a deliberate bounded growth posture for an entrepreneurial client rather than claiming risk-adjusted dominance.
3. **`0%` Global-Stock WInS Implementation Gap:** WInS ended with `$0` stocks (`0%` vs. `40%` Gift target; `-$19,477` to `-$34,313` gap depending on operating earmark). Section 2 must own this execution gap plainly rather than hiding behind `2027` Year-1 real-world staging.

---

## 3. Weaker / Secondary Objections (One Line Each)

1. **Omitted `2033` liquidation cost (`0.10%`):** `repair_and_give` charges `EXECUTION_COST = 0.10%` in `2028` and `2031` (`lines 242, 244`) but `$0` when selling unpromised `40/60` assets in `2033` for extra gifts or late repairs (`~$20–$30` impact; minor).
2. **Omitted WInS Gift-sleeve ticket fees (`$25/ETF`):** Operating trades deduct exact `$10/$25` commissions, whereas Gift deployment and annual `2028–2033` rebalances omit `$25` ETF ticket fees (`~$250–$400` cumulative drag; ~`0.3%–0.5%` of Gift start).
3. **Stale/misleading JSON key name:** `"design_10pct_haircut_and_30d_delay"` (`line 331`) retains `"design_"` despite the model shifting to `20% / 60d` — an easy copy-paste trap for report writers.
4. **Independent i.i.d. return shocks & zero operating-to-Gift tail correlation:** `simulate_returns` omits multi-year equity serial correlation/volatility clustering and leaves operating-bond/ETF shocks independent of `2028–2033` equity crashes outside the manual `stresses` table.

---

## 4. Honest Concessions — Attacks That Failed (or Partially Landed)

1. **Permitted operating instruments:** All seven `2028` modeled additions (`Feb2031`, `Feb2036`, `Feb2037`, `May2038`, `Nov2039`, `Nov2040`, `Nov2041`) are verified WInS-listed U.S. Treasuries (`04-portfolio/wins-instruments.md`), with zero prohibited derivatives, STRIPS, individual TIPS, margin, or non-USD FX exposure.
2. **Zero WInS P&L contamination:** All `$2,131.17` of observed WInS distributions/coupons and `+$4,953.79` unrealized gains (`wins-verification-2026-11-18.md`) are strictly excluded from Laura's `$300,000` (`2027`) + `$150,000` (`2028`) starting capital, complying with `2026_WGY_Final Report-FINAL.pdf` pp. 3–4.
3. **Internal algebraic conservation & solver optimality:** Across all branches, `first_spend + add_spend + cash + gift_start == $450,000`, `repair + base_after + extra_ceiling + retained_if_max == base + unpromised`, and `milp` converges optimally (`0.001%` relative gap).
4. **Simulated equity tail severity is realistic:** Central equity returns have `6.50%` arithmetic mean, `17.16%` annual standard deviation, `p5 = -22.04%`, and `p1 = -37.94%`, broadly consistent with primary MSCI ACWI USD Net data (`14.73%` 10-yr std dev; `-42.19%` in `2008`).
5. **ETF termination-date & Board-extension risk is real in principle:** The primary `IBTO` Summary Prospectus explicitly confirms that termination *"on or about December 15, 2033"* carries no fixed-payout guarantee and empowers the Board to **extend the termination date without shareholder approval** — validating calendar-slip stress testing (just not the degenerate `365d` bucket or zero-distribution + `20%`-haircut plug).
6. **Legacy `$19,892` 2027 over-spending error is fixed:** `first_spend <= $300,000` holds strictly with zero borrowing against `2028`.

---

## 5. Hardest Semifinal Judge Q&A Attacks

1. **"If your own model treats `IBTO/IBTP/IBTQ` as paying zero dividends, losing 20%, and missing January 1, why did you force Laura to buy `$73,000` of them in 2027 instead of direct Treasuries that give her `$33,600` MORE Gift capital with ZERO ETF risk?"**  
   *Student defendability today:* **Fails.** A high school presenter cannot coherently explain buying `$73k` of ETFs in `2027` under assumptions that make them worse than cash, while leaving `$86.8k` idle.
2. **"In Trading Note #2 you skipped the February 2036 Treasury because WInS mispriced it at 4.2% vs. 5.2% neighbors. Why does your Final Report model buy 11 units of that exact bond at 4.09%?"**  
   *Student defendability today:* **Fails.** Directly contradicts prior submitted work (`05-deliverables/01-trading-notes-analysis/draft.md`).
3. **"How does your reported confidence JUMP from 97.0% to 100.0% when a `$9,255` operating failure hits Laura's portfolio?"**  
   *Student defendability today:* **Fails.** Calling `100%` confidence when upside vanishes and flexibility drops by a third sounds like a broken statistic.
4. **"`IBTO`, `IBTP`, and `IBTQ` don't close until December 2033–2035 — one to three years AFTER Laura pays the January 2033 building gift. How did your model cut her 2033 gift to absorb a post-2033 ETF shortfall?"**  
   *Student defendability today:* **Fails.** Exposes a literal time-travel bug (clawback) unless post-`2033` defaults are modeled separately from pre-`2033` repairs.
5. **"Your 40% stock sleeve adds only `$2,129` to the median 2031 floor at a `$7,543` downside cost, while your 2031–2033 0%-cash rule forfeits `$4,647` of T-bill interest. Why take equity risk only to throw away twice the gain in idle cash?"**  
   *Student defendability today:* **Survivable only with candor.** Must explain that the 2031 cash lock protects Laura's co-sponsor credibility (reputational loss is asymmetric) and that `40/60` is a deliberate, moderate growth concession — without pretending the math is free.
6. **"Your `$68,330–$75,000` quote covers only 20.3% of paths from 2028 even at frozen October yields, and falls to `$29,000–$38,000` if rates fall 150 bps (just slightly more than they already moved in 2026). How is `$68,330–$75,000` a credible planning number today?"**  
   *Student defendability today:* **Fails unless reframed.** Must distinguish today's unconditional `2028` planning range (including rate sensitivity) from the *conditional* rule-update example assuming Laura actually stands at `$91,199` in `2031`.

---

## 6. Required-Fixes Roadmap (To Upgrade Verdict to `SURVIVES`)

| Priority | Required Fix | Target Owner | Exact Acceptance Test |
|---|---|---|---|
| **P0-1** | **Eliminate Rank-1 ETF/2027-template distortion:** Either model Laura's real `2027–2028` plan with direct WInS Treasuries (**5B**, bridging explicitly from Section 2's 2/3-scale WInS holdings), **or** deploy `$86,782` `2027` cash immediately (**5A**) and credit primary iShares coupons + pull-to-par (**5D**). | Lead Strategist & Quant Modeler | Zero unforced `0%` idle cash in `2027` and no incoherent `0%`-coupon/`-20%`-NAV penalty on `IBTO/IBTP/IBTQ`. |
| **P0-2** | **Fix Rank-2 causal timeline & delay buckets:** Strip post-`2033` shortfalls out of `repair_and_give` unless resolved pre-`2033` (and resolve hold-to-closing vs. `2033` sale); report true non-clawback post-`2033` default risk; replace degenerate `365d` delay with true bill-boundary slips (`>13d`, `>378d`). | Quant Modeler | `operating_gap_probability` accurately reflects post-`2033` defaults (`50.9%–100%` if unprefunded ETFs slip `380d` or fail); no silent clawback. |
| **P0-3** | **Rebuild Rank-3 confidence reporting:** Remove `whole_interval_coverage` under distress (`100%` bug); report separate floor-preservation probability across the `$18k–$30k` top-up cliff, upper-end attainability (`median $70.4k`, `3%` at `$75k`), and unconditional `2028` planning range with `2027–2028` yield sensitivity. | Lead Strategist & Quant Modeler | No scenario shows higher "confidence" when an operating failure destroys upside. |
| **P0-4** | **Fix Rank-4 accounting bridge, curve consistency, & Feb-2036:** Publish the exact `$999.74` Section 2 (`$214,218.21` WInS) → Section 3 (`2027` start) bridge; price every bond on one dated primary Treasury curve (`30 Nov 2026` FRED or latest); delete the broken `4.087%` `Feb2036` WInS quote. | Quant Modeler | Zero mixed Oct/Dec rate stitching and zero contradiction with Trading Note #2. |
| **P0-5** | **Fix Rank-5 slack & valuation:** Drop cumulative `2%` slack after `2037`; state one crisp `2033` reserve schedule + coupon-bearing valuation; account for `2027–2032` ETF distributions; remove stale `"design_10pct..."` JSON label. | Quant Modeler | Zero stranded `$10k` post-`2042` surplus; reserve valuation matches instrument coupons. |
| **P1-1** | **Fix Rank-6 duration/historical/CPI/ticker limits:** Allow `-4%` short-Treasury duration shocks (or verify/name T-bill ETFs with Team Leader under `RULE-AUTHORITY.md`); extend historical replays to `2001–2025` (`MSCI ACWI` + `SHY`); report `6-yr` (`2027–2033`) purchasing power. | Quant Modeler & Lead Strategist | Bear markets (`2001–02`, `2008`, `2022` `SHY`) tested; WInS Gift-ETF eligibility resolved/disclosed cleanly. |
| **P1-2** | **Own Rank-7 frozen-IPS & WInS gaps candidly:** Acknowledge `0%` WInS stocks in Section 2, defend `40/60` + `0%` cash lock without claiming free math, and write sponsor language distinguishing backed base vs. central expectation vs. `97th`-pct upside. | Lead Strategist | Passes `judge-panel` and `rules-auditor` checks without overselling. |

---

## 7. Sources & Authority Boundaries

### Repository Competition-Rule & Account Authority (Exclusive Rule Source per `00-competition/RULE-AUTHORITY.md`)
- `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf` (pp. 1–5: permitted investments, `$300,000` original-capital table, `$300k` 2027 + `$150k` 2028 projection rule, no WInS P&L leakage, IPS consistency).
- `00-competition/deliverable-specs.md`, `00-competition/client-brief-laura-gao.md`, `00-competition/evaluation-criteria.md`, `00-competition/week-4-email-2026-10.md`, `00-competition/week-5-email-2026-10.md`.
- `05-deliverables/02-investment-policy-statement/submitted.md`, `05-deliverables/01-trading-notes-analysis/draft.md`, `02-strategy/strategy-2026-11-04.md`.
- `04-portfolio/evidence/wins-transactions-observed-2026-11-18.csv`, `04-portfolio/evidence/wins-holdings-observed-2026-11-18.csv`, `04-portfolio/wins-verification-2026-11-18.md`, `04-portfolio/wins-instruments.md`, `04-portfolio/trade-log.md`.

### Primary External Market & Issuer Sources (Investments/Markets Only; Verified 2 December 2026)
- **BlackRock / iShares** Fact Sheets (as of 30 Sep 2026) & Product Pages (late Nov 2026) for `IBTO`, `IBTP`, `IBTQ` (`0.07%` ER; 30-Day SEC Yields `4.93%` / `5.00%` / `5.02%`; Effective Durations `5.69` / `6.40` / `7.03` yrs; Weighted Avg Coupons `4.04%` / `4.13%` / `4.28%`): https://www.ishares.com/us/literature/fact-sheet/ibto-ishares-ibonds-dec-2033-term-treasury-etf-fund-fact-sheet-en-us.pdf · https://www.ishares.com/us/literature/fact-sheet/ibtp-ishares-ibonds-dec-2034-term-treasury-etf-fund-fact-sheet-en-us.pdf · https://www.ishares.com/us/literature/fact-sheet/ibtq-ishares-ibonds-dec-2035-term-treasury-etf-fund-fact-sheet-en-us.pdf
- **BlackRock / iShares** `IBTO` Summary Prospectus (termination *"on or about December 15, 2033"*, no fixed-payout guarantee, Declining Yield Risk, Board power to extend termination date without shareholder approval): https://www.ishares.com/us/literature/summary-prospectus/sp-ishares-ibonds-dec-2033-term-treasury-etf-10-31.pdf
- **BlackRock / iShares** `SHY` (iShares 1–3 Year Treasury Bond ETF) 2022 calendar-year performance (`-3.90%` NAV, `-3.88%` market price): https://www.ishares.com/us/products/239452/ishares-13-year-treasury-bond-etf
- **Federal Reserve Bank of St. Louis (FRED)** Daily Market Yield on U.S. Treasury Securities at Constant Maturity (`DGS3MO`, `DGS1`, `DGS2`, `DGS3`, `DGS5`, `DGS7`, `DGS10`, `DGS20` for 21 Oct, 6 Nov, and 30 Nov 2026) and `GS3M` (`2000–2025`): https://fred.stlouisfed.org/series/DGS10 · https://fred.stlouisfed.org/series/DGS3 · https://fred.stlouisfed.org/series/GS3M
- **U.S. Department of the Treasury / TreasuryDirect** Securities Search API (CUSIPs `912810FP8` `5.375% 15-Feb-2031`, `912810FT0` `4.500% 15-Feb-2036`, `912810PT9` `Feb-2037`, `912810PX0` `May-2038`, `912810QD3` `Nov-2039`, `912810QL5` `Nov-2040`, `912810QT8` `Nov-2041`): https://www.treasurydirect.gov/TA_WS/securities/search?format=json&cusip=912810FP8
- **MSCI** *MSCI ACWI Index (USD) Factsheet* (30 Oct 2026, USD Net Returns: `2001–2025` calendar returns, `14.73%` 10-yr annualized std dev, `58.38%` max drawdown `2007-10-31` to `2009-03-09`): https://www.msci.com/documents/10199/255599/msci-acwi-net.pdf
- **Internal Revenue Service (IRS)** *Publication 550* (cost-basis commission capitalization and accrued interest on bond purchases): https://www.irs.gov/publications/p550

---

## 8. Addendum: Red-Team Review of Pre-2033 Cash Settlement (`prefund_with_settled_fund_sale_cash`)

**Context Audited (`msg_96b355fe923b`):** Review of the additional application proposing to replace uncertain `IBTO/IBTP/IBTQ` terminal payouts (`Dec 2033–2035`) with settled cash prior to disbursing the `1 Jan 2033` building gift (`prefund_before_gift` in `03-modeling/src/final_report_model_2026_12_02.py`, lines `240–266` in the `21:53` `549`-line revision; `prefund_with_settled_fund_sale_cash` and `costly_completion_and_2032_drawdown_and_fund_sale_unavailable` in `final_report_model_2026_12_02.json`, lines `1098–1107`), centered on a **`$58,321` (`$58,321.38`)** net cash threshold and **`$66,601` (`$66,600.61`)** discounted `2033` sale-proceeds proxy.

### 8.1 Verdict on Pre-2033 Cash Settlement

**Verdict: `SHOULD BE REVERSED AS A BASE-PLAN FEATURE` (`SURVIVES ONLY AS A CONTINGENCY FALLBACK, NEVER AS THE PRIMARY OPERATING DESIGN`).**

- **Honest concession:** If Laura actually holds `IBTO/IBTP/IBTQ` in `2027` and retains them into `2033`, requiring verified settled cash before disbursing an irreversible `1 Jan 2033` building gift genuinely closes Rank 2A's post-`2033` no-clawback default trap (`$30,197` median unfunded operating shortfall if fund cash fails in `2033–2035`).
- **Why it fails as a primary operating recommendation:** Selling three target-maturity Treasury ETFs on `1 Jan 2033` into `0%` cash is an expensive workaround that creates five distinct distortions — and is strictly dominated by either (a) funding the `2027–2028` operating schedule with WInS-listed direct Treasuries (`direct_plan` / Counterfactual **5B**: `$113,742` Gift start, `+$33,601` more Gift capital, **zero** ETF sale or settlement risk) or (b) resolving any ETF-to-Treasury/cash conversion **before the `2031` co-sponsor announcement**.

### 8.2 Attack 1 — Dead `2042` Cash Drives the `$58,321` Threshold, Excess Proceeds (`$8.3k–$19.2k`) Are Silently Trapped, & Early Sale Forfeits `$6.4k–$7.3k` of Yield

1. **The `$58,321` threshold is inflated by `$10,000` of dead post-`2042` cash (`Independent counterfactual`):**  
   In `prefund_before_gift` (`line 249`), `needed = minimum_extra_cash(plan["cash"], events, PAYMENTS * (1 + CUSHION)) = $58,321.38`, compared with **`$52,996.38`** (`-$5,325.00`) for raw bills without cushion. Without ETF receipts, cumulative direct-Treasury deficits actually peak in **`2037`** (`-$52,996.38` raw / `$57,996.38` with `$5,000` `2%` cushion). The higher `$58,321.38` threshold occurs in **`2042`** (`$48,321.38` raw + **`$10,000.00`** `2%` cushion) — cash stranded *after* Laura's final residency payment ends! Triggering a before-gift top-up between `$52,996` and `$58,321` slashes Laura's `2033` gift or retained flexibility solely to leave unused cash sitting in `2042`.
2. **Trapped-surplus bug (`line 251: added_cash = sale_cash + repair`):**  
   At a `0%` discount, `sale_cash = $66,600.61` exceeds `$58,321.38` by **`+$8,279.24`**. Yet `prefund_before_gift` injects `100%` of `sale_cash` permanently into `0%` operating reserve cash (`cash_after_bills[2042] = $18,279.24` at `0%` discount vs. `$10,000.00` at `20%` discount) and **never releases** the excess `$8,279` to the building gift or retained flexibility! At realistic coupon-bearing `1 Jan 2033` sale value (`$77,528` net at `4%`), **`$19,207`** above `$58,321` (`$24,532` above raw bills) gets silently trapped in `0%` reserve cash.
3. **Idle cash bloat (`$204k–$213k`) & strategy contradiction:**  
   Liquidating `IBTO` (`~1 yr` early), `IBTP` (`~2 yrs` early), and `IBTQ` (`~3 yrs` early) into `0%` cash swells `1 Jan 2033` cash to **`$204,337.50–$212,616.74`** (`40.9%–42.5%` of the entire `$500,000` ten-year commitment), forfeiting **`$6,386` (at `3.5%`) to `$7,326` (at `4.0%`)** of Treasury interest across `2033–2035` (`Independent counterfactual`). It also directly contradicts executed Trading Notes #1–#3 (*"we hold to the end, so only the final payout matters"*) and the submitted IPS (*"upcoming payments remain in cash, later matched holdings supply later bills"*).

### 8.3 Attack 2 — The `$66,601` Proxy Has a `-$10,927` Valuation Bias and Tests Uncalibrated `40%–100%` Discounts

`prefund_before_gift` values `IBTO/IBTP/IBTQ` on `1 Jan 2033` via `operating_path(plan, 0, 0)` (`$66,742.35` gross; **`$66,600.61`** net of `0.10%` execution cost and `$75` fees), which discounts `Oct 2026` share prices (`$23.17/$24.28/$23.89`) at `4%` with **zero coupons**. In reality, on `1 Jan 2033`, `IBTO` (`~0.95 yr`), `IBTP` (`~1.95 yrs`), and `IBTQ` (`~2.95 yrs`) have a combined duration of only **`~2.1–2.2` years** and pay `4.04%–4.28%` coupons (`0.07%` ER) on `$77,428` implied par (`Independent counterfactual`):

| `1 Jan 2033` Yield Level | Model Zero-Cpn Net Sale | Top-Up vs. `$58,321` | Realistic Coupon-Bearing Net Sale (`$77,428` Par) | Top-Up vs. `$58,321` | Top-Up Even w/ `5%` NAV Liquidity Disc. |
|---:|---:|---:|---:|---:|---:|
| **`2%`** | `$69,585.01` | `$0.00` | `$80,961.88` | `$0.00` | `$0.00` |
| **`4%`** *(base)* | **`$66,600.61`** | `$0.00` | **`$77,528.03`** (`+$10,927`) | `$0.00` | `$0.00` |
| **`6%`** | `$63,788.11` | `$0.00` | `$74,291.85` | `$0.00` | `$0.00` |
| **`8%`** | `$61,135.60` | `$0.00` | `$71,239.62` | `$0.00` | `$0.00` |
| **`10%`** | `$58,632.15` | `$0.00` | `$68,358.71` | `$0.00` | `$0.00` |
| **`12%`** | `$56,267.66` | `$2,053.71` | `$65,637.51` | `$0.00` | `$0.00` |
| **`15%`** | `$52,961.32` | `$5,360.06` | `$61,831.93` | `$0.00` | `$0.00` |

- **Two fatal proxy flaws:** (1) The zero-coupon proxy understates `1 Jan 2033` sale proceeds by **`-$10,927`** at `4%`, artificially shrinking the breakeven discount that triggers a top-up to **`12.42%`** (`$8,279` margin vs. `$58,321`; `20.40%` vs. `$52,996` raw bills). (2) A `40%–100%` shortfall on a `2.1`-year U.S. Treasury ETF basket cannot be caused by interest rates (even `15%` Treasury yields leave `$61,832 > $58,321`). It can occur only during an exchange halt, custodian freeze, or systemic Treasury market lockup — which would simultaneously freeze cash and direct Treasuries, making a `100%` ETF-sale failure paired with `100%` unimpaired direct bonds internally inconsistent.

### 8.4 Attack 3 — Direct Clash With the `2031` Backing Rule, Before-Gift Top-Ups, & the Compound Failure Branch

Because the submitted IPS locks `75%` of Gift capital in cash in **`2031`** *after* verifying operating protection, deferring ETF cash conversion until **`1 Jan 2033`** hangs an unresolved **`$58,321` contingent liability** over Laura's `2031` co-sponsor promise for **24 months**. Recomputing `conditional_quote` across all three `2031` wealth states (`Independent counterfactual` & `Model output` lines `1098–1107`):

| `2031` Gift Wealth State | Sale Discount & Before-Gift Top-Up (`vs. $58,321`) | Central Interval Coverage / Undershoot | Adverse Interval Coverage / Undershoot | Central Med / Adv `p5` Retained | Operating Gap Prob. (Unfunded Bills) |
|---|---|---:|---:|---:|---:|
| **`p50` (`$91,199`)**<br>Floor `$68,331`, Unprom. `$22,800`, Upper `$75k` | `20%` (`$5,056` top-up)<br>`40%` (`$18,391` top-up)<br>`50%` (`$25,059` top-up)<br>`100%` (`$58,321` top-up) | `100.0%` / `0.0%`<br>`99.8%` / `0.2%`<br>`46.8%` / **`53.2%`**<br>`0.0%` / **`100.0%`** | `100.0%` / `0.0%`<br>`99.2%` / `0.8%`<br>`27.1%` / **`72.9%`**<br>`0.0%` / **`100.0%`** | `$19,824` / `$14,990`<br>`$6,489` / `$1,654`<br>`$0` / `$0`<br>`$0` / `$0` | `0.0%`<br>`0.0%`<br>`0.0%`<br>`0.0%` |
| **`p5` (`$74,693`)**<br>Floor `$55,964`, Unprom. `$18,673`, Upper `$61k` | `20%` (`$5,056` top-up)<br>`40%` (`$18,391` top-up)<br>`50%` (`$25,059` top-up)<br>`100%` (`$58,321` top-up) | `100.0%` / `0.0%`<br>`86.0%` / **`14.0%`**<br>`1.1%` / **`98.9%`**<br>`0.0%` / **`100.0%`** | `100.0%` / `0.0%`<br>`71.5%` / **`28.5%`**<br>`0.3%` / **`99.7%`**<br>`0.0%` / **`100.0%`** | `$15,321` / `$11,362`<br>`$1,986` / **`$0`**<br>`$0` / `$0`<br>`$0` / `$0` | `0.0%`<br>`0.0%`<br>`0.0%`<br>`0.0%` |
| **Compound failure (`costly_completion`, `$42,180`)**<br>Floor `$31,603`, Unprom. `$10,545`, Upper `$35k` | `20%` (`$5,056` top-up)<br>`40%` (`$18,391` top-up)<br>`100%` (`$58,321` top-up) | `100.0%` / `0.0%`<br>`0.0%` / **`100.0%`**<br>`0.0%` / **`100.0%`** | `100.0%` / `0.0%`<br>`0.0%` / **`100.0%`**<br>`0.0%` / **`100.0%`** | `$6,451` / `$4,215`<br>`$0` / `$0`<br>`$0` / `$0` | `0.0%`<br>`0.0%`<br>**`100.0%`** (`$17,472` gap) |

- **Key compound-branch finding:** Under `costly_completion_and_2032_drawdown_and_fund_sale_unavailable` (`Model output` lines `1098–1107`), `2031` wealth shrinks to `$42,180.06`. When the `$58,321.38` fund-sale shortfall collides with the `-40%` `2032` equity crash, `$40,849.74` of Gift assets is completely consumed (`base = $0`, `ceiling = $0`, `retained = $0`), leaving an unfunded **`$17,471.64` operating gap** (**`$12,146.64`** excluding the `2%` cushion) — **a simultaneous `100%` wipeout of the building gift, `100%` loss of retained flexibility, and `100%` operating default**!

### 8.5 Attack 4 — Delayed Settlement Calendar Reality (`1 Jan 2033` Is a Saturday) & Zero Near-Term Payment Risk

1. **Year-end holiday/settlement trap (`Primary external source`):** **`1 January 2033` is a Saturday**. Under NYSE holiday rules (`nyse.com/markets/hours-calendars`), U.S. exchanges observe New Year's Day on **Friday `31 December 2032`**. Under SEC Rule 15c6-1 (`T+1` settlement effective May 28, 2024; `investor.gov`), having settled cash *before* `1 Jan 2033` requires selling ETFs no later than **Wednesday `29 December 2032`** — straight into year-end thin liquidity when bond-ETF arbitrage slows and bid/ask or NAV discounts widen (Federal Reserve Board FEDS `2020-066`, Rappoport & Tuzun 2020; consistent with WInS's observed `~8%` off-hours spreads).
2. **Direct Treasuries + cash ALREADY fund `2033–2035` (`Independent counterfactual`):** Without a single dollar from `IBTO/IBTP/IBTQ`, direct Treasury receipts plus `2028` cash equal **`$146,016.12`** on `1 Jan 2033`, leaving **`+$96,016.12`** after the `2033` bill, **`+$56,074.88`** after `2034`, and **`+$16,133.62`** after `2035`. The first direct cash deficit does not arrive until **`1 January 2036`** (`-$23,807.62`, peaking at `-$52,996.38` on `1 Jan 2037`).
3. **Operational takeaway:** Delayed ETF settlement at `1 Jan 2033` poses **zero threat** to `2033–2035` operating payments; it threatens only an early, irreversible `1 Jan 2033` building-gift disbursement. If ETFs are held at all, the sensible rule is **not** panic-selling on `29 Dec 2032`, but delaying building-gift disbursement until mid-January `2033` `T+1` settlement clears in normal liquidity — or eliminating ETFs up front in `2027–2028` (`direct_plan`) / converting them before the `2031` sponsor quote.

### 8.6 Required Fixes Specifically for Pre-2033 Cash Settlement

1. **Adopt `direct_plan` (**5B**) for Laura's `2027–2028` operating plan** rather than relying on a forced `1 Jan 2033` ETF liquidation (`+$33,601` Gift capital, zero ETF settlement risk, zero IPS/Trading-Note contradiction).
2. **If keeping `IBTO/IBTP/IBTQ` with a pre-gift cash-settlement fallback:**
   - Remove the dead `2042` `$10,000` cushion from the threshold (`$52,996` raw / `$57,996` with `2037` cushion instead of `$58,321`).
   - Release excess sale proceeds above the required threshold to Gift/retained flexibility rather than trapping `$8,279–$19,207` inside `0%` reserve cash (`line 251`).
   - Replace the zero-coupon `$66,601` proxy with coupon-bearing `~2.1`-year Treasury ETF valuation (`$77,528` at `4%`) paired with explicit rate and liquidity-discount shocks.
   - Move any planned conversion **before the `2031` co-sponsor announcement** so a `$58,321` contingent liability does not overhang the backed `2031` sponsor floor for two years.
   - Replace implied year-end `29 Dec 2032` trading with **mid-January `2033` `T+1` settlement gating prior to gift disbursement**.

### Additional Primary External Sources for Section 8 (Verified 2 December 2026)
- **U.S. Securities and Exchange Commission (SEC), Investor.gov** — *New "T+1" Settlement Cycle: What Investors Need to Know* (effective May 28, 2024): https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/new-t1-settlement-cycle-what-investors-need-know-investor-bulletin
- **Federal Reserve Board** — Rappoport, D., & Tuzun, T. (2020), *Dislocations in Bond ETFs during COVID-19* (`FEDS 2020-066`): https://www.federalreserve.gov/econres/feds/files/2020066pap.pdf
- **New York Stock Exchange (NYSE)** — *Holidays & Trading Hours* (Saturday New Year's Day observed on preceding Friday): https://www.nyse.com/markets/hours-calendars
