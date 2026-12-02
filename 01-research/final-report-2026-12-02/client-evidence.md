# Client & Co-Sponsor Communication Evidence — Taiwan Purchasing-Power, FX Sensitivity, and 2031 Disclosure Logic

**Date:** 2 December 2026  
**Research track:** Client and sponsor communication (`01-research/final-report-2026-12-02/research-plan.md`)  
**Governing authority:** Frozen submitted IPS (`05-deliverables/02-investment-policy-statement/submitted.md`, submitted 4 November 2026), archived client case (`00-competition/source-documents/2026_WGY_Gao Case Study-FINAL.pdf`), Final Report handout (`00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`), and `00-competition/RULE-AUTHORITY.md` (repo-only rules).

> **Scope & guardrails:** This memo delivers independent research and decision implications to guide Final Report integration. It contains **no** Final Report prose drafts, **no** sponsor-brochure copy, **no** trade recommendations, **no** claim of actual contact with Laura Gao, **no** legal/tax/accounting advice, and **no** facility cost estimate, construction budget, total funding gap, business plan, or separate contingency/endowment fund. Policy mechanics below trace verbatim to the reproducible normalized model (`03-modeling/src/strategy_policy_2026_11_04.py` and `03-modeling/output/strategy_policy_2026_11_04_run.txt`) so this track does not preempt or conflict with the parallel 2 December integrated dollar model.

### Plain-English Glossary (Terms Used in This Memo)

- **Forecast-today (unconditional) range:** A range estimated in late 2026/2027 for Laura's 2033 building gift before we know what markets will do between 2027 and 2031 (`MODEL ASSUMPTION` + `INFERENCE`).
- **Conditional-on-2031-observed-wealth range:** A tighter 2031–2033 range calculated on 1 January 2031 using the *actual* Gift Portfolio balance Laura owns on that day after verifying operating coverage (`POLICY CHOICE` + `INFERENCE`).
- **Both-bound coverage:** The modeled chance that Laura's *actual* 2033 building donation lands between the communicated lower dollar bound and upper dollar bound (`FACT` — required by case p. 3 and IPS ¶6).
- **Nominal vs. real purchasing power:** Nominal dollars count face currency (always $50,000 USD per year here); real purchasing power measures what those dollars can actually buy in goods, services, or Taiwan rent/construction once inflation and exchange rates move (`FACT` / `INFERENCE`).
- **Exchange-rate (FX) risk:** The chance that converting US dollars (USD) into New Taiwan dollars (TWD / NT$) yields fewer TWD per dollar if the Taiwan dollar strengthens (`OFFICIAL DATA` / `INFERENCE`).
- **Point mass at the floor:** The share of modeled paths where the unpromised 25% slice loses money or ends flat between 2031 and 2033, so optional extra giving equals $0 and the maximum gift ceiling sits exactly at the cash floor (`MODEL ASSUMPTION`).
- **Operating top-up waterfall:** The strict order for covering any operating shortfall discovered after the 2031 quote and before the 2033 gift is paid: unpromised Gift money pays first, and cash backing the building quote is reduced only if unpromised money runs out (`FACT` — IPS ¶6).

---

## Executive Decision Implications

1. **Publish two distinct ranges side by side, never one blurred number:** Present (a) the *forecast-today* dollar range (from the parallel 2 December integrated dollar model) so Laura and evaluators see realistic 2027–2033 dollar uncertainty now, and (b) the *fixed 2031 conditional update rule* that replaces today's wide forecast with a narrow, cash-backed sponsor quote once 2031 wealth is observed.
2. **Frame Laura's 2031 sponsor quote as a cash-backed conditional funding intention, never an unconditional guarantee:** Under philanthropic reporting norms (CASE Global Reporting Standards; AFP Donor Bill of Rights), a promise that can still be trimmed by a prior obligation is a *conditional intention*. Disclose upfront that the ten $50,000 USD operating bills (2033–2042) are ring-fenced first, separate the cash-backed **intended minimum** from **capped optional extras**, and state the exact shortfall-revision trigger before asking co-sponsors to commit.
3. **Define confidence strictly as both-bound coverage of the actual 2033 gift, and explicitly reject calling "75%" a confidence level:** Under the frozen IPS (¶5–¶6), 75% is a *policy split* between commitment and flexibility, not a probability. In the conditional 2031 model (`strategy_policy_2026_11_04.py`), setting the upper bound at the 90th-percentile ceiling covers **at least 90%** of modeled paths *only if* operating coverage holds and returns follow model assumptions; discretion can lower actual extras toward the floor, while an operating shortfall exceeding unpromised capital breaks the lower bound.
4. **Keep the 25% unpromised slice (40/60 mix) as both operating shock-absorber and operational flexibility:** Comparing 50%, 75%, 90%, and 100% cash-lock rules shows 75%/25% preserves a meaningful lead-donor anchor while leaving 25% unpromised to absorb moderate operating repairs before the building floor is touched — without creating an out-of-scope contingency fund or endowment. Disclose honestly that the 25% slice remains invested in 40% global stocks / 60% short Treasuries-or-cash and **can lose value** (dropping below initial 2031 value in 18.8% of modeled base paths).
5. **Keep all portfolio investments and commitments in USD, and manage Taiwan purchasing-power/FX exposure through disclosure and pre-2031/pre-2033 monitoring:** Repo competition rules (`00-competition/competition-brief.md` §4; `week-5-email-2026-10.md`; `2026_WGY_Final Report-FINAL.pdf` p. 2) restrict government bonds to US, UK, Germany, France, Italy, and the Netherlands (excluding Taiwan sovereign bonds) and prohibit FX derivatives. Because the ten $50,000 bills are fixed in nominal USD, USD matching eliminates currency risk on the hard liability. Updated late-2026 data (USD/TWD **32.94** on 27 Nov 2026 vs. **27.52–35.21** 20-year range; Taiwan 2026 CPI forecast **2.03%–2.07%** vs. US 10-year CPI **3.39%/yr**) show that FX/inflation cuts both ways, yet a 2020–2022-scale TWD surge plus Taiwan services inflation (~2.4%/yr) could still erode local real buying power by **~15%–20% over two years** (2031→2033) or **~28%–42% by 2042**. Quote strictly in nominal USD and state this local purchasing-power risk explicitly.

> **One-sentence takeaway:** *Laura earns co-sponsor trust by backing the bottom of her 2031 range with cash only after verifying operating support, labeling any extra giving as capped and optional, disclosing upfront when an operating shortfall would revise the quote, and keeping commitments in US dollars while honestly monitoring Taiwan purchasing power.*

---

## 1. Responsible Communication of the 2031 Range (Derived from Submitted IPS & Case)

### 1.1 Conditional-on-2031-Observed-Wealth vs. Forecast-Today

Why must the Final Report separate **what we can project today (2026/2027)** from **what Laura will quote in 2031**? Because they condition on completely different information sets (`FACT` — IPS ¶4–¶6; `MODEL ASSUMPTION` — `strategy_policy_2026_11_04.py`):

