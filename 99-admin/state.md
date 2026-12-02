# Current state — Claude's working file

Read this at the start of every session and update it at the end. It is the
handoff between sessions.

**Last updated:** 2026-12-02 (Final Report cover and team reflection updated)

## 2 Dec: Final Report draft complete

- The Team Leader authorised drafting. The draft is in
  `05-deliverables/03-final-report/draft.md`, with an editable Word file in
  `output/docx/` and the checked PDF in `output/pdf/`.
- The PDF has 11 report pages and two References pages. Checked the required
  typography, margins, page numbers and section lengths, reconciled the
  holdings table to the original $300,000, and checked all ten annual cash
  balances against the model.
- The cover uses all five official roster names and Mr Christian Vachon's
  name as supplied by the Team Leader. The reflection connects the team's
  bond-pricing lessons from Mr Vachon with documented choices and trades.
- Next, the Team Leader can review the revised PDF, submit it with the school
  letter as a separate file, and record the confirmation.

## 2 Dec: research completed before drafting

- The Team Leader has the school letter from Mr Vachon. H4 is complete for
  collection. The Final Report and the separate school file are due Friday
  4 December at 23:00 in France.
- Recovered the Final Report instructions, working plan, holdings evidence
  and reconciliation from the November worktree. The user's attached handout
  matches the archived copy byte for byte.
- Completed the repository audit and four Antigravity research assignments
  through Orca. Independent reviews challenged fund dependence, price inputs,
  gift timing and range communication. The revised recommendation and reviews
  are in `01-research/final-report-2026-12-02/` and the 2 December team brief.
- Use direct Treasuries to cover Laura's bills from the two deposits. In the
  dated base scenario the reserve is about $436,016 in early 2033 and the
  verified 2028 surplus is about $120,660. The example 2031 sponsor range
  is $102,878–$112,000 at a $137,308 Gift balance. Retain the frozen 40/60
  and 75% rules. Record the eight simulator positions and the 0% stock
  gap on original capital. VT and SGOV appeared in the post-window research
  catalog and are prospective examples.
- School letter is in hand, with separate submission pending.

## 2 Dec: remaining submission deadlines

- The Final Report and the separate school documentation are both due **Friday
  4 December 2026 at 5 p.m. ET / 23:00 in France**, per
  `00-competition/week-5-email-2026-10.md`. The internal submission target in
  the 18 November working plan is Thursday 3 December.
- The Team Leader has confirmed receipt of the school letter. The checked
  report draft is available in this worktree. Submission remains pending.

## 4 Nov: archival IPS PDF generated
- `output/pdf/Komodos_Investment_Policy_Statement.pdf`: three pages, official
  roster title fields, embedded Times New Roman12pt,24pt leading and1-inch
  margins. Body text matches `submitted.md` exactly after whitespace
  normalization; counts remain46/498. All three rendered pages visually checked.
- Reproducible exporter:
  `05-deliverables/02-investment-policy-statement/generate_pdf.py`.
  Validation JSON and page renders retained in `.context/`. Local copy only;
  online submission and submitted prose were not changed.

## 4 Nov: IPS SUBMITTED — confirmation saved
- Application2026-1052791973. Entered, saved and read back the reviewed
  **46-word pitch / 498-word statement**; both matched after whitespace
  normalization. Marked task complete, reviewed application and submitted under
  Team Leader's explicit authorisation. Final page visibly confirms IPS receipt.
- Submitted approximately22:08–22:09CET. Archive:
  `05-deliverables/02-investment-policy-statement/submitted.md`; record:
  `submission-record.md` in that folder. Confirmation screenshot/text and saved
  field values are in `.context/ips-submission-confirmation-2026-11-04.*`
  and `.context/ips-submitted-fields-2026-11-04.json`.
- **Official roster name verified: Komodos**, five members. WInS username
  Komodos-10427064. No names/DOB or roster changes were needed; form had only
  the two prose fields, without rich-text controls. Existing roster stayed attached.
- No trades placed. Portfolio cash classification and exact Gift implementation
  remain open before6Nov; submission does not certify those checks.

