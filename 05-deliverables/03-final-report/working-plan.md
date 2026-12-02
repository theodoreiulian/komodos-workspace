# Final Report — working plan and evidence audit

**Started:** 18 November 2026. **Owner:** Codex.
**Status:** requirements ingested; working structure reviewed by `judge-panel`;
actual holdings and absence of later trades verified in WInS on 18 November.
This is a planning document, not a completed report or a new investment policy.

**2 December research update.** The active [research plan](../../01-research/final-report-2026-12-02/research-plan.md) records the current work. The [repo audit](../../01-research/final-report-2026-12-02/repo-audit.md) and [integrated model](../../03-modeling/output/final_report_model_2026_12_02.json) connect the frozen holdings to the two client contributions, operating reserve, facility gift and retained assets. Use the actual eight frozen positions in Section 2, and use the case's separate dated deposits and fresh scenario prices in Section 3. The Team Leader confirmed receipt of Mr Vachon's school letter on 2 December. The Team Leader will give the green light before the report draft begins. The November target dates below record the earlier plan.

## What we are writing

A client recommendation supported by evidence: what we actually held, how well
it carried out our submitted Investment Policy Statement (IPS), what that
strategy can responsibly fund for Laura, and what we learned. The IPS sets the
rules for decisions; the Final Report applies and evaluates those rules.

The governing handout is
`../../00-competition/source-documents/2026_WGY_Final Report-FINAL.pdf`,
provided by the Team Leader and archived unchanged on 18 November. Read all five
pages. Full checklist: `../../00-competition/deliverable-specs.md`, section 4.
Use only repository sources for competition rules.

The recorded deadline is **4 December 2026, 5 p.m. Eastern / 23:00 France**.
The handout itself refers to the stated deadline without printing its date.
Our internal submission target is **3 December**. School documentation is a
separate required file under the existing repository specifications.

## The strategy we already have

Authority: `../02-investment-policy-statement/submitted.md`, submitted and
confirmed on 4 November. Expanded reasoning:
`../../02-strategy/strategy-2026-11-04.md`.

1. Protect the ten annual operating payments first. The operating reserve is
   the money and investments set aside to pay those bills. Start with money
   received in 2027; the 2028 contribution first completes or repairs funding.
2. Only money left after that protection enters the Gift Portfolio, the part
   intended to support a building donation. Its target is 40% global stocks
   and 60% short US Treasuries, funds holding those bonds, or cash. These
   percentages apply to the Gift Portfolio, not the entire account.
3. Before the sponsor announcement in 2031, check operations again. Put 75% of
   the remaining Gift Portfolio into cash, after costs, to back the lower-end
   building budget. Leave 25% unpromised under the same 40/60 investment mix.
   These are policy choices, not probabilities of success.
4. In 2033, set aside the operating reserve, pay the first annual bill, and
   determine the building gift. Extra giving is discretionary and capped at
   gains above the capital left unpromised in 2031. Operating shortfalls take
   priority and can reduce the building budget before it is paid.

This is a developed decision framework. It is not yet a fully evidenced final
recommendation: final holdings, integrated dollar projections and team
experience still need work. Trading has ended. We cannot fix an implementation
gap by pretending to have traded or by rewriting the IPS.

## Working page plan — our editorial choice

The handout requires 1 title page, 2–3 implementation pages and 6–8 integrated
recommendation/reflection pages, with 9–12 total excluding References.
Our working allocation is **11 pages plus separate References**:

| Pages | Content and purpose |
|---|---|
| 1 | Title: official team name, finalized student names, advisor's first and last name, WInS username; match the roster. |
| 2–4 | Portfolio Implementation: complete final holdings table on the original $300,000 basis; portfolio construction, allocation, diversification, risks, important holdings' roles, and honest evaluation against the IPS. |
| 5 | Laura's goals and dated money timeline; bridge the simulator allocation to actual 2027/2028 contributions; state the recommendation and key assumptions. |
| 6–7 | Operating commitment: proposed reserve amount and composition, dated receipts and all annual payments, adverse outcomes, costs, and how the reserve changes as bills approach and are paid. |
| 8 | Gift Portfolio: genuinely available surplus, growth/risk tradeoff, contribution under favorable and unfavorable conditions, and capital kept available for changing plans. |
| 9 | The forecast 2031 dollar range, confidence and limitations; the rule for updating it with actual 2031 assets; the resulting 2033 gift and operating-priority checks. |
| 10 | Plain-language co-sponsor communication supported by the same numbers; what to monitor as 2031/2033 approach and when the range changes. |
| 11 | Concluding team reflection: authentic research, collaboration, disagreements, decisions and learning across the competition. |
| After 11 | Separate References, with APA citations; outside the report page count. |