- **Forecast-today (unconditional from 1 Jan 2028 to 1 Jan 2033):** When writing the 2026 Final Report, nobody knows what stocks and short Treasuries will earn between 2028 and 2030, nor whether operating protection needs repair before 2031. So a forecast made today carries **two stacked layers of uncertainty**: (1) three pre-announcement years determining 2031 Gift wealth $G_{2031}$, *plus* (2) two post-announcement years (2031–2033) on the unpromised 25% slice.
- **Conditional-on-2031-observed-wealth (1 Jan 2031 to 1 Jan 2033):** On 1 Jan 2031, 2028–2030 market returns are already history. After rechecking operating coverage and deducting any needed repairs and costs, Laura observes her exact net Gift Portfolio balance $G_{2031}^{\text{net}}$. She immediately moves **75%** into 0%-yield USD cash (`POLICY CHOICE`), leaving only **25%** invested in the 40/60 mix for the final **two years** to 2033. All pre-2031 equity variance disappears from the quote.

Using the normalized policy model (`03-modeling/src/strategy_policy_2026_11_04.py`; **per 100 starting Gift units** — `MODEL ASSUMPTION`: base 6.5% equity arithmetic mean, 14% ordinary log-SD, 5%/yr `-35%` crash regime, 3.0% short rate, 0% cash lock yield, 0.15%/yr annual fee, 0.10% execution cost; **not** final dollar forecasts):

| Horizon & Basis (40% Global Stocks / 75% Cash Lock) | Observed / Projected 2031 Gift Wealth | 2033 Backed Cash Floor ($F$) | 2033 Max Gift Ceiling ($C$) | Range Width & What Remains Uncertain |
|---|---|---|---|---|
| **Forecast-today (from 1 Jan 2028 = 100 units)** | p5: **92.5** · med: **112.7** · p95: **135.1** | p5: **69.3** · med: **84.5** | p5: **71.2** · med: **87.1** · p95: **105.1** | p5–p95 span = **33.9 units** (105.1 − 71.2). Includes 3 yrs pre-2031 market risk + 2 yrs post-2031 upside risk. |
| **Conditional-on-2031-observed-wealth (observed $G_{2031}^{\text{net}} = 100$ units)** | **100.0** (known) | **74.925** ($100 \times 0.75 \times 0.999$) | Base q90: **80.299** · q95: **81.311**<br>Pess. q90: **79.168** · No-RP q90: **79.427** | `[Floor, q90]` base span = **5.374 units** (80.299 − 74.925). Only 2 yrs of return uncertainty on the 25% unpromised slice. |

**Closed-form 2031 dollar update rule (ready for Final Report integration with any verified 2031 Gift balance $G_{2031}^{\text{net}}$):**
1. Recheck operating reserve coverage first; deduct any required repair and execution costs to get verified net Gift wealth $G_{2031}^{\text{net}}$.
2. Allocate 75% to USD cash: $\text{Backed Floor } F_{2031} = 0.75 \times (1 - c) \times G_{2031}^{\text{net}}$ (where $c$ is execution drag, e.g., $0.001$ in the policy model).
3. Leave 25% unpromised: $U_{2031} = 0.25 \times G_{2031}^{\text{net}}$ in 40% global stocks / 60% short Treasuries-or-cash.
4. Set the conditional upper bound from simulated two-year gains on $U_{2031}$: $H_{2031} = F_{2031} + q_{\alpha}\!\big(\max(U_{2033} - U_{2031},\, 0)\big)$.  
*Concrete unit example (`strategy_policy_2026_11_04.py`):* $100 \times 0.75 \times (1 - 0.001) = \mathbf{74.925}$ backed floor; at the base 90th-percentile ceiling, upside is $80.299 - 74.925 = \mathbf{5.374}$ units, giving conditional quote **$[74.925,\, 80.299]$**.

### 1.2 Meaning of Both-Bound Coverage (and Why "75%" Is Not a Confidence Level)

Both the archived case (p. 3) and submitted IPS (¶6) require Laura to evaluate confidence that the **actual 2033 building gift $D_{2033}$ falls inside *both* ends of the communicated range**: $\Pr(L \le D_{2033} \le H)$. Focusing only on the lower end misses the two-sided definition:

- **Lower-bound failure ($D_{2033} < L$):** Reputationally asymmetric — overpromising costs co-sponsor confidence (case p. 3). Once $F_{2031}$ is moved into cash in 2031, 2031–2033 equity losses on the 25% unpromised slice **cannot** push $F_{2031}$ down. Under a *conditional 2031 quote* ($L = F_{2031}$), only an operating shortfall $S > U_{2033}$ (or unmodeled operational/custody/cost failure) breaches $L$. By contrast, under a *forecast-today* range, a 2028–2030 market crash or higher bond-purchase costs can also pull $F_{2031}$ below a pre-set $L_{\text{today}}$.
- **Upper-bound exceedance ($D_{2033} > H$):** Occurs if strong 2031–2033 markets push $U_{2033} - U_{2031}$ above $H - L$ **and** Laura chooses to donate more than $H$. Even though exceeding a minimum pleases sponsors in one sense, an uncalibrated upper bound makes project budgeting noisy.
- **Why conditional coverage is "at least" 90% under model assumptions (not calibrated real-world probability):** In `strategy_policy_2026_11_04.py`, if operating obligations remain covered, the actual gift satisfies $F_{2031} \le D_{2033} \le C_{2033}$ by rule. When $H$ is set at the conditional 90th percentile of the ceiling ($q_{90} = 80.299$ in base; `MODEL ASSUMPTION`), **90.00%** of simulated *ceilings* fall inside $[74.925, 80.299]$ (and **95.00%** inside $[74.925, 81.311]$). Because Laura is **not compelled** to donate the full ceiling when $U_{2033}$ grows (IPS ¶7), exercising flexibility can push $D_{2033}$ down into $[F_{2031}, q_{90}]$, so modeled conditional coverage of the *actual gift* is **at least 90%** *conditional on zero operating-floor breach and on the simulation's return assumptions*.
- **Explicit policy-vs.-confidence separation (IPS ¶5):** Putting **75%** in cash is a **policy choice** balancing commitment and flexibility; it does **not** mean 75% confidence. In fact, in `strategy_policy_2026_11_04.py`, the conditional model produces $\ge 90\%$ `[floor, q90]` coverage across base, pessimistic, and no-risk-premium cases despite the same 75% cash lock — proving the two numbers measure totally different things.

### 1.3 Optional Extras vs. Intended Minimum

The submitted IPS (¶7) establishes a strict two-tier gift structure (`FACT` — IPS ¶5, ¶7; `MODEL ASSUMPTION` — `strategy_policy_2026_11_04.py`):

- **Intended minimum (base gift):** $F_{2031} = 0.75(1 - c)G_{2031}^{\text{net}}$, backed dollar-for-dollar in 0%-yield cash (net of costs) in 2031, *"subject to operating coverage."*
- **Optional extras (discretionary ceiling):** Extra giving above $F_{2031}$ is strictly capped at **gains in the portion left unpromised in 2031**:
  $$\text{Extra}_{2033}^{\max} = \max(U_{2033} - U_{2031},\, 0), \qquad C_{2033} = F_{2031} + \max(U_{2033} - U_{2031},\, 0).$$