## 4 Nov: earlier portal access (completed above)
- Team Leader explicitly requests autonomous computer-use submission and logged
  in to SurveyMonkey Apply. Authorisation persists; no generic reapproval needed.
- Application2026-1052791973; IPS task form opened. Two plain text fields only,
  no new names/DOB requested; existing roster remains attached.
- Native Safari controls are available, browser-host/background-tab controls
  unavailable. User window switching interrupted the first fill attempt before
  confirmed entry. Requested a brief interval with the IPS window active.
- No saved text, completed task or final submission has been confirmed.
  Resume filling/review/submission and capture final confirmation. Details:
  `05-deliverables/02-investment-policy-statement/submission-record.md`.

## 4 Nov: pre-submission review completed; prose passes
- Current draft: `05-deliverables/02-investment-policy-statement/draft.md`,
  **46-word pitch / 498-word statement**, script-checked and independently
  recounted. Review: `pre-submission-review.md` in the same folder.
- Fixed fund maturity wording, explicitly stated annual payment amount/years,
  limited building-budget reductions to before gift payment, specified gains
  in the unpromised portion, and made net cash backing after costs clear.
  These clarify the agreed framework; no percentage or return policy changed.
- New `03-modeling/src/operating_audit_2026_11_04.py` has run and been rerun
  independently. An explicit nonnegative-cash staged Treasury/cash scenario
  funds all payments with the two contributions, no stock/reinvestment returns
  or outside rescue. Dated assumptions, not live prices or order instructions.
- **Important cash classification:** conservative diagnostics of the recorded
  eight holdings require some of the old $85,781.79 cash for operations.
  Under the strongest tested fund reduction, earmark need is $37,089.32 and
  potential Gift cash $48,692.47. These are dated scenario numbers, not a new
  exact cash-allocation decision. Do not call the entire recorded cash Gift.
- Whole-competition criteria need analysis, implementation and authentic
  experience evidence outside the IPS; do not add detailed calculations or
  fabricated teamwork material to the statement.
- No submission or new trade made. Remaining: live portfolio alignment/cash
  classification, exact official roster/username fields, and live form checks.

## 4 Nov: earlier IPS draft written (superseded by pre-submission wording above)
- Draft: `05-deliverables/02-investment-policy-statement/draft.md`.
  Pitch **46 words**; statement **485 words**, checked by
  `03-modeling/src/check_ips_2026_11_04.py`; saved JSON in modeling output.
- Independent judge and beginner reviews completed; clarified pre-2031 risk,
  cash-backed base gift versus optional extra giving, short Treasuries and the
  40/60 mix remaining after the 2031 cash transfer. Initial rules review passed
  submission text; final 46/485-word version also passed the independent
  wording/count recheck. No further text compliance fixes required.
- This drafts the adopted policy, not a new strategy decision or certification
  of current operating funding. No trades placed or submission made. Internal
  `review-notes.md` separates remaining account/formatting/identity checks.

## 4 Nov: strategy settled at framework level; old funding claim corrected
- Current strategy: `02-strategy/strategy-2026-11-04.md`; human brief:
  `06-team/briefings/2026-11-04-back-the-promise.md`. Full Tier 3 evidence,
  modeling, independent red-team/judge/rules review; beginner review completed
  and explanations clarified (gift ceilings vs total value, starting dates,
  downside cutoffs, reserve and audit definitions).
- Operating protection first from actual 2027/2028 contributions; Gift target
  40% global stocks / 60% short USD Treasuries-or-cash on verified surplus.
  In 2031 recheck operations, back 75% of remaining Gift balance with cash
  net of costs, leave 25% unpromised. Extra 2033 giving capped at gains above
  that unpromised reference capital, subject fresh checks. Operating deficits
  always override building commitments; no unconditional sponsor guarantee.
- **Material correction:** old full-scale $319,892 ladder could not be paid
  from $300,000 in 2027. Old simulation implicitly financed $19,892 until2028;
  success was assigned by construction. Fund proceeds approximation did not
  validate the 2% buffer. Withdraw day-one/validated-100% claims; old outputs
  are historical. Do not edit executed Trading Notes.
