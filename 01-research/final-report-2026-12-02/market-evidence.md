# Market Evidence & Model Inputs for Laura's 2028–2033 Gift Portfolio

**Date:** 2 December 2026  
**Track:** Returns and Adverse Markets (`01-research/final-report-2026-12-02/market-evidence.md`)  
**Governing Policy Authority (Frozen):** [Submitted IPS (`submitted.md`)](../../05-deliverables/02-investment-policy-statement/submitted.md) (4 Nov 2026); [Final Report Requirements (`2026_WGY_Final Report-FINAL.pdf`)](../../00-competition/source-documents/2026_WGY_Final%20Report-FINAL.pdf); [Exclusive Rule Authority (`RULE-AUTHORITY.md`)](../../00-competition/RULE-AUTHORITY.md)

> **Governance & Scope Notice:** Under our 4 November 2026 Investment Policy Statement (IPS), Laura's ten $50,000 operating payments (January 2033–2042) are funded first from the 2027 ($300,000) and 2028 ($150,000) contributions; only verified surplus enters the **Gift Portfolio**. Through 2030, the Gift Portfolio targets **40% broad global stocks and 60% short US Treasury bonds, funds holding those bonds, or cash**. In 2031, after rechecking operations, **75%** of remaining Gift capital moves into **cash (assumed 0% interest)** to back the lower-end co-sponsor budget, while **25%** stays unpromised in the 40/60 mix. In 2033, extra giving above that base is capped at gains above the initial unpromised 2031 capital, and any operating shortfall always overrides the building gift. WInS trading closed 6 November 2026. This memo provides dated external market evidence, defensible model parameters, stress scenarios, and decision implications strictly **within** that frozen policy—**not** a policy redesign, trade instruction, or Final Report draft.

**Epistemic Labels Used Throughout:**
- **MARKET DATA:** Observed historical prices, yields, or macro readings on stated dates from official records.
- **INSTITUTIONAL CMA:** Forward-looking multi-year expected return, volatility, and correlation estimates published by asset managers or actuarial surveys.
- **HISTORICAL EMPIRICAL:** Realized historical returns, standard deviations, drawdowns, and correlations computed from primary index/fund series.
- **MODEL ASSUMPTION:** Calibrated parameter inputs chosen for `03-modeling/` simulations and stress tests.
- **CONVENTION:** Frozen IPS policy rules or competition modeling rules.
- **INFERENCE:** Analytical judgment linking evidence to Laura's 2028–2033 Gift Portfolio.

---

## 1. Executive Summary

- **Today's front-end US Treasury rates fundamentally change the cash vs. 40/60 comparison.** As of 30 November 2026, US Treasury yields sit at **4.32%** (3-month) and **4.74%** (2-year), up +65 bps and +127 bps since year-end 2025 (`MARKET DATA`, FRED). Leaving verified Gift money in **0% idle cash** (the WInS cash assumption) forfeits **+$12,192** in median 2031 wealth per $100,000 relative to 1–3 year short Treasuries alone (**$112,192 vs. $100,000**) and loses **−10.2% to −11.4%** in real purchasing power over five years at `2.17%–2.44%` expected inflation.
- **Institutional 2026 capital market assumptions cluster tightly below long-run US stock history.** Across Vanguard's Capital Markets Model (Sep 30, 2026), Horizon Actuarial's 43-advisor survey (Aug 2026), and J.P. Morgan's 2027 LTCMA (Sep 30, 2026), forward **geometric** (compound annual) nominal USD return expectations span **~6.0%–7.0% net** for global equities (`~15.7%–17.9%` volatility) and **~3.5%–4.4%** for US cash / 1–3 year Treasuries (`~0.7%–2.2%` volatility). Moving from 100% short Treasuries to the frozen **40/60 Gift policy** adds a modest **+$4,085** in median 2031 wealth per $100,000 (`$116,277 vs. $112,192`, `+$3,061` median backed floor) and **+$20,741** at the 95th percentile, in exchange for a **−$6,737** lower 5th-percentile 2031 floor (`$72,413 vs. $79,150`) and a **9.0%–16.7%** chance of being below initial principal in 2031 (`MODEL ASSUMPTION` / `INFERENCE`).
- **Geometric horizon forecasts must not be plugged directly into 1-year simulation inputs.** Because annual volatility shrinks multi-year compounding (`volatility drag`), a **6.50% geometric** Base global-equity forecast with **16.5% simple annual standard deviation** requires a **7.74% arithmetic** 1-year expected return (`m = 6.30%`, `s = 15.23%` in log-returns). Conversely, `03-modeling/src/strategy_policy_2026_11_04.py` fed `0.065` directly as an arithmetic mean, making its Base case roughly ~120–150 bps more conservative than 2026 institutional midpoints.
- **Stock–bond correlation is regime-dependent, not safely negative.** While 2000–2021 saw negative correlation (`−0.65` between S&P 500 and 10-year Treasuries), inflation and rate-hike regimes flip the sign positive: in 2022 (`DGS2` `+368 bps`), global stocks (`MSCI ACWI Net −18.36%`, `VT −18.00%`) and 1–3 year Treasuries (`VGSH −3.86%`, `SHY −3.90%`) fell together, handing a 40/60 mix a **−9.52%** loss. Even with 2026's **~4.5%–4.7%** starting yield cushion, a severe `+300–400 bps` rate shock in 2030 cuts the 2031 backed floor by **−$16,745 per $100,000** (`$69,662 vs. $86,407` baseline). By contrast, the identical crash in **2032** leaves the `$86,407` cash floor intact unless an operating-reserve shortfall drains it (`CONVENTION` / `MODEL ASSUMPTION`).
- **Mandatory WInS implementation flag:** Repo WInS verification (`04-portfolio/wins-instruments.md`) confirmed 2028–2031 individual US Treasury bonds (`T-BONDs`) and target-maturity `iBonds` ETFs (`IBTM`–`IBTQ`), **not** broad global equity ETFs (`VT`, `ACWI`) or short Treasury ETFs (`VGSH`, `SHY`, `VBIL`, `SGOV`, `SHV`). Those ETFs are used here strictly as **illustrative market fee/return benchmarks** and are flagged for WInS listing confirmation before any ticker-specific modeling in the Final Report.

**Say it in one sentence (for a judge):** *Today's 4.3%–4.7% short Treasury yields mean idle cash costs Laura roughly $12,000 per $100,000 before 2031, while adding 40% global stocks buys moderate upside at the real risk of a 2030 stock-and-rate drop that shrinks the floor she announces to co-sponsors.*

---

## 2. Current US Yield Curve & Macro Baseline (30 Nov – 2 Dec 2026)

In plain English: a **yield curve** shows the annual interest rate the US government pays to borrow money for different lengths of time—from 1 month up to 30 years. Because Laura's Gift Portfolio only runs for 3 years before her 2031 sponsor announcement (and 5 years until 2033) and holds *"short US Treasury bonds nearing repayment, funds holding those bonds, or cash"*, the **front end** (3-month to 3-year yields) drives her safe asset return.

| Metric / Tenor | Repo Baseline (`29 Sep 2026`) | Year-End `31 Dec 2025` (FRED) | Latest Official (`30 Nov / 2 Dec 2026`, FRED) | Change vs. `31 Dec 2025` | Role for Laura's 2028–2033 Gift Portfolio |
|---|---:|---:|---:|---:|---|
| FOMC Target Range (`DFEDTARL`–`DFEDTARU`) | 3.75%–4.00% *(hiked Sep 2026)* | — | **3.75%–4.00%** *(2 Dec 2026)* | — | Policy rate floor governing overnight & T-bill yields (`MARKET DATA`) |
| Effective Fed Funds Rate (`DFF`) | — | — | **3.89%** *(30 Nov 2026)* | — | Real-world overnight cash anchor vs. 0% WInS cash (`MARKET DATA`) |
| **1-Month US Treasury (`DGS1MO`)** | 4.04% | — | **4.28%** | — | Ultra-short Treasury bill benchmark (`MARKET DATA`) |
| **3-Month US Treasury (`DGS3MO`)** | 4.25% | 3.67% | **4.32%** | **+65 bps** | Cash-equivalent benchmark (`VBIL` / `SGOV` zone) (`MARKET DATA`) |
| **6-Month US Treasury (`DGS6MO`)** | 4.36% | — | **4.50%** | — | Short Treasury bill zone (`SHV` zone) (`MARKET DATA`) |
| **1-Year US Treasury (`DGS1`)** | 4.58% | — | **4.64%** | — | Annual reinvestment horizon (`MARKET DATA`) |
| **2-Year US Treasury (`DGS2`)** | 4.89% | 3.47% | **4.74%** | **+127 bps** | Core 1–3Y Treasury ETF zone (`VGSH` / `SHY` avg duration ~1.8 yrs) (`MARKET DATA`) |
| **3-Year US Treasury (`DGS3`)** | 4.98% | — | **4.74%** | — | Matches 2028–2031 pre-announcement horizon (`MARKET DATA`) |
| 5-Year / 10-Year US Treasury (`DGS5` / `DGS10`) | 5.06% / 5.26% | — | **4.76% / 4.93%** | — | Reference for intermediate/long rates & operating reserve (`MARKET DATA`) |
| 20-Year / 30-Year US Treasury (`DGS20` / `DGS30`) | 5.64% / 5.59% | — | **5.35% / 5.31%** | — | Long-end anchor (`MARKET DATA`) |
| 5-Yr / 10-Yr Breakeven Inflation (`T5YIE` / `T10YIE`) | 2.37% / 2.35% *(1 Sep)* | — | **2.17% / 2.15%** *(30 Nov)* | −20 bps *(vs. 1 Sep)* | Market-implied inflation eroding building gift & cash (`MARKET DATA`) |
| Headline / Core CPI YoY (`CPIAUCSL` / `CPILFESL`) | 3.35% / 2.45% *(Aug)* | — | **3.72% / 2.57%** *(Sep 2026)* | — | Oct 2026 indices printed `337.476` / `339.900`; see data note below (`MARKET DATA`) |