- **Three governing constraints on extras:**
  1. **Point mass at the floor:** Whenever $U_{2033} \le U_{2031}$, optional extra giving is **zero** (`Ceiling == Floor`). In `strategy_policy_2026_11_04.py`, that happens in **18.77%** of conditional paths under base assumptions, **26.82%** under no-risk-premium, and **38.49%** under pessimistic assumptions.
  2. **Discretionary, not automatic:** Even when $U_{2033} > U_{2031}$, paying any extra dollar requires passing fresh 2033 operating-funding and flexibility checks (IPS ¶7).
  3. **No raiding principal or operating reserve:** Gains in the operating reserve cannot be diverted into extra building gifts, and initial unpromised capital $U_{2031}$ is preserved as flexibility rather than spent on extras (`pre-submission-review.md`).
- **Worked arithmetic (from `strategy_policy_2026_11_04.py`):** Suppose verified 2031 Gift wealth $= 100$, so $F_{2031} = 74.925$ and $U_{2031} = 25$:
  - *Favorable 2031–2033 path ($U_{2033} = 28$):* Extra ceiling $= \max(28 - 25, 0) = \mathbf{3}$; total gift ceiling $= 74.925 + 3 = \mathbf{77.925}$; retained flexibility $= 25$.
  - *Unfavorable 2031–2033 path ($U_{2033} = 20$):* Extra ceiling $= \max(20 - 25, 0) = \mathbf{0}$; intended base stays **74.925**; retained flexibility absorbs the loss at **20**.

### 1.4 Revising a Quote After an Operating Shortfall

The ten $50,000 USD operating bills (2033–2042) always override the discretionary building budget; one dollar cannot back both bills and a building gift (`FACT` — IPS ¶2, ¶6, ¶7). If an operating shortfall $S > 0$ emerges **after** the 2031 announcement and **before** the 2033 building gift is paid, the IPS mandates a **two-step repair waterfall**:

1. **Absorb from unpromised capital first:** $U_{\text{used}} = \min(U, S)$, leaving $U' = U - U_{\text{used}}$. Whenever $S \le U$, the backed sponsor floor $F_{2031}$ remains 100% funded and **no downward revision of the quoted floor is needed** (though Laura's retained flexibility falls).
2. **Reduce the building budget only if unpromised capital is exhausted:** If $S > U$, then $F_{\text{used}} = \min(F_{2031}, S - U)$, revised floor $F' = F_{2031} - F_{\text{used}}$, and Laura must **promptly disclose the reduced range to co-sponsors**.

Worked arithmetic from `strategy_policy_2026_11_04.py` (starting with $F_{2031} = 74.925$ and stressed $U_{2033} = 20.0$ before repair):

| Operating Top-Up Needed ($S$) | Unpromised Used ($U_{\text{used}}$) | Floor Cash Used ($F_{\text{used}}$) | Remaining Floor ($F'$) | Remaining Unpromised ($U'$) | Revised Max Ceiling | Old Quote Shortfall | Communication Action |
|---:|---:|---:|---:|---:|---:|---:|---|
| **0.0** | 0.0 | 0.0 | **74.925** | 20.0 | 74.925 | **0.000** | None needed; quote intact. |
| **15.0** | 15.0 | 0.0 | **74.925** | 5.0 | 74.925 | **0.000** | Quote intact; note reduced flexibility & $0 extras internally. |
| **30.0** | 20.0 | 10.0 | **64.925** | 0.0 | 64.925 | **10.000** | **Mandatory downward quote revision**; prior floor & 90% coverage no longer hold. |

**Hard post-payment boundary (`FACT` — IPS ¶6; `05-deliverables/02-investment-policy-statement/pre-submission-review.md`):** Downward revision of the building budget applies **strictly before the 2033 gift is paid**. Once Laura transfers the facility contribution in 2033, it cannot be clawed back to cover later operating shocks; post-2033 operating protection relies entirely on the ring-fenced operating reserve, its cash cushions, and any retained unpromised assets.

### 1.5 Tradeoff with Retained Flexibility

Laura explicitly recognizes that committing every remaining dollar *"could limit her financial flexibility as the project develops"* (case p. 3), while sizing a separate contingency fund or endowment is out of scope (case p. 3; `submitted.md` ¶5). Comparing candidate 2031 cash-lock fractions in `strategy_policy_2026_11_04.py` (at 40% global stocks, base assumptions, per 100 starting 2028 units) shows why 75%/25% was selected (`POLICY CHOICE` + `MODEL ASSUMPTION`):

| 2031 Cash Lock / Unpromised Split | 2033 Backed Floor (p5 / med) | 2033 Max Gift Ceiling (p5 / med / p95) | 2033 Retained Median ($U$) | Pr(Retained < $U_{2031}$) | Strategic Assessment |
|---|---:|---:|---:|---:|---|
| **50% / 50%** | 46.2 / 56.3 | 49.1 / 61.4 / 77.1 | 55.8 | 18.8% | Maximum cushion, but weak lead-donor signal (~1/3 smaller backed floor). |
| **75% / 25% (IPS Policy)** | **69.3 / 84.5** | **71.2 / 87.1 / 105.1** | **27.9** | **18.8%** | **Adopted balance:** strong cash-backed floor + 25% first-loss buffer and local flexibility. |
| **90% / 10%** | 83.2 / 101.4 | 84.1 / 102.5 / 122.8 | 11.2 | 18.8% | Higher floor, but thin shock-absorber (~11 units) before operating repairs cut the quote. |
| **100% / 0%** | 92.4 / 112.6 | 92.4 / 112.6 / 134.9 | **0.0** | 0.0% | **Violates flexibility goal:** zero retained capital; *any* operating shortfall immediately cuts the quote. |

**Honest limitation (`FACT` — IPS ¶7):** Leaving 25% unpromised in 40/60 means **retained capital can lose value** — falling below initial $U_{2031}$ in **18.8%** of modeled base runs (**24.8%** at 60% equity, **30.8%** at 100% equity, **0.0%** at 0% equity). Hand check (`strategy_policy_2026_11_04.py`): if $U_{2031} = 25$ suffers one severe year of `-40%` stocks and `+3%` short Treasuries (0.15% annual drag), remaining capital falls to $25 \times (0.40 \times 0.60 + 0.60 \times 1.03) \times (1 - 0.0015) = \mathbf{21.42}$ units (`MODEL ASSUMPTION`). It is a working buffer, not a guaranteed floor.

### 1.6 Smaller Gift Under Stress (Four Stress Pathways)