This layout may change within the required section limits as evidence and
typesetting develop. No separate appendix is assumed to be allowed.

## Evidence we have and what it proves

| Evidence | What we can use it for | What it does not establish |
|---|---|---|
| Submitted IPS and receipt | The actual frozen decision framework | Whether every target was implemented |
| `../../04-portfolio/trade-log.md`, `trading-notes.md`, and `wins-verification-2026-11-18.md` | Eight purchases on 21 October, no later buys/sells through 18 November, and matching current quantities; original notes and costs | Operating-funding sufficiency or implementation of the intended stock allocation |
| `../../03-modeling/src/operating_audit_2026_11_04.py` and saved output | An explicit staged Treasury/cash research example that pays bills under stated assumptions; a separate diagnostic of the recorded holdings | Certification of the actual final portfolio, future prices, or a calibrated confidence level |
| `../../03-modeling/src/strategy_policy_2026_11_04.py` and saved output | Comparisons of the adopted Gift policy and alternatives, using units of genuinely available surplus | A complete dollar recommendation derived from actual final holdings |
| `../../99-admin/decision-log.md` | Documented decisions, objections and research corrections | Students' personal involvement, disagreements or learning without their testimony |
| Existing client case and investment research | Client facts, dated instrument evidence and reasons for the policy | Current quotes or future investment outcomes |

## What must be resolved before a final draft — 18 November checkpoint

We can draft the verified implementation history and client explanation now.
The final recommendation needs the following evidence and dollar conclusions,
all within the submitted IPS. The 40/60 Gift target and 75% cash-backing rule
are already fixed; this is not a new allocation-selection exercise.

| Priority | Question to resolve | Completion test |
|---|---|---|
| First | How do the actual bond/fund/cash holdings map to the two-contribution client plan, and how does the absent stock allocation affect implementation? | Explicit simulator-to-client bridge with correctly timed contributions; actual holdings separated from future policy actions and clearly labeled comparisons; factual explanation of the implementation gap without inventing a reason. |
| Next | What operating protection do the actual instruments and available cash provide? | Dated receipts and every required payment; proposed reserve amount and composition at the start of 2033; cash that must stay for operations; defensible cushion; fund-payout/cost limitations; remaining deficits exposed. |
| Then | How much is genuinely available for the building and how much remains flexible? | Dollar amounts for available Gift capital, base gift, discretionary extra-gift limit and retained assets under the frozen rules; reserve/first-payment/gift order correct, without double counting. |
| Alongside that | What dollar range can Laura communicate in 2031, with what confidence? | A forecast range, stated meaning and assumptions for confidence, both-end coverage of the actual gift, update rule for observed 2031 assets, and sponsor wording disclosing operating priority. |
| Required analysis | Which assumptions and adverse outcomes are defensible? | Traceable return/rate/cost/fund-payout inputs; unfavorable pre-announcement markets and operating repairs; explain inflation/purchasing power, model limits, monitoring and triggers. Confidence is not inferred from the 75% policy choice. |
| Final evidence | What actually happened in the students' competition experience? | Specific, attributable student contributions, disagreements, corrections and learning; separate student work from AI work. |

Codex owns the financial research, modeling, conclusions and drafting. Human
input is needed for personal experience and school documentation; a missing
school letter does not prevent drafting but does prevent a complete submission.
The original-$300,000 table treatment of commissions/income must be resolved
before certifying the implementation section. If repository instructions do
not resolve the convention, ask for clarification recorded in the repository;
never consult external competition rules. References, factual source checks,
APA disclosure, roster fields, PDF formatting and independent review are final
completion checks, not substitutes for the missing financial analysis.

## Work in priority order

### 1. Reconcile the final portfolio

**Completed 18 November:** Team Leader was unsure about later trades and
explicitly authorised checking Chrome. Inspected WInS dashboard, transaction
history (All, 18 August–18 November) and Open Positions. Eight purchases,
all 21 October; no later buys or sells. Three Treasury funds and five individual
Treasury bonds remain at the recorded quantities. No global-stock purchases
were made. Evidence: `../../04-portfolio/wins-verification-2026-11-18.md`.