*Sources: `01-research/market-context/us-treasury-par-yield-curve-2026.csv` (29 Sep 2026 row); Federal Reserve H.15 via FRED (`DGS1MO`–`DGS30`, `DFF`, `DFEDTARL`, `DFEDTARU`, `T5YIE`, `T10YIE`, `CPIAUCSL`, `CPILFESL`), retrieved 2 December 2026.*  
*Data limit note:* In FRED `CPIAUCSL` and `CPILFESL`, the October 2026 index levels (`337.476` headline, `339.900` core) are present, but the October 2025 comparison observation is missing in the series extract, so an official October 2026 YoY percentage cannot be computed without external interpolation and is not fabricated here; September 2026 YoY (`3.72%` headline, `2.57%` core) is the latest verified YoY print.

**What this curve means for Laura (`INFERENCE`):**
1. **Safety pays ~4.3%–4.7% before fees right now**, versus `0.06%–0.73%` at year-end 2021 (`MARKET DATA`, FRED). The extra return expected from taking equity risk over short Treasuries (**equity risk premium**) is narrower than in the 2010s.
2. **Short Treasuries are still slightly below their 29 September peak** (`2y` down 15 bps from `4.89%` to `4.74%`), but **+127 bps higher than at the start of 2026** (`3.47%`), showing that even 2-year yields move materially within a single calendar year.
3. **Spot 2-year yield (`4.74%`) is a starting yield, not a multi-year constant assumption.** Because institutional CMAs project gradual Fed policy normalization toward ~3.2%–3.7% cash rates over the next decade, rolling 1–3 year Treasuries over 2028–2033 should be modeled conservatively around **~4.1% nominal** (below today's 4.74% spot 2-year rate), with 0–3 month bills around **~3.6%**.

---

## 3. Dated Primary Institutional Capital Market Assumptions (CMAs)

Three independent institutional sources directly inspected on 2 December 2026 provide the empirical baseline for forward nominal USD returns, volatilities, and correlations:

1. **J.P. Morgan Asset Management — *2027 Long-Term Capital Market Assumptions* (31st Annual Edition; data as of 30 September 2026; 10–15 year horizon, USD, passive index basis; PDF p. 68).**
2. **Vanguard Investment Strategy Group — *Vanguard Capital Markets Model (VCMM) Forecasts* (published 21 October 2026; 10,000 Monte Carlo simulations as of 30 September 2026; 10-year annualized geometric return ranges and median volatilities).**
3. **Horizon Actuarial Services — *Survey of Capital Market Assumptions: 2026 Edition* (August 2026; equal-weighted consensus across 43 investment advisors including J.P. Morgan, Vanguard, BlackRock, BNY Mellon, PIMCO, Research Affiliates, Mercer, Aon, Callan, and NEPC; effective dates mainly ~1 January 2026; Exhibits 17 & 20).**

*Corroborating institutional context (`INSTITUTIONAL CMA`):* **BNY Wealth** (*2026 Capital Market Assumptions: Endurance Under Pressure*, published 28 January 2026) reports a 10-year nominal expected return of **6.5%** for a hypothetical balanced portfolio (55% global equities/REITs, 30% fixed income, 15% hedge funds), **4.3%** for US aggregate bonds, **3.8%** for municipal bonds, and **10.5%** for private equity. **BlackRock Investment Institute (BII)**'s 2026 CMA framework explicitly models both 5-year and 10-year horizons under heightened macro/inflation volatility scenarios (while BII's exact proprietary matrix sits inside an interactive web tool, BlackRock is one of the 43 contributors averaged into Horizon's 2026 survey).

| Source (As-Of Date & Horizon) | Global Equity / Equity Building Blocks (Nominal USD) | Expected Equity Vol (SD) | US Short Treasury / Cash (Nominal USD) | Expected Short-Asset Vol (SD) | Expected US Inflation | Stock–Bond / Stock–Cash Correlation |
|---|---|---|---|---|---|---|
| **J.P. Morgan 2027 LTCMA** *(30 Sep 2026; 10–15 yr)* | `AC World Equity` (MSCI ACWI): **7.50% geom / 8.94% arith** *(~7.0% net after ~50 bps foreign dividend withholding)*; US LC `7.50%` geom; EAFE `7.70%`; EM `7.10%` | **17.88%** (`AC World`); `17.96%` US LC | `U.S. Cash`: **3.20% geom / 3.20% arith**; `U.S. Short Dur Govt/Credit`: **4.40% / 4.41%**; `U.S. Interm Treas`: **4.60% / 4.66%** | `0.68%` (Cash); `1.60%` (Short G/C); `3.44%` (Interm Treas) | **2.40% geom** (`2.42%` arith, `1.87%` SD) | `AC World` vs: Cash **+0.04**, Interm Treas **+0.01**, Short G/C **+0.23**, US Agg **+0.34** |
| **Vanguard VCMM** *(30 Sep 2026, pub. 21 Oct 2026; 10 yr)* | `U.S. equities`: **4.8%–6.8%** (mid **5.8%**); `Global ex-U.S.`: **5.0%–7.0%** (mid **6.0%**); *ACWI-weighted implied composite*: **~6.0% geom / 7.13% arith** *(see math below)* | `15.0%` (US); `19.1%` (ex-US); **15.7%–15.8%** *(implied ACWI composite)* | `U.S. cash` (3m Treas): **3.2%–4.2%** (mid **3.7%**); `U.S. short-term Treas` (1–5Y): **3.8%–4.8%** (mid **4.3%**) | `1.1%` (Cash); `1.7%` (1–5Y Treas) | **1.5%–2.5%** (mid **2.0%**, `1.7%` SD) | Not printed in public chart; VCMM models full joint regime dynamics |
| **Horizon 2026 Survey** *(Aug 2026, 43 advisors; 10 yr)* | `US LC`: **6.39% geom / 7.66% arith** (IQR 5.4%–7.0%); `Non-US Dev`: **6.84% / 8.37%**; `EM`: **7.01% / 9.45%**; *ACWI-weighted composite*: **6.81% geom / 8.02% arith** | `16.43%` (US LC); `18.02%` (Dev); `22.74%` (EM); **16.33%** *(composite)* | `US Treasuries (Cash Equivalents)`: **3.46% geom / 3.48% arith** (IQR 3.2%–3.7%); `US Corp Core`: **4.90% / 5.08%** | `1.56%` (Cash Equiv); `6.03%` (Corp Core) | **2.44% geom** (`2.45%` arith, `1.95%` SD) | `US LC` vs Cash Equiv **+0.02** (`Non-US Dev` **+0.01**); vs `US Corp Core` **+0.33** |

*Worked derivation of the ACWI-weighted composites (`MODEL ASSUMPTION` / `INFERENCE` from primary tables):*  
Using MSCI ACWI country weights as of 30 October 2026 (**64.63% United States / 35.37% Non-US**; split roughly `24.97%` Non-US Developed and `10.40%` Emerging Markets per factsheet region/country breakdown):
- **Vanguard VCMM Global Composite:** Converting midpoints (`5.80%` US at `15.0%` SD; `6.00%` ex-US at `19.1%` SD) to arithmetic means gives `6.85%` and `7.65%`. Weighted arithmetic mean = `0.6463 × 6.85% + 0.3537 × 7.65% =` **7.13%**. Using cross-region correlation $\rho = 0.81$ (from Horizon Exhibit 17 US LC / Non-US Dev) gives composite SD = **15.68%** and geometric return = **6.00%** (at $\rho = 0.85$, SD = **15.84%**, geometric = **5.97%**).
- **Horizon 2026 Global Composite:** Using Horizon's exact arithmetic means (`7.66%`, `8.37%`, `9.45%`), SDs (`16.43%`, `18.02%`, `22.74%`), and correlation matrix (`[1, 0.81, 0.68; 0.81, 1, 0.77; 0.68, 0.77, 1]`): weighted arithmetic mean = `0.6463×7.66% + 0.2497×8.37% + 0.1040×9.45% =` **8.02%**, composite SD = **16.33%**, and exact lognormal geometric mean = **6.81%**.

**Critical Horizon Caveat (`INFERENCE`):** Institutional CMAs cover **10–15 years** (or 20 years), whereas Laura's Gift Portfolio invests for only **3 years before the 2031 sponsor quote (2028–2030)** and **5 years to 2033**. Horizon Actuarial Exhibit 3 (p. 5) explicitly documents that the consensus of 29 advisors submitting both horizons expects **lower equity returns over 10 years than over 20 years** (`US LC` `6.39%` vs. `7.02%`; `Non-US Dev` `6.84%` vs. `7.11%`; `EM` `7.01%` vs. `7.50%`) because current US valuations are elevated. Over a 3-year window, starting valuations, current front-end yields (`4.32%–4.74%`), and short-horizon market variance matter far more than 20-year averages.

---

## 4. Separating Geometric Horizon Forecasts from Arithmetic One-Year Model Inputs

In plain English:
- The **geometric return** ($g$, or compound annual growth rate) is the steady annual growth rate that turns starting money into ending money over multiple years. If $100 grows by `+20%` in Year 1 (`$120`) and falls `−20%` in Year 2 (`$96`), the **arithmetic average** is `(+20% − 20%) / 2 = 0.00%`, but your money actually shrank to `$96`, a **geometric return of −2.02% per year** ($\sqrt{0.96} - 1$).
- The difference between arithmetic and geometric return is **volatility drag** (roughly $\frac{1}{2}\sigma^2$). Volatile assets suffer a larger drag: at `16.5%` annual volatility, volatility drag is roughly `0.5 × 0.165² = 1.36%` per year (exact lognormal wedge: `1.24%`).
- **Rule for modeling:** Published multi-year CMA headlines (like Vanguard's `4.8%–6.8%` or JPM's `7.50%` compound return) are **geometric** forecasts. A 1-year Monte Carlo step or a single-period portfolio weighted return **must use the arithmetic mean** ($\mu_A$), because $E[w R_e + (1-w) R_b] = w \mu_{A,e} + (1-w)\mu_{A,b}$ holds linearly for arithmetic returns, **never** for geometric returns.

### Exact Lognormal Conversion Equations

If 1-year gross returns $1 + R$ follow a lognormal distribution $\ln(1 + R) \sim \mathcal{N}(m, s^2)$ with target geometric median $g$ and simple-return standard deviation $\sigma_R$, the exact mathematical identities are:

$$m = \ln(1 + g), \qquad s = \sqrt{\ln\!\left(1 + \frac{\sigma_R^2}{(1 + \mu_A)^2}\right)}, \qquad 1 + g = \frac{1 + \mu_A}{\sqrt{1 + \left(\frac{\sigma_R}{1 + \mu_A}\right)^2}}$$

Solving the last identity for the exact arithmetic 1-year input $\mu_A$ given $(g, \sigma_R)$:

$$1 + \mu_A = \sqrt{\frac{(1+g)^2 + \sqrt{(1+g)^4 + 4(1+g)^2 \sigma_R^2}}{2}}$$

*(For comparison, Horizon Actuarial p. 11 uses the moment identity $1 + g = \sqrt{(1+\mu_A)^2 - \sigma_R^2}$, while the continuous-time approximation is $\mu_A \approx g + \tfrac{1}{2}\sigma_R^2$.)*

### Verification Against Primary CMA Disclosures (`INSTITUTIONAL CMA` / `MODEL ASSUMPTION`)

| Asset / Case | Target Geometric Return $g$ | Annual Simple SD $\sigma_R$ | Exact Lognormal Arithmetic $\mu_A$ | Reported CMA Arithmetic | Continuous Approx $g + \tfrac{1}{2}\sigma_R^2$ | Log-Drift $m$ | Log-Vol $s$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| JPM 2027 `AC World Equity` | **7.50%** | **17.88%** | **8.94%** | **8.94%** *(exact match!)* | 9.10% | 7.23% | 16.30% |
| JPM 2027 `U.S. Interm Treas` | **4.60%** | **3.44%** | **4.66%** | **4.66%** *(exact match!)* | 4.66% | 4.50% | 3.29% |
| JPM 2027 `U.S. Cash` | **3.20%** | **0.68%** | **3.20%** | **3.20%** *(exact match!)* | 3.20% | 3.15% | 0.66% |
| Horizon 2026 `US Equity - LC` | **6.39%** | **16.43%** | **7.62%** | **7.66%** *(p. 11 formula)* | 7.74% | 6.19% | 15.18% |
| **Laura Base Equity (Net USD)** | **6.50%** | **16.50%** | **7.74%** | *(model input)* | 7.86% | **6.30%** | **15.23%** |
| **Laura Base Short Treas (1–3Y)** | **4.10%** | **2.20%** | **4.12%** | *(model input)* | 4.12% | **4.02%** | **2.11%** |

### Two Critical Modeling Pitfalls for `03-modeling/`

1. **Checking the legacy `strategy_policy_2026_11_04.py` parameterization:** That script passed `equity_mean = 0.065` as an **arithmetic** 1-year input (`log_mu = ln((1 + 0.065)/(1 + p·c)) - 0.5·0.14²` with `p = 5%`, `c = -35%`). Because a 16%–17% total volatility produces ~1.3%–1.5% volatility drag, an arithmetic `6.5%` input corresponds to a **~5.0%–5.3% standalone geometric** return—more conservative than the 2026 CMA central range (`6.0%–7.0%` net geometric). In Final Report modeling, targeting a **6.50% geometric** Base equity assumption requires an **arithmetic 1-year mean of 7.74%**.
2. **Portfolio rebalancing / diversification bonus (`+29 bps/yr`):** For our Base 40/60 portfolio ($\rho = +0.10$):
   - Weighted arithmetic mean: $\mu_{A,p} = 0.40 \times 7.74\% + 0.60 \times 4.12\% = \mathbf{5.57\%}$.
   - Portfolio simple SD: $\sigma_p = \sqrt{(0.40 \times 16.5\%)^2 + (0.60 \times 2.2\%)^2 + 2(0.40)(0.60)(0.10)(16.5\%)(2.2\%)} = \mathbf{6.86\%}$.
   - Exact pre-fee 40/60 geometric return: **5.35%** (`5.19%` after `0.15%` annual drag), which is **+29 bps/year higher** than the naive weighted geometric average (`0.40 × 6.50% + 0.60 × 4.10% = 5.06%`) because annual rebalancing dampens equity volatility (`6.86%` portfolio SD vs. `0.40 × 16.5% = 6.60%` linear drag would have had far higher standalone variance tax).
3. **Crash-mixture mean preservation:** When modeling a discrete fat-tail crash regime with annual probability $p$ and shock multipliers $(1+c_e, 1+c_b)$ on top of ordinary lognormals, adjust the ordinary drift to $m_{\text{ord}} = \ln\!\bigl((1+\mu_A)/(1 + p\cdot c)\bigr) - \tfrac{1}{2}s_{\text{ord}}^2$ so the full mixture preserves the target arithmetic mean $\mu_A$.

---

## 5. Historical Global Equity (Net Total Return), Short Treasuries, Drawdowns & Paired Regimes

### 5.1 Global Equity Primary Record: MSCI ACWI Index (USD) Net Total Return

A **Net Total Return** index measures share-price changes plus dividends reinvested **after deducting foreign dividend withholding taxes** (the conservative return a cross-border investor actually keeps, rather than tax-free Gross returns).

- **Long-Run Official Track Record (`HISTORICAL EMPIRICAL`, MSCI ACWI Net Factsheets, 31 Mar 2015 & 30 Oct 2026):**
  - **Since Net Series Inception (29 Dec 2000 – 30 Oct 2026):** **7.31% annualized** (`10y: 12.39%`, `5y: 10.10%`, `3y: 22.30%`, `1y: 12.33%`, `YTD to 30 Oct 2026: +11.18%`).
  - **25 Full Calendar Years (2001–2025, computed directly from both official MSCI PDFs):**
    - Geometric mean: **7.12% / yr** | Arithmetic mean: **8.92% / yr**
    - Annual simple-return SD: **18.70%** (`log-return SD: 19.54%`)
    - Monthly-return annualized SD (as of 30 Oct 2026): **11.87% (3y)**, **14.85% (5y)**, **14.73% (10y)**.
  - **Gross vs. Net Withholding-Tax Drag:** Comparing MSCI's official Gross and Net factsheets as of 30 Oct 2026 shows Net lags Gross by **54 bps/yr over 10 years** (`12.39%` vs. `12.93%`), **50 bps/yr over 5 years** (`10.10%` vs. `10.60%`), **40 bps in 2022** (`−18.36%` vs. `−17.96%`), and **53 bps in 2025** (`+22.34%` vs. `+22.87%`). Always apply Net returns (or subtract ~50 bps from Gross CMAs like JPM's `7.50%`) when modeling global equity funds.
  - **Worst Historical Equity Drawdowns (MSCI ACWI Net USD):**
    - **Maximum peak-to-trough drawdown:** **−58.38%** (`31 Oct 2007` to `9 Mar 2009`).
    - **Worst calendar year:** **2008 (−42.19%)**; second-worst **2002 (−19.32%)**; third-worst **2022 (−18.36%)**.
    - **Worst consecutive 2-year crash:** **2001–2002 (−32.40% cumulative**: `−16.21%` then `−19.32%`).
    - **Worst rolling 3-year window (relevant to 2028–2030!):** **2006–2008 (−21.93% cumulative, −7.92%/yr)**, followed by **2007–2009 (−13.10%)** and **2001–2003 (−9.42%)**.
  - **Current Concentration & Valuation Exposure (30 Oct 2026):** MSCI ACWI (`2,413` stocks) holds **64.63% in the United States** (`5.08%` Japan, `3.23%` Taiwan, `3.12%` UK, `3.06%` Canada), **31.18% in Information Technology**, and **24.26% in its top 10 stocks** (`Apple 5.02%`, `NVIDIA 4.66%`, `Microsoft 3.65%`, `Amazon 2.31%`, `Alphabet A+C 2.92%`, `TSMC 1.78%`, `Broadcom 1.46%`, `Meta 1.34%`, `Tesla 1.13%`), at **20.82× trailing P/E**, **15.64× forward P/E**, and **1.61% dividend yield**. Buying a market-cap global index avoids Laura-specific single-sector concentration bets, yet it still leaves ~two-thirds US and ~one-third tech exposure.