| Stress Pathway | Mechanism & Timing | Verified Quantitative Evidence (`MODEL ASSUMPTION` / `OFFICIAL DATA`) | Impact on Co-Sponsor Credibility |
|---|---|---|---|
| **1. Pre-2031 equity market crash (2028–2030)** | Cuts $G_{2031}$ *before* cash lock; 2031 lock cannot restore lost capital. | Normalized 40/75 (`strategy_policy_2026_11_04.py`): steady `+6.5%` equity gives floor **84.79** (ceiling **87.24**). A `-40%` 2030 crash drops floor to **69.68** (ceiling **71.70**); `-30%` in 2028 & 2030 drops floor to **62.73** (ceiling **64.55**); zero equity return gives **78.61**. | **Quote stays honest:** Laura simply announces a smaller cash-backed range in 2031 (no broken promise). |
| **2. Post-2031 equity market crash (2031–2032)** | Hits only the 25% unpromised slice; 75% cash floor is untouched. | Normalized 40/75 (`crash2032-afterpromise`, `-40%` in 2032): floor holds at **84.79**, optional extra falls to **0** (ceiling **84.79** vs. 87.24 steady), retained falls from **28.29** to **25.27** (or below $U_{2031}$ if 2031 was weak). | **Zero floor breach:** actual gift lands cleanly at the announced lower end. |
| **3. Operating-funding stress (pre-2031 or 2031–2033)** | Higher Treasury costs shrink starting Gift surplus (2027–28), or post-2031 shortfall $> U$ eats floor cash. | Dated 4 Nov staged example (`operating_audit_2026_11_04_run.txt`): `+10%/+20%/+30%` higher 2027 clean bond prices cut starting Gift surplus from **$83,427** to **$62,887 / $42,376 / $21,864** (`+50%` infeasible). Post-2031 shortfall $S=30 > U=20$ cuts floor from **74.925** to **64.925**. | **Pre-2031:** shrinks 2031 quote before announcement. **2031–2033 ($S>U$):** *only* financial path forcing a downward quote revision. |
| **4. Taiwan FX / local inflation squeeze (2031–2033)** | TWD appreciation + local services/housing CPI shrink NT$ real facility purchasing power even if USD floor is 100% intact. | Over 2 yrs (2031→2033), a 5th-percentile TWD surge (`-11.2%`) + `2.5%/yr` Taiwan CPI cuts real NT$ buying power of 100 units of 0%-yield USD cash to **84.5 units (-15.5%)**; worst historical 2y surge (`-14.5%`) + `3.5%/yr` CPI cuts it to **79.8 units (-20.2%)** (Section 3). | **Purchasing-power gap, not nominal default:** mitigated only by quoting strictly in USD and keeping 25% flexibility. |

---

## 2. Authentic Arts/Residency Fundraising & Philanthropic Disclosure Equivalents

Why does Laura's structure — ring-fenced operating support first, a cash-backed lower bound, and explicit conditional disclosure — match real-world fundraising economics and nonprofit standards?

### 2.1 Lead-Donor Signaling & Co-Sponsor Trust (Peer-Reviewed Philanthropic Economics)

- **Threshold coordination & seed money — Andreoni (1998):** In public-good projects with fixed start-up thresholds (such as a residency facility), donors withhold gifts unless they believe total contributions will clear the viability threshold. Credible early lead capital ("seed money") shifts contributors out of a zero-giving coordination trap (`FACT` — theoretical model, *Journal of Political Economy*, 106(6), 1186–1213).
- **Experimental magnitude of seed money & conditions — List & Lucking-Reiley (2002):** In a randomized field experiment of 3,000 solicitations for a university capital campaign (*Journal of Political Economy*, 110(1), 215–233), raising announced seed money from **10% to 67%** of the campaign goal produced a **nearly sixfold increase** in total contributions (increasing both participation rate and average gift size), while adding an explicit refund guarantee if the threshold failed raised gifts by **20%** (`FACT` — empirical US campaign study). *Limit:* Direct-mail university donors in the United States do not translate numerically into co-sponsor elasticity for a Taiwanese creative residency; the transferable mechanism is that **credible backing and explicit downside rules mobilize co-sponsors**.
- **Sequential signaling & credibility cost — Vesterlund (2003):** Sequential fundraising allows an informed founder or lead donor to signal project quality to uncertain later co-sponsors (*Journal of Public Economics*, 87(3–4), 627–657). Because that signal works only when co-sponsors trust the founder's numbers, overpromising and cutting the lead gift later destroys the informational signal itself — directly confirming the reputational asymmetry stated in the case (p. 3).

### 2.2 Philanthropic Disclosure & Conditional-Commitment Standards *(Communication Benchmarks — Not Legal/Accounting Advice)*

- **Association of Fundraising Professionals (AFP) — *Donor Bill of Rights* (1993) & *Code of Ethical Standards* (rev. Dec 2023):** Articles I, IV, and X of the *Donor Bill of Rights* (`https://afpglobal.org/donor-bill-rights`) state that donors have the right to be informed of *"the way the organization intends to use donated resources, and of its capacity to use donations effectively,"* to be assured gifts go to intended purposes, and to receive *"prompt, truthful, and forthright answers"* (`FACT` — inspected directly 2 Dec 2026). The *Code of Ethical Standards* (`https://afpglobal.org/ethicsmain/code-ethical-standards`) likewise requires truthful, non-misleading solicitation materials.
- **CASE *Global Reporting Standards* (`https://www.case.org/case-insights/case-global-reporting-standards`):** Higher-education and institutional-advancement reporting rules explicitly separate **unconditional pledges** from **conditional pledges** (dependent on a future uncertain event/condition — excluded from counted campaign commitments until the condition is met or validated) and **intentions to give** (non-binding expressions of future giving plans; `FACT` — verified via CASE resource & guidance summary, 2 Dec 2026).  
  *Implication:* Laura should communicate her 2031 range as a **conditional funding intention** backed at the lower end by cash *conditional on maintaining operating-reserve coverage*, never as an irrevocable unconditional guarantee.
- **FASB ASU 2018-08 / ASC 958-605 (issued 21 June 2018):** US nonprofit revenue-recognition guidance classifies a contribution as **conditional** when an agreement contains both a measurable *barrier* and a *right of return/release*, and explicitly separates legally enforceable promises from non-binding *intentions to give* (`FACT` — official update summary verified 2 Dec 2026; direct `fasb.org` HTML fetch returned HTTP 403). Cited purely as communication precision so co-sponsors do not misread a conditional 2031 range as an unconditional capital commitment — **not** legal or accounting advice.

### 2.3 Arts-Residency Capital vs. Operating Precedents (Global & Taiwan)