- New normalized Gift model has run with accounting checks; returns are
  assumptions, not current market data. It does not certify operating funding
  or current holdings. No new trades issued and no IPS submitted today.
- Q4–Q7 governing policies now decided. Q8 operating audit is the implementation
  blocker. Exact instruments, quantities, live quotes and full dollar forecasts
  remain work for AI. H8 resolved; no new handout awaited.

## 4 Nov: IPS handout identified — H8 resolved
- Team Leader confirms the handout just distributed is the same PDF already
  archived as `2026_WGY_Investment-Policy-Statement-Requirements.pdf` and is due
  Friday. Read the complete PDF directly. No replacement document is awaited.
- H8 is closed on that clarification. Earlier notes asserting a separate
  updated handout was missing are superseded. The recorded Week 4 instruction
  to submit through a SurveyMonkey Apply form still supersedes the PDF's
  original upload instruction; the Team Leader has not reversed that update.
- Next: resolve the unfinished strategy decisions, draft and review the IPS,
  and prepare any reviewed implementation orders before the recorded deadline.

## 4 Nov: meeting plan cancelled; IPS now the focus
- Team Leader cancelled the rehearsal plan and reports a newly received IPS
  handout. The repo contains only the original
  `00-competition/source-documents/2026_WGY_Investment-Policy-Statement-Requirements.pdf`;
  the newly received handout has not been provided here. Need the Team Leader
  to attach/paste it or add it to `00-competition/` before using its rules.
- No meeting results are expected from the cancelled plan below. No portfolio
  or strategy decision was made during meeting planning.
- Immediate sequence: ingest and compare the handout; resolve the unfinished
  strategy decisions under the full protocol; draft and review the IPS.

## 4 Nov: cancelled meeting plan (historical record)
- Plan: `06-team/sessions/2026-11-04-session.md`. Marc is absent. The three
  attending teammates take client, actual holdings and risk explanations and
  each run their own timed section; no chair is appointed. Live
  teach-back, swapped subjects and personal recollections only; AI retains
  research, models, investment decisions and drafting. Routine session planning;
  no strategic decision, trade instruction or submission approval made.
- Checked the current repository: updated IPS instructions still absent; IPS
  folder still contains only `.gitkeep`; Gift Portfolio decision still open.
  The dated trade log is evidence of 21 Oct fills, not a live 4 Nov account check.
- Cancelled: do not await meeting results or a recording.
- The Team Leader has no work assigned during this meeting. H8 (updated
  instructions) and H4 (school letter) remain dependencies outside the meeting.
- Revised after the Team Leader emphasised they will be present: the three
  speakers address their explanations to them; spontaneous participation is
  welcome, but chairing, coaching, recording and admin stay off their workload.
- B also covers the October decision change. Revised schedule: 45 minutes;
  each active teammate captures their own unanswered questions and recollections.

## 1 Nov: Week 5 email logged (`00-competition/week-5-email-2026-10.md`)
- **Ban narrowed to *individual* TIPS/STRIPS.** TIPS ETFs are now permitted as ETFs:
  an option for the Gift Portfolio / inflation protection (Q4). Tell the Team Leader
  before using one.
- **Updated IPS instructions exist and are not in the repo.** Team Leader must add
  them to `00-competition/source-documents/` (H8). IPS due **Fri 6 Nov, 5 p.m. ET =
  23:00 France**; trading ends at the same moment.
- Team leader can no longer be changed. Final Report instructions: Mon 9 Nov,
  9:00 a.m. ET (15:00 France).
- **School letter (P1/H4) still open**; Wharton says start now.
- ⚠️ As of 1 Nov: `05-deliverables/02-investment-policy-statement/` is empty and
  Q4 (Gift Portfolio, ~$86k cash) is untraded. Both must be done before 6 Nov.

- **DONE 21 Oct: all 8 Promise Portfolio trades filled** (8/200 used, $85,781.79 cash).
  Notes verified against WInS. Log: `04-portfolio/trade-log.md`, `trading-notes.md`.
- **DONE 22 Oct 00:46 CEST: Trading Notes Analysis submitted** (Team Leader approved;
  confirmation page shown). Q9 closed.