### 5.2 Long-Run US & Global Benchmarks (`HISTORICAL EMPIRICAL`)

- **NYU Stern / Damodaran (1928–2025, 98 years, updated 5 Jan 2026):**
  - `S&P 500` (incl. dividends): **10.02% geom / 11.86% arith / 19.40% SD**
  - `3-month T-Bill`: **3.37% geom / 3.04% SD**
  - `10-year T-Bond`: **4.53% geom / 7.90% SD**
  - **Simultaneous Stock + 10Y Treasury Loss Years:** Out of 98 calendar years (1928–2025), stocks and 10-year Treasuries both lost money in **5 years**: `1931` (`−43.84% / −2.56%`), `1941` (`−12.77% / −2.02%`), `1969` (`−8.24% / −5.01%`), `2018` (`−4.23% / −0.02%`), and **2022 (`−18.04% / −17.83%`)**—the worst simultaneous loss on record.
- **UBS Global Investment Returns Yearbook 2026 (Dimson, Marsh & Staunton, 1900–2025, 126 years):** Across 35 markets and all 21 continuous-history countries since 1900, equities beat bonds and bills over the ultra-long run (e.g., $1 nominal in US equities grew to `$124,854` vs. `$284` in long bonds and `$69` in bills), but with substantial multi-year volatility that creates a wide geometric-vs-arithmetic spread and does **not** guarantee equity outperformance over a 3-to-5-year window.