- **Separating capital campaigns from operating reserves — Propel Nonprofits & Nonprofit Finance Fund (NFF):** Propel Nonprofits' *Operating Reserves With Nonprofit Policy Examples* (`https://propelnonprofits.org/resources/operating-reserves-with-nonprofit-policy-examples/`) defines an operating reserve as an unrestricted balance stabilizing operations against revenue loss or unexpected expenses, separate from capital/building reserves, and stresses having a clear replenishment plan (`FACT` — inspected directly 2 Dec 2026). NFF (`https://nff.org/`) similarly warns nonprofits undertaking facility builds not to let capital spending starve ongoing operations ("second-step" facility operating costs).
- **Established US residency precedent — MacDowell, Artist Communities Alliance (ACA), & Res Artis:** Established residencies separate facility bricks-and-mortar fundraising from recurring fellowship/operating support (`FACT` — `https://www.macdowell.org/giving`, `https://artistcommunities.org/`, `https://resartis.org/`). For example, MacDowell (`macdowell.org`) funds ongoing zero-fee fellowships through dedicated endowment/annual gifts and structured its 2010 *$13M Campaign for the Second Century* around both library construction and permanent fellowship endowment plus a $1M Kresge building-stewardship reserve.
- **Taiwan residency funding realities & local closure precedents:**
  - **Public grant mechanics (ARNT & NCAF):** Taiwan's Ministry of Culture (*Arts Residency Network Taiwan*, `https://artres.moc.gov.tw/zh/` and `https://www.moc.gov.tw/en/`) and the *National Culture and Arts Foundation* (NCAF / 國家文化藝術基金會, `https://www.ncafroc.org.tw/`) award competitive periodic Regular Grants (Visual Arts, Literature, International Cultural Exchange, etc.) and targeted Project Grants (`FACT` — verified 2 Dec 2026). Neither provides an unconditional 10-year private operating backstop — reinforcing both the case prohibition on relying on grants for the ten $50,000 bills and the strong credibility signal to Taiwanese co-sponsors when core operating expenses are already ring-fenced.
  - **Local site/continuity vulnerability:** Two prominent Taiwan artist residencies illustrate why operating resilience and physical flexibility matter alongside capital spending: **Bamboo Curtain Studio** (founded 1995 in Zhuwei/Tamsui) ended on-site residency operations at its 25th anniversary amid COVID-19 disruptions, municipal riverside redevelopment, and founder transition, preserving its records in the *Asia Art Archive* (`https://aaa.org.hk/en/collections/search/archive/bamboo-curtain-studio-archive`, 1993–2021 records); and **Taipei Artist Village** (Beiping East Road downtown site) closed physical operations in 2023 due to municipal urban-planning reallocation while Treasure Hill continued (`FACT` — verified via MOC/AAA search records, 2 Dec 2026). Leaving 25% of Laura's Gift Portfolio unpromised aligns with this real-world Taiwanese operating context without building an out-of-scope endowment.

---

## 3. Real Purchasing-Power & USD/TWD FX Sensitivity for a Taiwan Arts Residency

### 3.1 Verified Late-2026 Official Taiwan & US Macro Baseline

All figures below replace the stale September 2026 macro snapshot (`01-research/market-context/macro-snapshot-2026-09.md`, which showed ~31.0 TWD/USD and 1.67% Taiwan CPI):

| Indicator | Latest Primary Reading | Historical / Forecast Context | Official Source & Date |
|---|---|---|---|
| **USD/TWD spot rate** | **32.9400 TWD/USD** (27 Nov 2026)<br>Nov 23–27 range: **32.87–33.14** | FRED `DEXTAUS` through 23 Nov 2026 (**32.87**): 10y daily range **27.52–33.21** (med **30.61**); 20y daily **27.52–35.21** (med **30.74**); full 1983–2026 **24.51–40.60** (med **30.93**). | Federal Reserve Board H.10 (**30 Nov 2026**); FRED `DEXTAUS` |
| **Taiwan CPI & Housing/Rent** | Oct 2026 CPI **+2.33% YoY** (+0.06% MoM)<br>Core CPI **+2.23% YoY** | Jan–Oct 2026 avg YoY: headline **+1.98%**, commodities **+1.52%**, **services +2.41%**, housing **+2.14%**, rent **+1.79%**, PPI **+11.12%** (Oct PPI **+19.66%**). Oct 2026 index (2021=100): General **112.90** (~2.34%/yr), Housing **111.29** (~2.06%/yr), Rent **111.39** (~2.08%/yr). | DGBAS Price Indices (**5 Nov 2026** PDF & `cpi.ods`) |
| **Taiwan official CPI & GDP outlook** | DGBAS: **2.07%** (2026), **1.96%** (2027)<br>CBC: **2.03%** (2026), **1.83%** (2027) | DGBAS forecasts AI-led real GDP growth of **13.28%** (2026) and **6.51%** (2027). CBC Q3 board kept discount rate at **2.00%**, flagged sticky services inflation, and reiterated managed-float FX intervention only against disorderly volatility. | DGBAS (**27 Nov 2026**); CBC Q3 Decision (**17 Sep 2026**) & Minutes (**29 Oct 2026**) |
| **US CPI-U (`CPIAUCNS`)** | Oct 2026 level: **337.511** (1982–84=100) | Oct 2025 missing (federal appropriations lapse; Sep 2025→Sep 2026 **+3.74%**). Annualized US CPI ending Oct 2026: 2y **3.40%/yr** (+6.92% cum), 5y **4.06%/yr** (+22.03%), 10y **3.39%/yr** (+39.62%), 20y **2.60%/yr** (+67.25%). | BLS CPI Summary & FRED `CPIAUCNS` (Oct 2026) |

### 3.2 Historical Rolling USD→TWD Proceeds Shifts Across Laura's Horizons (FRED `DEXTAUS`, Monthly Averages)

Negative percent change means **stronger TWD** (a USD holder receives **fewer** TWD per US dollar converted in Taiwan):

| Horizon (Matching Case Timeline) | Sample (2006–2026) | Worst TWD Surge (Min) | 5th Percentile | Median | 95th Percentile | Largest TWD Drop (Max) | Longer 1996–2026 Min / p5 / Med / p95 / Max |
|---|---|---:|---:|---:|---:|---:|---|
| **2-Year** *(2031→2033 cash gap)* | `n = 227` | **-14.5%** *(09→11: 34.24→29.28)* | **-11.2%** | **0.0%** | **+11.0%** | **+15.7%** *(21→23: 27.92→32.30)* | -14.5% / -10.4% / +0.1% / +16.6% / +26.3% (`n=347`) |
| **6-Year** *(2027→2033 start)* | `n = 179` | **-17.2%** *(16→22: 33.43→27.67)* | **-11.9%** | **-0.5%** | **+8.2%** | **+15.2%** *(20→26: 28.54→32.87)* | -17.2% / -11.2% / -1.0% / +24.1% / +28.4% (`n=299`) |
| **15-Year** *(2027→2042 final bill)* | `n = 71` | **-15.9%** *(06→21: 33.19→27.92)* | **-15.5%** | **-2.8%** | **+9.7%** | **+11.7%** *(11→26: 28.84→32.22)* | -15.9% / -15.0% / -5.9% / +8.8% / +11.7% (`n=191`) |

### 3.3 Sensitivity Table A — Real Purchasing Power of Each Fixed $50,000 USD Operating Bill (2033 & 2042)

The case fixes each operating bill at nominal **$50,000 USD** from 2033 through 2042 (case p. 3). From 1 Jan 2027, the first bill arrives in **6 years** (1 Jan 2033) and the tenth bill arrives in **15 years** (1 Jan 2042). At the 27 Nov 2026 spot rate (**32.94**), $50,000 equals **NT$1,647,000** (`OFFICIAL DATA`).