Current displayed cash includes post-freeze bond interest. Preserve the dated
history and reconstruct freeze-date cash separately. The remaining task is the
original-capital table/accounting bridge and evaluation of the confirmed gap
between actual holdings and the intended Gift Portfolio allocation.

For each final holding, record identifier, name, asset type, amount allocated
and percentage. The required table must total $300,000 and 100%, using original
capital rather than ending market value. Document the accounting bridge.
The handout does not specify commission treatment or the exact normalization
method. Existing recorded costs and cash need the commission reconciliation;
do not inflate cash or silently assign costs to holdings. Resolve this from
internal instructions or ask the Team Leader for a clarification recorded in
the repository before certifying the table.

Compare actual holdings with the IPS line by line. Treasury funds are funds
holding government bonds, not a global-stock allocation. Cash potentially
needed for operating payments cannot all be called spare building money.

### 2. Build one integrated dollar analysis

This analysis must determine the responsible reserve, building contribution,
2031 communication range and retained flexibility under the submitted policy.
It begins with $300,000 in early 2027 and $150,000 in early 2028, with no
simulator gains or losses. Explain how the actual final portfolio informs it.
Do not multiply the simulator by a constant and treat both contributions as
available in 2027.

Connect contribution timing, instrument cash receipts, costs, every operating
bill, available Gift capital, the 2031 cash allocation, operating repairs,
2033 donation and money retained afterward. Show the operating reserve before
the first payment and its remaining composition after payments. Do not double
count the same money toward operations and the building.

Use adverse scenarios and defensible return/rate/fund-payout assumptions.
Distinguish confidence produced by a model from a guarantee. Evaluate whether
the actual gift falls between both bounds, including cases where an operating
shortfall forces a lower gift. Explain purchasing-power risk separately from
fixed dollar bills. Verify every modeled instrument against the permitted
WInS universe. All new published numbers must come from reproducible scripts
in `03-modeling/` or cited sources; use the `quant-modeler` workflow.

The old claim that all payments were fully secured with the first contribution
was withdrawn on 4 November. Preserve historical Trading Notes verbatim;
explain the correction without reusing the invalid result as proof.

### 3. Collect real team experience while modeling proceeds

Ask each student for a specific contribution, something they questioned or
disagreed with, what evidence changed their understanding, and something they
can now explain. Distinguish student work from AI work. Meeting plans are not
proof that a meeting occurred; a canceled session is not experience evidence.
Do not attribute the model correction to students without evidence of their
involvement. The reflection must conclude the report and must not repeat the
three Trading Notes reflections.

### 4. Draft, review and export

Working schedule, chosen by Codex:

- **18–20 November:** portfolio/evidence audit and requirements reconciliation.
- **21–24 November:** integrated dollar analysis and adverse scenarios;
  collect team experience and check school-letter progress in parallel.
- **25–27 November:** complete prose draft, tables and purposeful graphics.
- **28–30 November:** independent judge, rules, red-team review of material
  conclusions, and beginner-reader review of explanations; revise.
- **1–2 December:** export and visually verify the PDF, calculations,
  references, roster fields, section lengths and file size.
- **3 December:** target submission with the Team Leader; preserve receipt.
- **4 December:** recorded official deadline, not our drafting target.

## Formatting and source controls

PDF at most 5 MB; Times New Roman 12 point; double-spaced prose; 1-inch
margins; page numbers bottom-left. Tables and graphics may be single-spaced
when needed for readability. All evidence needed to assess the recommendation
must be inside the report; do not depend on evaluators opening external links.
APA citation is required for sources, images, media and generative AI use.
The new handout expressly requires that citation; document actual AI use.

No facility construction budget, full funding-gap estimate, personal-tax
calculation or legal establishment plan is expected by this handout.

## Intake review

- `rules-auditor`: PASS for requirements intake only; commission/normalization
  treatment remains unresolved. This is not a submission audit.
- `judge-panel`: use this working structure; strongest gaps are verified final
  holdings, one integrated dollar model and authentic student experience.
- No new strategy, trade, final dollar range or claim of funding certainty was
  adopted during this intake.

**Say it in one sentence:** We already have the rules for managing Laura's
money; the report must show what we actually did, what those rules can fund,
and how honestly we understand the risks.