### 5.3 Short-Treasury Realized Returns & Stock–Bond Correlation Regimes

In plain English: **correlation** (between `−1.0` and `+1.0`) measures whether two investments usually move in opposite directions (`negative`, meaning bonds rise when stocks crash) or in the same direction (`positive`, meaning both can fall together).

- **1–3 Year US Treasury ETFs (`VGSH` & `SHY`, `HISTORICAL EMPIRICAL`):**
  - **Vanguard `VGSH` (NAV, Summary Prospectus `sp3142.pdf`, 2015–2024):** `+0.51% (2015)`, `+0.79% (2016)`, `+0.38% (2017)`, `+1.48% (2018)`, `+3.52% (2019)`, `+3.12% (2020)`, `−0.64% (2021)`, **−3.86% (2022)**, `+4.29% (2023)`, `+4.02% (2024)`; lowest single quarter **−2.51% (Q1 2022)**; YTD to 30 Sep 2026 **+0.48%** (`Q3 2026: −0.18%`, `F3142.pdf`).
  - **iShares `SHY` (NAV, Fact Sheet 30 Sep 2026):** `−0.73% (2021)`, **−3.90% (2022)**, `+4.15% (2023)`, `+3.92% (2024)`, `+5.00% (2025)`; 3-year SD **1.59%**, effective duration **1.84 yrs**, 30-day SEC yield **4.53%**.
  - **Ultra-Short 0–3 Month T-Bills (`SGOV` & `VBIL`) & 0–1 Year (`SHV`):** `SGOV` NAV (`+0.02% 2021`, **+1.58% 2022**, `+5.13% 2023`, `+5.28% 2024`, `+4.24% 2025`; 3-yr SD **0.22%**, duration **0.11 yrs**, 30-day SEC yield **3.68%**); `VBIL` NAV (YTD to 30 Sep 2026 **+2.71%**, 1y **+3.74%**, duration **0.1 yrs**); `SHV` NAV (**+0.94% 2022**, 3-yr SD **0.25%**, duration **0.28 yrs**, 30-day SEC yield **3.76%**).
- **Why Stock–Bond Correlation Flips Sign (`HISTORICAL EMPIRICAL` & Academic Literature):**
  - **Macro mechanism:** **Campbell, Pflueger & Viceira (2020, *Journal of Political Economy*)** and **Brixton et al. (2023, AQR / *Journal of Portfolio Management*)** establish that stock–bond correlation is **negative** when growth/demand recessions dominate (central banks cut rates as earnings fall, lifting bond prices) and **positive** when inflation/supply shocks dominate (rising inflation erodes nominal bond cash flows and forces rate hikes that compress equity valuations simultaneously).
  - **Damodaran Regime Splits (1928–2025):**
    - `1970–1982` (stagflation): `corr(S&P, 10y Bond) = +0.14`, `corr(S&P, 3m Bill) = −0.05`
    - `1983–1999` (rate-sensitive disinflation): `corr(S&P, 10y Bond) = +0.51`, `corr(S&P, 3m Bill) = +0.04`
    - `2000–2021` (low-inflation demand shocks): `corr(S&P, 10y Bond) = −0.65`, `corr(S&P, 3m Bill) = −0.34`
    - `2022–2025` (inflation tightening shock, $n=4$ small sample): `corr(S&P, 10y Bond) = +0.88`, `corr(S&P, 3m Bill) = +0.99`.
  - **Global Stock vs. 1–3Y Short Treasury Realized Correlation (`VT` vs. `VGSH`, 2016–2024, $n=9$):** **+0.65** (`VGSH` annual SD **2.64%**), driven by 2022's joint selloff (**40% × −18.00% + 60% × −3.86% = −9.52%**) and 2023–2024's joint recovery. While 9 years is too short to treat `+0.65` as permanent, institutional CMAs explicitly anticipate non-negative correlations going forward (`JPM 2027`: `+0.01` Interm Treas, `+0.23` Short Govt/Credit, `+0.34` US Agg; `Horizon 2026`: `+0.33` Core Bonds).

### 5.4 Historical Paired Crisis & Rate-Shock Regimes (`HISTORICAL EMPIRICAL`)