**1. In real Jan 2027 US dollars** ($\text{Real USD} = \$50{,}000 / (1 + \pi_{\text{US}})^T$):
- **2.00%/yr** *(Fed benchmark)*: 2033 = **$44,399 (-11.2%)** · 2042 = **$37,151 (-25.7%)**
- **2.60%/yr** *(20-yr US CPI avg)*: 2033 = **$42,863 (-14.3%)** · 2042 = **$34,022 (-32.0%)**
- **3.39%/yr** *(10-yr US CPI avg)*: 2033 = **$40,935 (-18.1%)** · 2042 = **$30,324 (-39.4%)**
- **4.06%/yr** *(5-yr US CPI avg)*: 2033 = **$39,379 (-21.2%)** · 2042 = **$27,524 (-45.0%)**

**2. In real Jan 2027 New Taiwan dollars** ($\text{Real NT\$} = (\$50{,}000 \times \text{FX}) / (1 + \pi_{\text{TW}})^T$, vs. Nov 2026 baseline **NT$1,647,000**):

| Future USD/TWD Scenario *(vs. 32.94 Spot)* | Taiwan CPI 1.5%/yr *(2033 / 2042)* | Taiwan CPI 2.0%/yr *(CBC/DGBAS Central)* | Taiwan CPI 2.5%/yr *(2021–26 Services)* | Taiwan CPI 3.5%/yr *(Adverse Cost Stress)* |
|---|---|---|---|---|
| **Strong TWD: 27.52** *(-16.5%; 20y low)* | NT$1,258,410 **(-23.6%)** / NT$1,100,596 **(-33.2%)** | NT$1,221,849 **(-25.8%)** / NT$1,022,388 **(-37.9%)** | NT$1,186,520 **(-28.0%)** / NT$950,081 **(-42.3%)** | NT$1,119,377 **(-32.0%)** / NT$821,321 **(-50.1%)** |
| **20-yr Median: 30.74** *(-6.7%)* | NT$1,405,651 **(-14.7%)** / NT$1,229,372 **(-25.4%)** | NT$1,364,812 **(-17.1%)** / NT$1,142,014 **(-30.7%)** | NT$1,325,350 **(-19.5%)** / NT$1,061,246 **(-35.6%)** | NT$1,250,350 **(-24.1%)** / NT$917,421 **(-44.3%)** |
| **Nov 2026 Spot: 32.94** *(0.0%)* | NT$1,506,251 **(-8.5%)** / NT$1,317,355 **(-20.0%)** | NT$1,462,489 **(-11.2%)** / NT$1,223,745 **(-25.7%)** | NT$1,420,203 **(-13.8%)** / NT$1,137,197 **(-31.0%)** | NT$1,339,836 **(-18.6%)** / NT$983,079 **(-40.3%)** |
| **Weak TWD: 35.21** *(+6.9%; 20y high)* | NT$1,610,052 **(-2.2%)** / NT$1,408,139 **(-14.5%)** | NT$1,563,274 **(-5.1%)** / NT$1,308,077 **(-20.6%)** | NT$1,518,074 **(-7.8%)** / NT$1,215,565 **(-26.2%)** | NT$1,432,168 **(-13.0%)** / NT$1,050,826 **(-36.2%)** |

*Worked example:* At **27.52** TWD/USD and **2.5%/yr** Taiwan CPI in 2042 (15 years): $(\$50{,}000 \times 27.52) / 1.025^{15} = 1{,}376{,}000 / 1.44830 = \mathbf{NT\$950{,}081}$, a **-42.3%** real NT$ drop from NT$1,647,000 (`MODEL ASSUMPTION` built on `OFFICIAL DATA`).

### 3.4 Sensitivity Table B — Two-Year (2031→2033) Real Erosion of 0%-Yield USD Cash Floor

Under the IPS, 75% of 2031 Gift assets sit in **0%-yield USD cash** for two years before the 2033 facility gift (choosing certainty over rollover-rate risk, at the cost of forgone interest and inflation; `strategy-2026-11-04.md`). Per **100 units** of nominal USD backed in 2031 (`MODEL ASSUMPTION` built on `OFFICIAL DATA`):

- **In real US dollars** ($100 / (1 + \pi_{\text{US}})^2$): 2.00%/yr → **96.12 (-3.9%)** · 2.60%/yr → **95.00 (-5.0%)** · 3.39%/yr → **93.55 (-6.5%)** · 4.06%/yr → **92.35 (-7.7%)**.
- **In real Taiwan purchasing power** ($100 \times (1 + \Delta\text{FX}_{2\text{y}}) / (1 + \pi_{\text{TW}})^2$, indexed to 100 in 2031):

| Historical 2-Yr USD→TWD Move (FRED 2006–26) | Taiwan CPI 2.0%/yr | Taiwan CPI 2.5%/yr | Taiwan CPI 3.5%/yr |
|---|---:|---:|---:|
| **Worst 2y TWD surge (-14.5%, 2009–11)** | **82.2 (-17.8%)** | **81.4 (-18.6%)** | **79.8 (-20.2%)** |
| **5th pct 2y TWD surge (-11.2%)** | **85.4 (-14.6%)** | **84.5 (-15.5%)** | **82.9 (-17.1%)** |
| **Median 2y FX move (0.0%)** | **96.1 (-3.9%)** | **95.2 (-4.8%)** | **93.4 (-6.6%)** |
| **95th pct 2y TWD drop (+11.0%)** | **106.7 (+6.7%)** | **105.7 (+5.7%)** | **103.6 (+3.6%)** |
| **Max 2y TWD drop (+15.7%, 2021–23)** | **111.2 (+11.2%)** | **110.1 (+10.1%)** | **108.0 (+8.0%)** |

*Worked example:* At the 5th-percentile 2-year TWD appreciation (`-11.2%`) and `2.5%/yr` Taiwan inflation: $100 \times (1 - 0.112) / 1.025^2 = 88.8 / 1.050625 = \mathbf{84.5}$ (**-15.5%** real Taiwan buying power in two years).

### 3.5 Strategic Decision Implication for FX and Purchasing Power

1. **Do NOT convert the operating reserve or 2031 cash floor into TWD or non-USD assets:** Operating obligations are fixed in USD, Taiwan bonds are excluded from the permitted WInS sovereign list (`00-competition/competition-brief.md` §4), and FX derivatives are banned (`2026_WGY_Final Report-FINAL.pdf` p. 2). Holding USD matches the stated liability exactly.
2. **Explain the two-sided Taiwan effect honestly:** Because US inflation (**3.39%–4.06%/yr** over 5–10 years) has exceeded Taiwan inflation (**~2.0%–2.3%/yr**) and TWD sits near the weak end of its 20-year range (**32.94** vs. **30.74** median), fixed USD cash can hold up better in Taiwan than in the US — **unless** Taiwan's AI-export surplus or Fed/CBC rate shifts push TWD back toward **27.52** (`-16.5%`), compounding local services inflation.
3. **Preserve adaptability outside the portfolio:** Any local Taiwanese operating costs rising faster than $50,000 USD/yr may legitimately be met from outside grants, program fees, or co-sponsors (case p. 3), while Laura's 25% unpromised slice provides local adaptability for 2033 facility pricing.

---

## 4. Concise Disclosure Logic & Monitoring Protocol

### 4.1 Co-Sponsor Disclosure Blueprint *(Modular Logic — Not Draft Final Report Prose)*