- **Then:** Q4 Gift Portfolio (full protocol) → trades before 6 Nov; IPS draft by 27 Oct.

## 21 Oct: read this first
- **WInS on 21 Oct: 0/200 trades, $300,000 cash. The 2 Oct ladder was never bought.**
- Ladder re-priced at WInS prices (`03-modeling/src/ladder_reprice_2026_10_21.py`).
  Feb-2036 bond dropped (priced at a 4.19% yield vs 5.2%+ neighbours); IBTQ pays
  2036 and 2037. 8 orders, ~$213,976. Decision log 21 Oct.
- Orders + exact notes: `04-portfolio/trading-notes-drafts.md`. **WInS notes are
  capped at 300 characters.** rules-auditor: PASS.
- Trading Notes Analysis draft: `05-deliverables/01-trading-notes-analysis/draft.md`
  (IBTO, IBTQ, T-BOND 3.125% 15-Nov-2041). Due Fri 23 Oct 5 p.m. ET; target submit
  Thu 22 Oct.
- Week 4 email recorded in `00-competition/week-4-email-2026-10.md` (21 Oct, Team Leader OK). Scope is uncertain; applied only as far as its own wording goes. Formatting rules still apply where the form allows (Team Leader, 22 Oct).
- Q4 (Gift Portfolio) is overdue and now the top priority after the trades: ~$86k cash.

---

## Where things stand

- **AI has full project authority since 7 Oct.** It owns research, analysis,
  investment decisions, Trading Notes, and complete drafting and revision of
  every competition deliverable. The repository no longer contains AI-specific
  restrictions; non-AI competition rules remain in force.
- **Competition rules are repo-only since 7 Oct.** Agents must use only rules
  recorded inside this repository and must never consult or enforce an external
  rule source. Canonical instruction: `00-competition/RULE-AUTHORITY.md`.