| Historical Regime | Macro Driver | Global Equity (MSCI ACWI Net USD / Proxy) | Short US Treasury / Bill Return | Rate Shock (`DGS2` / `DGS3MO`, FRED) | Lesson for Laura's 2028–2033 Gift Portfolio |
|---|---|---|---|---|---|
| **1973–1974** *(Stagflation)* | Oil shock, high inflation, Fed hikes + recession | S&P 500 *(Damodaran)*: **−14.31%** (1973), **−25.90%** (1974) | 3m T-bill: **+7.04%** (1973), **+7.85%** (1974); 10y Bond `+3.66%` / `+1.99%` | High rising short rates | Short bills preserved nominal wealth via high starting carry, while real purchasing power still suffered (`INFERENCE`). |
| **1994** *(Surprise Fed Tightening)* | Fed doubled policy rate; long bonds fell hard | S&P 500 *(Damodaran)*: **+1.33%** | 3m T-bill: **+4.37%** *(10y T-Bond lost **−8.04%**)* | `DGS2`: `4.25% → 7.69%` (**+344 bps**); `DGS3MO`: `+261 bps` | Even a `+344 bps` 2-year spike left 3m T-bills firmly positive (`+4.37%`) when starting carry was `~3%–4%`. |
| **2000–2002** *(Multi-Year Bear)* | Dot-com bust + recession | MSCI ACWI Net: **−16.21%** (2001), **−19.32%** (2002); **−32.40%** 2-yr | 3m T-bill: `+6.00%` (2000), `+3.48%` (2001), `+1.64%` (2002) | `DGS2`: `6.24% (1999) → 1.61% (2002)` (**−463 bps**) | Multi-year equity grind before 2031 cuts the 2031 floor even with positive bond diversification. |
| **2008** *(Global Financial Crisis)* | Credit/liquidity collapse; deflationary panic | MSCI ACWI Net: **−42.19%** (max drawdown **−58.38%** Oct 07–Mar 09) | 3m T-bill **+1.40%**, 10y T-Bond **+20.10%** *(Damodaran)*; 1–3Y Treas ETFs ~`+6.5%` *(secondary check flagged)* | `DGS2`: `3.05% → 0.76%` (**−229 bps**) | Classic flight-to-quality: 60% short Treasuries cushioned 40% equities strongly, though 40/60 still fell ~13%. |
| **2018** *(Fed QT / Rate Hikes)* | Late-cycle tightening + Q4 growth scare | MSCI ACWI Net: **−9.41%** (`VT`: `−9.67%`) | `VGSH`: **+1.48%** *(10y Bond `−0.02%`)* | Rising front-end yields | Short Treasuries delivered modest positive buffer while long bonds stalled. |
| **2020 Q1 & Full Year** *(COVID Shock)* | Sudden shutdown + massive policy easing | `VT` **Q1 2020: −22.27%**; full-yr MSCI ACWI Net **+16.25%** | `VGSH` FY: **+3.12%** | `DGS2`: `1.58% → 0.13%` (**−145 bps**) | **Calendar returns hide point-in-time risk:** a Q1 crash landing on **1 Jan 2031** locks in depressed wealth before any rebound. |
| **2022 Q1 & Full Year** *(Inflation Hike)* | Sticky inflation + fastest Fed tightening in decades | MSCI ACWI Net: **−18.36%** (`VT`: `−18.00%`) | `VGSH`: **−3.86%** (`Q1: −2.51%`); `SHY`: **−3.90%**; `SGOV`: **+1.58%** | `DGS2`: `0.73% → 4.41%` (**+368 bps**) | **Simultaneous loss:** 40/60 (`VT`/`VGSH`) fell **−9.52%**; only 0–3M T-bills (`SGOV`) stayed positive. |
| **2026 YTD** *(Through Sep/Nov 2026)* | Fed hike to 3.75%–4.00%, sticky headline CPI | MSCI ACWI Net YTD (30 Oct): **+11.18%** (`VT` 30 Sep: `+12.83%`) | `VGSH` YTD (30 Sep): **+0.48%** (`Q3: −0.18%`); `VBIL`: **+2.71%** | `DGS2`: `3.47% → 4.74%` (**+127 bps** to 30 Nov) | Live reminder that 1–3Y Treasuries lagged T-bills by ~223 bps through 30 Sep as yields rose. |

**Carry-Cushion Arithmetic — Why Late 2026 Is Not January 2022 (`INFERENCE`):**  
In plain English, **duration** measures how much a bond fund's price drops when interest rates rise by 1 percentage point. A 1–3 year Treasury fund like `VGSH` or `SHY` has a duration of **~1.8 years**: if yields jump by `+1.00%`, its price drops roughly `−1.8%`, offset by the interest (**carry**) it earns over the year.
- **Start of 2022:** `DGS2` was only **0.73%**. When `DGS2` jumped **+368 bps** to `4.41%`, approximate price loss (`−1.8 × 3.68% = −6.6%`) swamped the ~0.7%–2.5% rolling carry, producing an actual **−3.86% (`VGSH`) / −3.90% (`SHY`)** annual loss.
- **Late 2026:** `DGS2` is **4.74%** (`SHY` 30-day SEC yield **4.53%**, effective duration **1.84 yrs**). It now takes roughly a **+245 bps** 1-year jump (`4.53% / 1.84`) just to push a 1–3 year Treasury ETF into negative 1-year total return. However, a **+300–400 bps** stagflation shock (`4.74% → 7.74%–8.74%`, matching 1994's `+344 bps` or 2022's `+368 bps`) would still deliver a **−1.0% to −5.5%** 1-year loss—confirming the IPS rule that *"These Treasury holdings can fluctuate in price; they are not interchangeable with cash."*

---

## 6. Fees, Transaction Costs & Representative ETFs (with Mandatory WInS Audit)

Under `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf` (p. 2), **all long-term portfolio modeling may use only stocks, ETFs, and government/Treasury bonds available on WInS** (plus cash).

### 6.1 Repo WInS Verification Audit

1. **VERIFIED on WInS in this repository (`04-portfolio/wins-instruments.md`, checked 29 Sep 2026):**
   - **2028–2031 Individual US Treasury Bonds (`T-BONDs`):** `2.750% 15-Feb-2028`, `5.500% 15-Aug-2028`, `5.250% 15-Nov-2028` (symbol quirk `15022028`), `5.250% 15-Feb-2029`, `6.125% 15-Aug-2029`, `6.250% 15-May-2030`, `5.375% 15-Feb-2031`. *(Note: no US T-bond in WInS matures between 15-Feb-2031 and 15-Feb-2036, confirming why 2031–2032 cash backing cannot assume an unverified 2-year 2031→2033 WInS T-bond!)*
   - **Target-maturity iShares iBonds ETFs:** `IBTM` (Dec 2032), `IBTO` (Dec 2033), `IBTP` (Dec 2034), `IBTQ` (Dec 2035), plus 2036–2048 US T-BONDs and UK/DE/FR/IT/NL sovereigns.
   - **Not held in final WInS portfolio (`04-portfolio/wins-verification-2026-11-18.md`):** Zero global-stock holdings were executed before the 6 November freeze; cash stood at **$86,039.21** reconstructed at freeze (`$85,781.79` post-21-Oct trades + `$257.42` Nov 2 fund distributions).
2. **NOT VERIFIED on WInS in this repository — EXPLICITLY FLAGGED FOR CONFIRMATION BEFORE FINAL REPORT USE:**
   - The repo files contain **no verified listing check** for broad global equity ETFs (`VT`, `ACWI`) or constant-maturity short Treasury / T-bill ETFs (`VGSH`, `SHY`, `VBIL`, `SGOV`, `SHV`). Until verified in WInS, treat the ETFs below strictly as **illustrative institutional fee and risk benchmarks**, **not** as confirmed WInS deliverables.

### 6.2 Representative Low-Cost ETF Benchmarks (Official Issuer Disclosures as of 30 Sep 2026)

| Ticker *(WInS Status)* | Fund Name & Benchmark Index | Expense Ratio | Effective / Avg Duration | 30-Day SEC Yield / Div Yield | Key Portfolio / Risk Attributes |
|---|---|---|---|---|---|
| **VT** *(FLAG: confirm WInS)* | Vanguard Total World Stock ETF (`FTSE Global All Cap`, >98% global cap, ~8,000 stocks, withholding-tax adj.) | **0.06%** (`sp3141.pdf`) | n/a (Equity) | ~1.60% div yield *(F3141)* | 3% turnover; broadest cap coverage incl. small caps; Q1 2020 worst qtr **−22.27%** |
| **ACWI** *(FLAG: confirm WInS)* | iShares MSCI ACWI ETF (`MSCI ACWI Net`, ~85% global cap, 2,196 holdings) | **0.32%** (`acwi-...pdf`) | n/a (Equity) | **1.18%** 30d SEC yield | 3y SD **11.65%**; 63.95% US, 33.07% IT; 10y NAV `12.48%` vs Net bench `12.37%` |
| **VGSH** *(FLAG: confirm WInS)* | Vanguard Short-Term Treasury ETF (`Bloomberg US Treasury 1–3Y`) | **0.03%** (`F3142.pdf`) | **1.8 yrs** (`2.0y` avg mat) | — | 92.6% turnover; 2022 NAV **−3.86%**, Q1 2022 **−2.51%**; YTD Sep 26 **+0.48%** |
| **SHY** *(FLAG: confirm WInS)* | iShares 1–3 Year Treasury Bond ETF (`ICE US Treasury 1–3Y`) | **0.15%** (`shy-...pdf`) | **1.84 yrs** (`1.95y` WAM) | **4.53%** | 3y SD **1.59%**; 2022 NAV **−3.90%**, 2025 **+5.00%** |
| **VBIL** *(FLAG: confirm WInS)* | Vanguard 0–3 Month Treasury Bill ETF (`Bloomberg US T-Bills 0–3M`) | **0.06%** (`FV042.pdf`) | **0.1 yrs** (`0.1y` avg mat) | — | Launched Feb 2025; YTD Sep 26 **+2.71%**, 1y **+3.74%**, 0% turnover |
| **SGOV** *(FLAG: confirm WInS)* | iShares 0–3 Month Treasury Bond ETF (`ICE 0–3M US Treasury`) | **0.09%** (`sgov-...pdf`) | **0.11 yrs** (`0.11y` WAM) | **3.68%** | 3y SD **0.22%**; 2022 NAV **+1.58%**, 2025 **+4.24%**; $112.3B net assets |
| **SHV** *(FLAG: confirm WInS)* | iShares 0–1 Year Treasury Bond ETF (`ICE Short US Treasury`) | **0.15%** (`shv-...pdf`) | **0.28 yrs** (`0.29y` WAM) | **3.76%** | 3y SD **0.25%**; 2022 NAV **+0.94%**, 2025 **+4.20%** |
| **2028–2031 US T-BONDs** *(VERIFIED)* | Individual US Treasury Bonds maturing Feb 2028 – Feb 2031 | **0.00%** ongoing | Maturing before 2031 | `~4.6%–4.8%` curve | Held to maturity removes 2031 bond price risk; interim coupons sit at 0% unless reinvested |