| Disclosure Element | IPS / Case Anchor | Required Content & Rule | Overclaim to Avoid |
|---|---|---|---|
| **1. Ring-fenced operating commitment** | Case p. 3; IPS ¶2–¶3 | State explicitly that $50,000/yr × 10 yrs (2033–2042) is funded separately from portfolio cash/Treasuries, never from co-sponsor money, grants, or building budget. | Never mix operating reserve assets into the quoted facility number. |
| **2. Conditional funding intention framing** | Case p. 3; IPS ¶5–¶7; CASE/AFP | Label Laura's 2031 range a **conditional funding intention**, backed at the lower end by cash after a 2031 operating check — not an irrevocable binding guarantee. | Never call the range a "guaranteed" or "unconditional" pledge. |
| **3. Two-part range anatomy** | IPS ¶5, ¶7 | Separate **cash-backed intended base gift** ($0.75(1-c)G_{2031}^{\text{net}}$) from **capped optional extras** ($\le \max(U_{2033}-U_{2031}, 0)$ from gains only on the 25% unpromised slice). | Never imply the upper bound is promised or that 25% principal will be spent down to chase extras. |
| **4. Both-bound confidence & assumptions** | Case p. 3; IPS ¶5–¶6 | Give modeled probability that the *actual gift* lands inside `[L, H]` alongside key assumptions (return/crash/fee inputs, 0% lock cash yield). State that 75% is a policy split, not a confidence level. | Never cite 75% as confidence; never call simulated coverage a real-world certainty. |
| **5. Operating-priority revision rule** | IPS ¶6–¶7; `pre-submission-review.md` | Disclose upfront that pre-payment operating shortfalls consume unpromised assets first and cut the building budget *only if* unpromised money runs out — triggering an immediate sponsor update. No post-payment clawback. | Never imply co-sponsors are immune to pre-2033 operating shocks or that paid gifts can be reclaimed. |
| **6. Nominal USD & Taiwan purchasing power** | Case p. 3; IPS ¶3; Fed/DGBAS/CBC | State all dollar figures explicitly in **nominal US dollars**, noting that actual NT$ construction/operating purchasing power in Taiwan varies with USD/TWD and local inflation. | Never promise inflation-adjusted or TWD-hedged purchasing power. |

### 4.2 Phase-by-Phase Monitoring & Trigger Matrix (2027–2042)

| Phase | Indicators Monitored | Trigger Condition | Mandatory Portfolio Action (Frozen IPS) | Co-Sponsor Communication Action |
|---|---|---|---|---|
| **2027–2028** *(Staging)* | Actual 2027/2028 contributions received; Treasury clean prices; fund expense/termination terms. | Higher bond prices or fund haircuts raise operating funding cost. | Complete/repair operating ladder first from 2028 $150k; put **only verified surplus** into 40/60 Gift Portfolio. | No public sponsor range yet; internal readiness only. |
| **2028–2030** *(Annual Review)* | Operating coverage schedule; Gift stock/short-Treasury weights; USD/TWD & Taiwan CPI. | Operating shortfall or equity/bond drift away from 40/60 target. | **Repair operating shortfall first**; rebalance remaining Gift Portfolio back to 40/60. | Update internal *forecast-today* range only if requested; no formal sponsor quote before 2031. |
| **Jan 2031** *(Sponsor Quote Gate)* | Full operating recheck; transaction cost $c$; observed net Gift wealth $G_{2031}^{\text{net}}$; local Taiwan CPI/FX. | Verified surplus $G_{2031}^{\text{net}} > 0$ after operating repair. | Lock **$75\%$ into 0%-yield USD cash** ($F_{2031} = 0.75(1-c)G_{2031}^{\text{net}}$); keep $25\%$ ($U_{2031}$) in 40/60. | **Issue conditional 2031 range** $[F_{2031}, H_{2031}]$ using Section 4.1 disclosures + FX/inflation caveat. |
| **2031–2032** *(Post-Quote Watch)* | Operating reserve coverage; market value $U_t$; USD/TWD & local project quotes. | **Trigger A:** $0 < S_t \le U_t$.<br>**Trigger B:** $S_t > U_t$. | **A:** Drain $U_t$ first ($F_{2031}$ safe).<br>**B:** Exhaust $U_t$, then cut $F_{2031}$ by $S_t - U_t$. | **A:** Keep quote intact (optional extras likely $0).<br>**B:** **Notify co-sponsors promptly with lowered range.** |
| **Jan 2033** *(Execution Gate)* | Operating coverage check; $U_{2033}$ value vs. $U_{2031}$; local Taiwan cost/FX conditions. | Fresh check passes & gift decision reached. | **Strict order:** (1) ring-fence operating reserve, (2) pay first $50,000 bill, (3) pay $F_{2033} +$ optional extra $\le \max(U_{2033}-U_{2031}, 0)$. | Announce final 2033 contribution; once transferred, gift is final (no clawback). |
| **2034–2042** *(Decumulation)* | Remaining reserve cash flows before each Jan 1 $50,000 bill; fund termination proceeds. | Upcoming bill nears due date or reserve weakens. | Keep near-term bills in cash; hold matched bonds to maturity; never add equity risk to reserve; use retained capital if needed. | No facility-quote adjustments apply; outside operating revenue covers local inflation above $50,000/yr. |

---

## 5. Key Assumptions, Uncertainties & Research Limits

1. **Historical distributions are not forecasts:** The 1983–2026 and 2006–2026 FRED `DEXTAUS` ranges and 5–20 year BLS/DGBAS CPI averages document past volatility, not calibrated probabilities for 2027–2042.
2. **US CPI-U October 2025 gap:** Per BLS, October 2025 US CPI survey data were not collected due to a lapse in federal appropriations; standard 12-month October 2026 percent change is unpublished, so September 2025→September 2026 (`+3.74%`) and 2-, 5-, 10-, and 20-year endpoints to October 2026 (`CPIAUCNS = 337.511`) were used instead.
3. **Automated web-access limits transparently noted:** Direct scripted requests to `bls.gov`, `fasb.org`, and `journals.uchicago.edu` returned HTTP 403, and `aaa.org.hk` returned HTTP 202 (JS-rendered). All cited figures were verified via official/authoritative secondary primary mirrors (`fred.stlouisfed.org` FRED CSVs for `CPIAUCNS` and `DEXTAUS`; `ideas.repec.org` for Andreoni 1998, List & Lucking-Reiley 2002, and Vesterlund 2003; direct HTTP 200 inspection of `federalreserve.gov`, `eng.stat.gov.tw`, `ws.dgbas.gov.tw`, `cbc.gov.tw`, `afpglobal.org`, `case.org`, `propelnonprofits.org`, `macdowell.org`, `ncafroc.org.tw`, `moc.gov.tw`, `artres.moc.gov.tw`, `artistcommunities.org`, `resartis.org`, `nff.org`) plus verified search summaries (`web_search`) where pages were access-restricted.
4. **Broad CPI vs. site-specific residency costs:** DGBAS CPI, housing (`111.29`), and residential rent (`111.39`) reflect economy-wide urban Taiwan baskets, not site-specific Taipei or rural renovation, lease, or construction bids (which are explicitly out of scope per Final Report handout p. 4).
5. **Normalized model assumptions (`strategy_policy_2026_11_04.py`):** Per-100-unit figures assume i.i.d. lognormal + rare-crash equity returns, constant short rates, 0% yield on 2031–2033 floor cash, 0.15%/yr fee drag, and 0.10% execution cost. Exact dollar projections must come from the parallel 2 December integrated dollar model.
6. **Non-transferability of empirical elasticities & non-advisory scope:** List & Lucking-Reiley's (2002) seed-money elasticity comes from a US university direct-mail experiment and does not quantify how Taiwanese co-sponsors respond to Laura's range. AFP, CASE, and FASB ASC 958-605 citations establish ethical/reporting communication benchmarks only — **not** legal, regulatory, or accounting advice.

