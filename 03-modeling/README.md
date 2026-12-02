# Modelling

Every number that appears in a deliverable must come from here or from a cited
source. No orphan numbers.

**4 November audit:** old full-scale “day-one lock” and “100% funded” claims
are withdrawn. The September model bought a $319,892 ladder with only $300,000
available and implicitly carried negative cash until 2028; fund proceeds were
also estimated, not contractual. The new Gift model isolates policy comparisons
and does **not** certify operating coverage. A cash-feasible staged audit remains
required. Current framework: `../02-strategy/strategy-2026-11-04.md`.

## Contents
| File | Purpose |
|---|---|
| `src/laura_core_model.py` | The arithmetic skeleton of the client problem |
| `output/core_model_run.txt` | Saved output of the current run |
| `src/barbell_comparison.py` | Locking in the whole promise with a ladder + a growth sleeve vs. one balanced portfolio |
| `output/barbell_comparison_run.txt` | Saved output |
| `src/thesis_decision_2026_09_30.py` | **Historical; funding claims not validated.** Ladder pricing and ⅔-scale simulator snapshot; S1 has the financing error described above. Needs numpy + scipy. |
| `output/thesis_decision_2026_09_30_run.txt` | Saved output, 29 Sep 2026 prices |
| `src/strategy_policy_2026_11_04.py` | Current Gift policy comparison, legacy audit, timing stresses and conditional sponsor-range examples; normalized capital after operating funding, not a full client projection. Needs numpy. |
| `output/strategy_policy_2026_11_04_run.txt` | Saved output; assumed returns, 40/60 Gift target and cash-backed 2031 policy comparisons |
| `src/check_ips_2026_11_04.py` | Counts the two IPS prose fields against 50/500-word limits and checks for link/image/footnote markup; Python standard library only |
| `output/ips_word_counts_2026_11_04.json` | Saved IPS field counts, excluding section headings; rerun after text edits |
| `src/operating_audit_2026_11_04.py` | Cash-feasible staged Treasury/cash operating example, payment dates, price sensitivity and conservative recorded-holdings diagnostic; numpy + scipy; dated assumptions, not orders |
| `output/operating_audit_2026_11_04_run.txt` | Full staged budgets, every annual payment balance, cash events and dated cash-earmark sensitivities |
| `src/wins_reconcile_2026_11_18.py` | Reconciles actual WInS holdings and transaction history from the archived CSVs. The resulting simulator cash and income are separate from the case model. |
| `src/final_report_model_2026_12_02.py` | Models how the holdings inform the staged operating reserve and Gift Portfolio. Saves payment schedules, sponsor ranges, market stresses, and historical replays. Needs NumPy and SciPy. |
| `output/final_report_model_2026_12_02.json` | Reproducible dollar results. [Sources and assumptions](../01-research/final-report-2026-12-02/model-method.md). |

## `laura_core_model.py`

Pure Python 3, no dependencies. Run:
```bash
python3 03-modeling/src/laura_core_model.py
```

Four sections:
1. **Reserve cost** — PV at the start of 2033 of the ten-payment annuity-due, at
   discount rates 0–6%, with Macaulay duration (~4.1 yr at 4.5%).
2. **Deterministic accumulation** — 2033 portfolio value for constant returns
   2–9%, and the surplus over the reserve.
3. **Monte Carlo** — i.i.d. lognormal returns; distributions of the 2033 value,
   the 2031 value (the year Laura must quote a range) and facility capacity, for
   three illustrative growth portfolios.
4. **Defeasance benchmark** — cost at the start of 2027 of a Treasury ladder
   maturing 2033–2042, priced off the real par curve.

### Headline results (see `output/core_model_run.txt`)
- Reserve cost at a 4.5% discount rate: **$413,440**; duration ~4.14 years.
- Deterministic 2033 value at 6%: **$626,290** → surplus ~$212,850.
- Full defeasance from 2027 on the **15 Sep 2026** curve: **$301,264** — 100.4%
  of Laura's first contribution. On the 2 Jan 2026 curve it was $325,868.
- More equity risk raises median facility capacity ($172k → $241k) but drops the
  5th percentile from $40,877 to **$0**.

## ⚠️ Known limitations — fix before the Final Report
1. **I.i.d. lognormal returns** understate fat tails, volatility clustering and
   mean reversion. → block bootstrap from historical returns.
2. **The 2033 reserve discount rate is a single fixed input** and is the model's
   weakest assumption. → stochastic rates, or at minimum a sensitivity table.
3. **No glidepath.** The simulation holds one risk level for six years. →
   implement the glidepath rule once one is chosen.
4. **No fees, commissions, taxes or inflation** in the projection. Taxes are out
   of scope per the case; the others are not.
5. **No modelling of the 2031 promise decision** as a decision — only the
   distribution of the 2031 value.

## Conventions
- Scripts are self-contained and re-runnable; anyone can reproduce any figure.
- New modelling work is done through the `quant-modeler` subagent standard
  (`../.claude/agents/quant-modeler.md`).
- Save output to `output/` and commit it, so a number in a draft can always be
  traced.
- Comment the *assumptions*, not the syntax. Assumptions are what judges ask about.