### 6.3 Fee & Execution Drag Calibration (`MODEL ASSUMPTION`)

- **Weighted ETF expense ratio (40/60 mix):** From **0.042%** (`0.40×0.06% [VT] + 0.60×0.03% [VGSH]`) up to **0.218%** (`0.40×0.32% [ACWI] + 0.60×0.15% [SHY]`).
- **Secondary-market spread + rebalancing + WInS commissions:** Under WInS rules (`$25/ETF trade`, `$10/bond trade`), building a 2-ETF 40/60 portfolio (`$50`), rebalancing twice in 2029–2030 (`$100`), and executing the 2031 cash lock (`$50`) costs **$200**, which is **0.20% total (`~0.04%/yr`)** on `$100,000` of Gift capital (or `0.25%` on `$80,000`), plus ~`0.03%–0.08%/yr` bid-ask/tracking drag.
- **Recommended Model Drag Parameters:** Keep **0.15%/yr** ongoing all-in fee/rebalancing drag and **0.10%** one-time execution cost at 2028 entry and 2031 lock (matching `strategy_policy_2026_11_04.py`), and bracket with **0.06%/yr** (ultra-low Vanguard ETFs) and **0.30%/yr** (higher-ER ETFs + wider spreads) sensitivities.

---

## 7. Usable Model Assumptions, Stress Scenarios & Cash Opportunity Cost

All tables below apply the **frozen 4 Nov IPS rules** to **$100,000 of genuinely available Gift capital on 1 January 2028** (after operating protection is covered). To scale to any verified surplus $G$, multiply dollar rows by $G / \$100{,}000$. All returns are **nominal USD**, with equity defined on a **Net Total Return** basis (pre-ETF fee; fees subtracted explicitly in the portfolio step).

### 7.1 Table 1 — Ready-to-Code Multi-Regime Parameter Matrix (`MODEL ASSUMPTION`)

| Regime Name | Eq Geom $g_e$ | Eq Arith $\mu_{A,e}$ | Eq Simple SD $\sigma_e$ | Eq Log $(m_e, s_e)$ | Short Asset Geom $g_b$ | Short Arith $\mu_{A,b}$ | Short SD $\sigma_b$ | Corr $\rho_{e,b}$ | 40/60 Pre-Fee Arith | 40/60 Pre-Fee Geom | **40/60 Net Geom (after 0.15%)** | 40/60 SD $\sigma_p$ |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Base (Cross-CMA Central, 1–3Y Treas)** | **6.50%** | **7.74%** | **16.5%** | `(6.30%, 15.23%)` | **4.10%** | **4.12%** | **2.2%** | **+0.10** | 5.57% | 5.35% | **5.19%** | **6.86%** |
| **Base — Ultra-Short T-Bill Variant (0–3M)** | 6.50% | 7.74% | 16.5% | `(6.30%, 15.23%)` | **3.60%** | **3.61%** | **1.1%** | **+0.02** | 5.26% | 5.05% | **4.89%** | **6.65%** |
| **Conservative / Lower-Return (VCMM Low)** | 5.00% | 6.41% | 17.5% | `(4.88%, 16.34%)` | 3.20% | 3.23% | 2.5% | **+0.20** | 4.50% | 4.24% | **4.08%** | **7.45%** |
| **Higher-Rate / Inflation-Shock Regime** | 5.50% | 7.06% | 18.5% | `(5.35%, 17.15%)` | **4.30%** | **4.36%** | **3.5%** | **+0.35** | 5.44% | 5.11% | **4.95%** | **8.37%** |
| **Zero Equity Risk Premium (Stress)** | 4.10% | 5.37% | 16.5% | `(4.02%, 15.56%)` | 4.10% | 4.12% | 2.2% | +0.10 | 4.62% | 4.40% | **4.24%** | 6.86% |
| **Optimistic / Historical-Pace** | 7.50% | 8.66% | 16.0% | `(7.23%, 14.65%)` | 4.60% | 4.62% | 2.0% | **−0.10** | 6.24% | 6.04% | **5.88%** | **6.39%** |

*Recommended fat-tail paired-crash overlay for `03-modeling/` Monte Carlo:* Lognormal returns understate crashes. Supplement the Base correlated lognormal engine with a **5%/year jump regime** in two variants that preserve the target arithmetic means above: (a) **Deflationary crash** (`−35%` equity / `+5%` short Treasuries, `2008`-style), and (b) **Rate-hike simultaneous loss** (`−25%` equity / `−4%` 1–3Y short Treasuries, `2022`-style, with ordinary SD `14.5%` / `1.8%` and $\rho = +0.10$). In a 200,000-path simulation test of the latter, 2031 p5 wealth falls modestly from `$97,182` to `$96,269` (`P(V31 < $100k)` rises from `8.5%` to `9.1%`), while capturing explicit left-tail co-movement.

### 7.2 Table 2 — Deterministic Paired Stress Scenarios (`per $100,000 Gift Capital on 1 Jan 2028`)

Every row assumes `0.10%` execution cost at 2028 entry and on the 75% 2031 cash lock (`0%` yield in 2031–2032), `0.15%/yr` fee drag on invested assets, and `6.5%` equity / `4.1%` short Treasury in non-stress years (`U31 = 0.25 × V31`; `MaxGift = Floor + max(U33 − U31, 0)`).

| Stress Path (Stress Applied to Indicated Year) | 2031 Wealth `V31` | 2031 Backed Cash Floor | Floor Change vs. Steady | 2031 Unpromised `U31` | 2033 Unpromised `U33` | 2033 Max Gift Ceiling | 2033 Retained Capital | Total 2033 Gift Assets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Base Steady** *(+6.5% eq, +4.1% ST all 5 yrs)* | $115,325 | **$86,407** | — | $28,831 | $31,727 | **$89,303** | $28,831 | $118,134 |
| **2030 Pre-Promise GFC Crash** *(2008: eq −42.19%, ST +6.50%)* | $95,526 | **$71,573** | **−$14,834** | $23,882 | $26,281 | $73,972 | $23,882 | $97,854 |
| **2030 Pre-Promise Rate-Hike Loss** *(2022: eq −18.36%, ST −3.86%)* | $99,166 | **$74,300** | **−$12,107** | $24,792 | $27,282 | $76,791 | $24,792 | $101,582 |
| **2030 Pre-Promise Severe Simultaneous** *(+300bp shock: eq −30.0%, ST −5.5%)* | $92,975 | **$69,662** | **−$16,745** | $23,244 | $25,579 | $71,997 | $23,244 | $95,241 |
| **2028–2030 Multi-Year Bear** *(2001–02 + mild 2030: −16.21%, −19.32%, −10%; ST +5%,+5%,+3%)* | $89,436 | **$67,010** | **−$19,397** | $22,359 | $24,605 | $69,256 | $22,359 | $91,615 |
| **2032 Post-Promise GFC Crash** *(2008 in yr 5: eq −42.19%, ST +6.50%)* | $115,325 | **$86,407** | **$0 *(held)*** | $28,831 | $26,281 | **$86,407** | **$26,281 *(−$2,550)*** | $112,687 |
| **2032 Post-Promise Rate-Hike Loss** *(2022 in yr 5: eq −18.36%, ST −3.86%)* | $115,325 | **$86,407** | **$0 *(held)*** | $28,831 | $27,282 | **$86,407** | **$27,282 *(−$1,549)*** | $113,689 |
| **2032 Post-Promise Severe Simultaneous** *(yr 5: eq −30.0%, ST −5.5%)* | $115,325 | **$86,407** | **$0 *(held)*** | $28,831 | $25,579 | **$86,407** | **$25,579 *(−$3,252)*** | $111,986 |