---

## 6. Sources (Verified Direct URLs, Accessed 2 December 2026)

### Competition & Internal Strategy Authorities *(Repo-Only for Competition Rules)*
- Wharton Global Youth Program. (2026). *2026 WGY Gao Case Study* (`00-competition/source-documents/2026_WGY_Gao Case Study-FINAL.pdf`).
- Wharton Global Youth Program. (2026). *2026 WGY Final Report Requirements* (`00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`).
- Komodos Team / Repository Governance. (2026). `00-competition/RULE-AUTHORITY.md`; `00-competition/competition-brief.md` (§4); `00-competition/week-4-email-2026-10.md`; `00-competition/week-5-email-2026-10.md`.
- Komodos Team. (2026, November 4). *Submitted Investment Policy Statement* (`05-deliverables/02-investment-policy-statement/submitted.md`); *Pre-Submission Review* (`pre-submission-review.md`); *Strategy Decision* (`02-strategy/strategy-2026-11-04.md`).
- Komodos Quantitative Modeling. (2026, November 4). `03-modeling/src/strategy_policy_2026_11_04.py` & `03-modeling/output/strategy_policy_2026_11_04_run.txt`; `03-modeling/output/operating_audit_2026_11_04_run.txt`.

### Primary Official Macro, FX & Inflation Sources
- Board of Governors of the Federal Reserve System. (2026, November 30). *Foreign Exchange Rates — H.10 (Taiwan Dollar spot through Nov. 27, 2026)*. https://www.federalreserve.gov/releases/h10/current/
- Federal Reserve Bank of St. Louis (FRED) / Board of Governors H.10. (2026, November 23 obs.). *Spot Exchange Rate, Taiwan Dollars to One U.S. Dollar (`DEXTAUS`)*. https://fred.stlouisfed.org/series/DEXTAUS
- U.S. Bureau of Labor Statistics (BLS) via FRED. (2026, October obs.). *Consumer Price Index for All Urban Consumers: All Items (`CPIAUCNS`)*. https://fred.stlouisfed.org/series/CPIAUCNS (with BLS CPI summary overview: https://www.bls.gov/cpi/)
- Directorate-General of Budget, Accounting and Statistics (DGBAS), Executive Yuan, Taiwan. (2026, November 5). *The Price Indices for October 2026* (News Release, PDF & `cpi.ods` attachment). https://eng.stat.gov.tw/News_Content.aspx?n=2317&s=236838 · https://ws.dgbas.gov.tw/001/Upload/464/relfile/10854/236838/the%20price%20indices%20for%20october%202026.pdf · https://ws.dgbas.gov.tw/001/Upload/464/relfile/10854/236838/cpi.ods
- Directorate-General of Budget, Accounting and Statistics (DGBAS), Executive Yuan, Taiwan. (2026, November 27). *GDP: Preliminary Estimate for 2026Q3, Outlook for 2026–27*. https://eng.stat.gov.tw/News_Content.aspx?n=2317&s=236907
- Central Bank of the Republic of China (Taiwan) (CBC). (2026, September 17; Minutes 2026, October 29). *Monetary Policy Decision of the Board Meeting (2026 Q3)* & *Minutes*. https://www.cbc.gov.tw/en/cp-448-192883-c5fa1-2.html · https://www.cbc.gov.tw/en/cp-448-193115-82734-2.html

### Arts Residencies, Taiwan Cultural Institutions & Philanthropic Disclosure Standards
- Ministry of Culture (Taiwan) & Arts Residency Network Taiwan (ARNT). (2026). *Arts Residency Network Taiwan* & *Ministry of Culture Portal*. https://artres.moc.gov.tw/zh/ · https://www.moc.gov.tw/en/
- National Culture and Arts Foundation (NCAF / 國家文化藝術基金會). (2026). *Grants & Cultural Support Portal*. https://www.ncafroc.org.tw/
- Asia Art Archive (AAA). (2026). *Bamboo Curtain Studio Archive (1993–2021)*. https://aaa.org.hk/en/collections/search/archive/bamboo-curtain-studio-archive
- MacDowell. (2026). *Ways to Give* (and *Campaign for the Second Century* record). https://www.macdowell.org/giving
- Artist Communities Alliance (ACA) & Res Artis. (2026). *Field Service Portals*. https://artistcommunities.org/ · https://resartis.org/
- Propel Nonprofits & Nonprofit Finance Fund (NFF). (2026). *Operating Reserves With Nonprofit Policy Examples* & *Nonprofit Financial Health*. https://propelnonprofits.org/resources/operating-reserves-with-nonprofit-policy-examples/ · https://nff.org/
- Association of Fundraising Professionals (AFP). (1993; rev. December 2023). *The Donor Bill of Rights* & *Code of Ethical Standards*. https://afpglobal.org/donor-bill-rights · https://afpglobal.org/ethicsmain/code-ethical-standards
- Council for Advancement and Support of Education (CASE). (2026). *CASE Global Reporting Standards* (and 2026 Addendum). https://www.case.org/case-insights/case-global-reporting-standards
- Financial Accounting Standards Board (FASB). (2018, June 21). *Accounting Standards Update No. 2018-08, Not-for-Profit Entities (Topic 958): Clarifying the Scope and the Accounting Guidance for Contributions Received and Contributions Made*. https://www.fasb.org/

### Peer-Reviewed Philanthropic Economics Literature
- Andreoni, J. (1998). Toward a Theory of Charitable Fund-Raising. *Journal of Political Economy*, 106(6), 1186–1213. https://ideas.repec.org/a/ucp/jpolec/v106y1998i6p1186-1213.html · https://doi.org/10.1086/250044
- List, J. A., & Lucking-Reiley, D. (2002). The Effects of Seed Money and Refunds on Charitable Giving: Experimental Evidence from a University Capital Campaign. *Journal of Political Economy*, 110(1), 215–233. https://ideas.repec.org/a/ucp/jpolec/v110y2002i1p215-233.html · https://doi.org/10.1086/324392
- Vesterlund, L. (2003). The informational value of sequential fundraising. *Journal of Public Economics*, 87(3–4), 627–657. https://ideas.repec.org/a/eee/pubeco/v87y2003i3-4p627-657.html · https://doi.org/10.1016/S0047-2727(01)00187-6