- **Team is five since 7 Oct.** Marc (born 2011) was added to the roster in
  SurveyMonkey Apply and the roster re-submitted by the Team Leader. Size and
  age rules are met (4–6 members; 14–18 at the start). Rule 9 ("After the official team roster is submitted, teams may not
  add members") does not block this: Wharton's 29 Sep confirmation email says
  the roster can be edited until 9 Oct, 5:00 p.m. ET
  (`99-admin/roster-confirmation-email.md`). I first asked for an email to
  Wharton; withdrawn the same day on that evidence. The Team Leader checked the platform on 7 Oct: roster confirmed
  with five members (no screenshot kept). After 9 Oct nobody can be
  added. Rule text: `00-competition/competition-brief.md` §3.
- Marc's catch-up plan: `06-team/onboarding-marc.md` (punchlist P9).

- **Current thesis, 4 Nov:** protect operations first using the two actual
  contributions, grow verified surplus moderately, and back the lower-end
  sponsor budget before announcing it. The literal 30 Sep day-one lock claim
  is withdrawn; see the 4 Nov decision and strategy, not old headlines.
- **Executed 21 Oct:** eight Promise Portfolio purchases. The 2 Oct nine-order
  plan was not executed and was superseded; see `04-portfolio/trade-log.md`.
  Cash was $85,781.79 on 21 Oct; Gift policy decided4Nov, exact trades still open.
- **Team session 30 Sep:** pack in `06-team/sessions/2026-09-30-session.md`
  (P1, P2 case reading, P5 brief questions, handing out P3/P4/P6/P7).
- The model is `03-modeling/src/thesis_decision_2026_09_30.py`. Known limits:
  i.i.d. lognormal returns (thin tails), independent rates and stocks, and 0%
  idle cash (deliberately cautious).
- The browser extension disconnected on 30 Sep; WInS prices are not yet
  re-checked live.

## Critical path

Deadlines are 5:00 p.m. ET = 11:00 p.m. in France. Aim to finish 24 hours early.

| By | What | Why then |
|---|---|---|
| **1 Oct** | Q1 answered: exact list of the relevant WInS instruments. Treasury curve refreshed to the latest date. | Everything structural depends on it |
| **1 Oct** | **Q2 + Q3 decided** (thesis and how much to lock in), full Tier 3 protocol. Brief to the Team Leader. *(Brought forward from 6 Oct on 30 Sep — more executed trades = more Trading Notes to choose from, and a week of slack before the IPS.)* | Trades have to start this week |
| **2 Oct** | First trades specified (exact orders + exact Trading Notes); AI drafts and `rules-auditor` checks; team enters after 15:30 French time. Roster already submitted 29 Sep. | Trades for the 23 Oct analysis must already exist, with notes, before we pick three |
| **16 Oct** | Q4, Q5, Q7 decided; remaining core trades placed. Q9: shortlist of Trading Notes and draft reflections. | The team needs a week to review the reflections |
| **23 Oct** | **Trading Notes Analysis due** (students submit) | — |
| **27 Oct** | IPS decision framework and complete draft final; `judge-panel` + `rules-auditor` pass | The team needs ~10 days to review and rehearse 550 words well |
| **6 Nov** | **IPS due. Strategy and portfolio freeze.** All trading done. | One-way door |
| 9 Nov | Final Report requirements published — read them the same day | — |
| 4 Dec | **Final Report + school letter due** | — |

## Historical priorities before the trading window closed

1. **Live implementation reconciliation:** staged operating scenario now exists;
   verify current WInS holdings/cash and simulator mapping, choose the operating
   cash allowance from defensible fund assumptions, then size actual Gift
   investments. No exact allocations or orders are authorised by the scenarios.
2. **Implementation before6Nov:** issue independently reviewed exact orders if
   needed to align operating/Gift holdings with the submitted IPS. IPS itself
   is submitted; preserve its archived text and receipt. No orders authorised yet.
3. **Final Report evidence:** build full dollar projections/range confidence
   with joint operating-shortfall branches and parameter/historical sensitivity;
   obtain students' actual experience rather than inventing participation.

Also: update `01-research/market-context/macro-snapshot-2026-09.md` (the Fed
hiked to 3.75–4.00% on 16–17 Sep; the snapshot is stale).

## Waiting on the humans

*Done: H6 — five-member roster confirmed on the platform by the Team Leader (7 Oct).*
*Done: H3 — Team Leader confirmed aged 17 on 28 Sep 2026 (29 Sep). H2 — roster submitted (29 Sep).*
*Done: H1/Q1 — Claude checked WInS directly (29 Sep). Full ladder 2033–2042 is buildable: iBonds IBTM/IBTO/IBTP/IBTQ for the 2033–36 payments, T-BONDs for 2037–42. See `04-portfolio/wins-instruments.md`. Claude has browser access to the StockTrak account via Claude in Chrome.*
*Known: WInS is StockTrak (app.stocktrak.com); account Komodos-10427064; 0/200 trades as of 29 Sep.*

| # | What | Who | Needed by |
|---|---|---|---|
| H4 | School letter received from Mr Vachon, confirmed by the Team Leader on 2 Dec. Submit separately with the Final Report. | Team Leader | due 4 Dec |
| H8 | ✅ Resolved 4 Nov: Team Leader confirms newly distributed handout is the archived IPS requirements PDF; no replacement awaited | Team Leader | Done |
| H7 | P9: Marc works through `06-team/onboarding-marc.md` | Marc + one teammate | Sun 11 Oct |
| H5 | Session tasks P2, P5 (30 Sep); review Trading Note drafts P3 (Fri 12:00); enter trades after 15:30 Fri | Team | see punchlist |

## Coverage of the five judging criteria

| Criterion | State |
|---|---|
| 1 Investment strategy | 4 Nov framework: operating-first, moderate surplus growth, cash-backed2031minimum, discretionary extra gift. |
| 2 Client knowledge | Promise timing, sponsor credibility and flexibility drive actual rules; unsupported AI-income hedge dropped. |
| 3 Portfolio analysis | **Critical gap:** staged operating funding and fund payout audit. New normalized Gift comparisons do not solve it. |
| 4 Competition experience | Decision reversal documented; actual student learning/contribution evidence remains weak. |
| 5 Creativity & presentation | Memorable idea: back Laura's promises before she makes them. Full range/confidence and sponsor wording still needed. |