*Worked arithmetic check on the 2030 Simultaneous Rate-Hike row (`2022`-style):*  
Years 1–2 (`2028–2029`) steady return = `(0.40 × 6.50% + 0.60 × 4.10%) = +5.06%`, net of `0.15%` fee = `(1.0506)(0.9985) = 1.0490241`. After `$100` entry cost (`$99,900`), end-2029 balance = `$99,900 × 1.0490241² = $109,935.11`. Year 3 (`2030`) loss = `0.40 × (−18.36%) + 0.60 × (−3.86%) = −9.66%`; net of fee = `(1 − 0.0966)(0.9985) = 0.9020451`; `V31 = $109,935.11 × 0.9020451 = $99,166.43`. Then `Floor = 0.75 × $99,166.43 × 0.999 = $74,300.45`, and `U31 = 0.25 × $99,166.43 = $24,791.61`.

**Why this asymmetry matters (`INFERENCE`):**
- **Pre-announcement risk (`2030`) hits Laura's co-sponsor pitch directly:** a 2022-scale simultaneous loss trims the floor by **−$12,107** per $100,000 (`$74,300` vs `$86,407`); a severe `+300 bps` simultaneous shock cuts it by **−$16,745** (`$69,662`); a multi-year 2001–2002 bear cuts it by **−$19,397** (`$67,010`).
- **Post-announcement risk (`2032`) hits only the unpromised 25% buffer (`−$1,549` to `−$3,252`):** the backed cash floor stays **$86,407**, preserving sponsor credibility—**unless** an operating-reserve shortfall requires a top-up that exceeds `U33` (`~$25.6k–$27.3k`), in which case the operating-first rule reduces the building budget.

### 7.3 Table 3 — Opportunity Cost of Cash vs. Short Treasuries vs. 40/60 (`per $100,000 Gift Capital`)

All stochastic quantiles below are computed using exact closed-form 3-year lognormal distributions (`V31 = 100,000·(1−c)·exp(3 m_net ± 1.64485√3·s_p)`) and verified against 200,000-path bivariate Monte Carlo simulations.

| Strategy / Regime (2028–2030; 75% Cash Lock in 2031 at 0%) | Portfolio Net Geom $g_{\text{net}}$ | Portfolio SD $\sigma_p$ | 2031 Wealth `p5 / Median / p95` | 2031 Backed Floor `p5 / Median` | `P(V31 < $100k)` | Difference vs. `0% Cash` (Median Floor) | Difference vs. `1–3Y ST` (Median / p5 Floor) |
|---|---:|---:|---|---|---:|---:|---:|
| **100% Idle Cash (0%, no fee)** | 0.00% | 0.00% | $100,000 / $100,000 / $100,000 | **$75,000 / $75,000** | 0.0% | — | −$9,060 / −$4,150 |
| **100% 0–3M T-Bills (3.6%, 0.09% fee)** | 3.51% | 1.10% | $107,482 / $110,783 / $114,185 | **$80,531 / $83,004** | 0.0% | +$8,004 | −$1,056 / +$1,381 |
| **100% 1–3Y Short Treas (4.1%, 0.15% fee)** | 3.94% | 2.20% | $105,639 / $112,192 / $119,152 | **$79,150 / $84,060** | 0.1% | **+$9,060** | — |
| **40/60 Base (1–3Y ST, $\rho=+0.10$)** | **5.19%** | **6.86%** | $96,648 / **$116,277** / $139,893 | **$72,413 / $87,121** | **9.0%** | **+$12,121** | **+$3,061 / −$6,737** |
| **40/60 Base Ultra-Short (0–3M TB, $\rho=+0.02$)** | 4.89% | 6.65% | $96,331 / $115,295 / $137,992 | $72,176 / $86,385 | 9.6% | +$11,385 | +$2,325 / −$6,974 |
| **40/60 Conservative (5.0% eq / 3.2% ST)** | 4.08% | 7.45% | $91,968 / $112,639 / $137,956 | $68,907 / $84,395 | 16.7% | +$9,395 | +$335 / −$10,243 |
| **40/60 Higher-Rate/Infl (5.5% eq / 4.3% ST, $\rho=+0.35$)** | 4.95% | 8.37% | $92,148 / $115,489 / $144,743 | $69,042 / $86,530 | 14.7% | +$11,530 | +$2,470 / −$10,108 |
| **40/60 Zero ERP (4.1% eq / 4.1% ST)** | 4.24% | 6.86% | $93,896 / $113,156 / $136,366 | $70,352 / $84,782 | 13.8% | +$9,782 | +$722 / −$8,798 |
| **40/60 Optimistic (7.5% eq / 4.6% ST, $\rho=-0.10$)** | 5.88% | 6.39% | $99,925 / $118,593 / $140,749 | $74,869 / $88,856 | 5.1% | +$13,856 | +$4,796 / −$4,281 |

**Three Clear Opportunity-Cost Takeaways (`INFERENCE`):**
1. **Step 1 — Leaving 0% cash for short Treasuries does 75% of the heavy lifting:** Moving from `0%` cash (`$100,000`) to `100%` 1–3Y Treasuries (`$112,192`) captures **+$12,192** (`75%` of the total `+$16,277` median lift to 40/60) with only a **0.1%** chance of ending 2030 below `$100,000` (`p5 = $105,639`). Meanwhile, `$100,000` left in 0% cash loses **−6.24% to −6.98%** in real purchasing power by 2031 (`$93,763`–`$93,023`) and **−10.18% to −11.36%** by 2033 (`$89,822`–`$88,645`) under `2.17%` (5y breakeven) to `2.44%` (Horizon CPI) inflation.
2. **Step 2 — Adding 40% global stocks buys moderate upside at a bounded floor cost:** Moving from `100%` short Treasuries to the frozen `40/60` target raises median 2031 wealth by **+$4,085** (`+$3,061` median floor) and p95 wealth by **+$20,741** (`$139,893 vs. $119,152`), in exchange for lowering the p5 floor by **−$6,737** (`$72,413 vs. $79,150`; or **−$10,108** in the higher-rate `+0.35` correlation regime). Even in the **Zero Equity Risk Premium** case (`g_e = g_b = 4.10%`), 40/60 still beats 100% short Treasuries at the median (`+$964` wealth, `+$722` floor) because of the `+30 bps` rebalancing diversification bonus (`4.24%` vs `3.94%`), though at a `13.8%` chance of 2031 loss.
3. **2031–2032 0% Cash-Lock Conservatism Cost (disclosure only, no IPS change):** Backing the 75% lower-end pledge in 0% cash during 2031–2032 instead of earning a hypothetical `3.6%` T-bill yield forgoes **~$6,333** per $100,000 (`$86,407` vs `$92,740` on the deterministic Base path). Under our frozen IPS, that foregone yield is the explicit price of zero market-value and rollover-rate ambiguity on Laura's public commitment.

---

## 8. Decision Implications (Within Frozen Policy) & Monitoring Triggers

1. **Upgrade `03-modeling/` Gift Inputs:** Replace the uncalibrated `equity_mean = 0.065` arithmetic input and constant `3.0%` short rate in `strategy_policy_2026_11_04.py` with **Table 1's cross-CMA bivariate parameters** (`7.74%` arithmetic equity, `4.12%` arithmetic short Treasury, correlated draws across $\rho \in \{+0.10, +0.35, -0.10\}$, plus the paired crash overlay and joint operating-shortfall branch). Retain the `0%` equity (all-safe), `0%` idle cash, and `Zero ERP` benchmarks so evaluators see both the upside case and the honest downside tradeoffs.
2. **Frame Final Report Section 2 (Actual Holdings Gap) Quantitatively:** Because WInS ended with **$86,039.21** reconstructed cash and zero equities, explain transparently that **real-world** idle 0% cash costs ~`10%–12%` in forgone 3-year short-Treasury returns (`$112,192` vs `$100,000` per `$100k`) and ~`10%–11%` in 5-year purchasing power—while strictly excluding WInS gains/losses from Laura's 2027–2033 projections per the Final Report handout.
3. **WInS Vehicle Confirmation Action & Safe Sleeve Choice (No Policy Redesign):** Within the frozen IPS wording (*"short US Treasury bonds nearing repayment, funds holding those bonds, or cash"*):
   - **Action needed before naming specific ETFs as modeled holdings:** Verify WInS availability for `VT` / `ACWI` and `VGSH` / `SHY` / `VBIL` / `SGOV` / `SHV`. If unverified, model generic asset-class benchmarks or WInS-verified **2028–2031 US T-BONDs** (`0%` ER, `$10` trade cost, exact maturity before 2031, flagging coupon reinvestment/cash-drag).
   - **Tradeoff between 0–3M T-bills vs. 1–3Y Treasuries:** 0–3M T-bills avoid 2022-style mark-to-market drops (`+1.58%` in 2022 vs `−3.86%` for `VGSH`) at a modest `~30–50 bps/yr` lower Base expected return (`4.89%` vs `5.19%` on 40/60).
4. **Credible 2031 Co-Sponsor Range Communication:** Never state lognormal `p5/p95` bands as real-world guarantees. Pair simulated bands with **Table 2's deterministic stresses** (`−12% to −19%` lower 2031 floor if a 2022 or 2001–02 shock hits before 2031) and disclose the operating-repair override rule.
5. **Monitoring Dashboard for 2028–2033 (Final Report Section 3 Requirement):** Monitor annually (and ahead of the 2031 announcement):
   - **2-Year US Treasury Yield (`DGS2`) & Policy Path:** A `>+150 bps` 1-year jump signals short-Treasury price drag and higher reinvestment yields.
   - **US Headline/Core CPI & 5-Yr Breakevens (`T5YIE`):** Breakevens `>3.0%` or persistent CPI re-acceleration warn of **positive stock–bond correlation** (`+0.35` regime) and faster building-cost inflation.
   - **Trailing Stock–Bond Correlation:** Sustained `> +0.25` correlation weakens 40/60 diversification, favoring ultra-short T-bills or cash over 1–3Y notes at annual reviews.
   - **Global Equity Concentration & Valuations:** MSCI ACWI US weight (`64.63%`), IT weight (`31.18%`), and forward P/E (`15.64×`) indicate vulnerability to an AI capex slowdown.
   - **Operating-Ladder Cash & `iBonds` Proceeds:** Re-test `IBTO`/`IBTP`/`IBTQ` termination distributions and coupon cash annually before releasing or locking Gift capital.

---

## 9. Assumptions, Limits & Dated APA References

**Key Limitations:**
1. **Horizon mismatch:** Primary institutional CMAs model 10–15 years, whereas Laura's pre-announcement window is 3 years (2028–2030) and total Gift horizon is 5 years (2028–2033).
2. **Distributional tails:** Lognormal models understate clustered multi-year bear markets (2001–02) and simultaneous inflation-rate shocks (2022), motivating the deterministic stress table and jump overlay.
3. **Unverified WInS ETF availability:** Repo checks did not list `VT`, `ACWI`, `VGSH`, `SHY`, `VBIL`, `SGOV`, or `SHV`; they are benchmark examples only until verified on WInS.
4. **Data gaps & out-of-scope items:** FRED `CPIAUCSL`/`CPILFESL` lacks October 2025 to calculate October 2026 YoY; Taiwan local construction inflation and TWD/USD currency shifts affect real building purchasing power (discussed qualitatively; fixed nominal USD operating bills are unexposed); personal taxes are excluded per Final Report guidelines.

### References (APA Format, Verified Primary Sources)

- BlackRock Fund Advisors. (2026a, September 30). *iShares 0-3 Month Treasury Bond ETF (SGOV) fact sheet*. BlackRock. https://www.ishares.com/us/literature/fact-sheet/sgov-ishares-0-3-month-treasury-bond-etf-fund-fact-sheet-en-us.pdf
- BlackRock Fund Advisors. (2026b, September 30). *iShares 0–1 Year Treasury Bond ETF (SHV) fact sheet*. BlackRock. https://www.ishares.com/us/literature/fact-sheet/shv-ishares-0-1-year-treasury-bond-etf-fund-fact-sheet-en-us.pdf
- BlackRock Fund Advisors. (2026c, September 30). *iShares 1-3 Year Treasury Bond ETF (SHY) fact sheet*. BlackRock. https://www.ishares.com/us/literature/fact-sheet/shy-ishares-1-3-year-treasury-bond-etf-fund-fact-sheet-en-us.pdf
- BlackRock Fund Advisors. (2026d, September 30). *iShares MSCI ACWI ETF (ACWI) fact sheet*. BlackRock. https://www.ishares.com/us/literature/fact-sheet/acwi-ishares-msci-acwi-etf-fund-fact-sheet-en-us.pdf
- BNY Wealth. (2026, January 28). *2026 Capital Market Assumptions: Endurance under pressure*. The Bank of New York Mellon Corporation. https://www.bny.com/wealth/global/en/insights/2026-capital-market-assumptions.html
- Board of Governors of the Federal Reserve System. (2026, November 30 / December 2). *Selected interest rates (H.15), federal funds target range, CPI, and breakeven inflation series (DGS1MO, DGS3MO, DGS6MO, DGS1, DGS2, DGS3, DGS5, DGS7, DGS10, DGS20, DGS30, DFF, DFEDTARL, DFEDTARU, T5YIE, T10YIE, CPIAUCSL, CPILFESL)* [Data sets retrieved 2 December 2026]. Federal Reserve Bank of St. Louis (FRED). https://fred.stlouisfed.org/series/DGS2
- Brixton, A., Brooks, J., Hecht, P., Ilmanen, A., Maloney, T., & McQuinn, N. (2023). A changing stock–bond correlation: Drivers and implications. *The Journal of Portfolio Management*, *49*(4). https://www.aqr.com/Insights/Research/Journal-Article/A-Changing-Stock-Bond-Correlation
- Campbell, J. Y., Pflueger, C., & Viceira, L. M. (2020). Macroeconomic drivers of bond and equity risks. *Journal of Political Economy*, *128*(8), 3148–3185. https://doi.org/10.1086/707766
- Damodaran, A. (2026, January 5). *Historical returns on stocks, bonds and bills: 1928–2025*. New York University Stern School of Business. https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
- Dimson, E., Marsh, P., & Staunton, M. (2026). *UBS Global Investment Returns Yearbook 2026*. UBS Investment Bank & London Business School. https://www.ubs.com/global/en/investment-bank/insights-and-data/global-investment-returns-yearbook.html
- Horizon Actuarial Services, LLC. (2026, August). *Survey of Capital Market Assumptions: 2026 Edition*. https://www.horizonactuarial.com/_files/ugd/f76a4b_a73ade7e6ba748f192d531c974bbea2a.pdf
- J.P. Morgan Asset Management. (2026, September 30 data). *2027 Long-Term Capital Market Assumptions* (31st annual ed.). https://am.jpmorgan.com/content/dam/jpm-am-aem/global/en/insights/portfolio-insights/ltcma/noindex/ltcma-2027-report.pdf
- MSCI Inc. (2015, March 31). *MSCI ACWI (USD) index factsheet — Net returns (2001–2014)*. https://www.msci.com/documents/1296102/1636401/ACWI+factsheet/d5d4e6b0-3957-4938-a4aa-dbc956ae93af
- MSCI Inc. (2026a, October 30). *MSCI ACWI Index (USD) index factsheet — Gross returns*. https://www.msci.com/documents/10199/8d97d244-4685-4200-a24c-3e2942e3adeb
- MSCI Inc. (2026b, October 30). *MSCI ACWI Index (USD) index factsheet — Net returns*. https://www.msci.com/documents/10199/255599/msci-acwi-net.pdf
- The Vanguard Group, Inc. (2025, December). *Vanguard economic and market outlook for 2026*. https://corporate.vanguard.com/content/dam/corp/research/pdf/isg_vemo_2026.pdf
- The Vanguard Group, Inc. (2025, December 19; supplemented 2026, June 30). *Vanguard Short-Term Treasury ETF (VGSH) summary prospectus*. https://personal1.vanguard.com/pub/Pdf/sp3142.pdf
- The Vanguard Group, Inc. (2026, February 27). *Vanguard Total World Stock ETF (VT) summary prospectus*. https://personal1.vanguard.com/pub/Pdf/sp3141.pdf
- The Vanguard Group, Inc. (2026, April 28). *Vanguard 0-3 Month Treasury Bill ETF (VBIL) summary prospectus*. https://personal1.vanguard.com/pub/Pdf/spv042.pdf
- The Vanguard Group, Inc. (2026a, September 30). *Vanguard Total World Stock ETF (VT) fact sheet*. https://fund-docs.vanguard.com/F3141.pdf
- The Vanguard Group, Inc. (2026b, September 30). *Vanguard Short-Term Treasury ETF (VGSH) fact sheet*. https://fund-docs.vanguard.com/F3142.pdf
- The Vanguard Group, Inc. (2026c, September 30). *Vanguard 0-3 Month Treasury Bill ETF (VBIL) fact sheet*. https://fund-docs.vanguard.com/FV042.pdf
- The Vanguard Group, Inc. (2026, October 21). *Vanguard Capital Markets Model® forecasts* (simulations as of 30 September 2026). https://corporate.vanguard.com/content/corporatesite/us/en/corp/vemo/vemo-return-forecasts.html

**Internal Repository Authorities Cited:**  
`00-competition/RULE-AUTHORITY.md` · `00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf` · `00-competition/week-5-email-2026-10.md` · `05-deliverables/02-investment-policy-statement/submitted.md` · `04-portfolio/wins-instruments.md` · `04-portfolio/wins-verification-2026-11-18.md` · `01-research/market-context/us-treasury-par-yield-curve-2026.csv` · `03-modeling/src/strategy_policy_2026_11_04.py`.
