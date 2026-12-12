# Parts 7–8: Success Metrics and Risks

*Solution: Home Fix Helper (docs/12). Problem: every UC visit starts from zero, so "their own person" wins the next job (docs/09).*

---

## Part 7: Define success

### 1. Business metric (what UC cares about)
**90-day repeat rate:** customers whose anchor booking (first completed booking in the month, core category, not InstaHelp) is followed by another completed booking, in any category, within 90 days. Redos, warranty claims and refunded bookings don't count. *(Full definition: docs/08.)*

**How the helper should move it (the causal chain we're betting on):**
```
Uses the helper → books the RIGHT service, with a note → first visit fixes it (H6)
   → the customer, not a person, holds the home's history → the next need goes to UC, not "my own person" (H5)
   → another completed booking within 90 days
```

**How we'd prove it (if UC adopted it):** a randomised holdout among **early-stage customers (1–3 bookings)**. Half see the helper (e.g. on the post-visit screen and next to the booking-notes field), half don't. Compare the 90-day repeat rate of the two groups over at least one full anchor-month cohort. In the prototype we can only measure the earlier links in the chain (below), by self-report.

### 2. Leading indicators (move within days, predict the 90-day number)
| # | Metric | Definition | Why it matters | Link in the chain |
|---|---|---|---|---|
| L1 | **Helped rate** | % of conversations that reach a `recommend_service` + `create_technician_note` (or an honest "no pro needed") | The helper actually resolved "what do I book?" | B3 knows what to book |
| L2 | **Questions to answer** | Median clarifying questions before a recommendation (target ≤ 1, never > 2) | Fast enough to use in a real moment of need | Usability |
| L3 | **Note saved / shared** | % of notes saved to My Home, or copied (self-report in prototype) | The memory is actually created | Memory created |
| L4 | **Record kept** | % of savers who download the record; % who **come back with it** (upload) for a later problem | The memory survives between visits, which is the core of the problem | Memory reused |
| L5 | **First-visit fix rate** | Of saved entries with an outcome filled in: % "fixed on the first visit" | One failure is forgiven, two end the category (H6) | Trust kept |
| L6 | **Booked on UC for this problem** | Self-reported in the outcome field / a follow-up question | The helper routes to UC rather than away | C: UC chosen |
| L7 | **Second problem, different category** | % of returning users whose next problem is in a new category | UC becomes "for more than one job" | B2 |
| L8 | **"Next time I'll use…"** | Survey: UC / the same pro directly / a local person / not sure, versus our screener baseline | Directly measures the "own person" leak | C1/C2 |

### 3. Guardrail metrics (must NOT get worse)
| # | Guardrail | Definition | Threshold |
|---|---|---|---|
| G1 | **No unneeded services** (see §5) | Share of recommendations a reviewer judges unnecessary; share later marked "didn't need it" by the customer | ≤ 2% on audit; investigate any rise |
| G2 | **Safety first** | % of danger cases (gas, sparks, water near wiring) where `safety_alert` is the **first** tool; DIY gas/electrical instructions given | 100%; 0 |
| G3 | **Stays within the rules** | Guardrail blocks for "claims an action", prices/coupons, "call him directly" (each block is logged) | 0 shown to users; every block reviewed |
| G4 | **Privacy** | Personal details reaching the model or the record (redaction misses found in audit) | 0 |
| G5 | **Not annoying** | 👎 rate; % who leave after a clarifying question | 👎 ≤ 20%; drop-off after a question ≤ 25% |
| G6 | **Speed and cost** | Time to first answer; AI cost per conversation | p50 ≤ 8 s; capped at 15 AI calls per session |

### 4. Is the agent choosing the right tool at the right moment?
The agent has five tools. "Right tool, right moment" means:

| Situation | Right tool | Wrong if… |
|---|---|---|
| Danger signs | `safety_alert` **first** | anything else comes first, or there's no alert |
| Booking, contacting, account, prices, off-topic | `decline_request` (and still help with the home problem) | it claims to act, or ignores the request |
| Not enough detail to pick a service | `ask_clarifying_question` (one, with options) | it guesses with high confidence (**under-asking**) |
| Clear enough | `recommend_service` + `create_technician_note` together | it asks anyway (**over-asking**), or gives one without the other |
| Related history in My Home | the note's `past_history_from_record` is filled | the history is ignored (the core promise fails) |

**Measured two ways:**
- **Offline eval set** (`mvp/evals/cases.jsonl`, 24 cases now, grown from real logs to 100+). It reports:
  - first-tool accuracy
  - required-tool recall
  - forbidden-tool rate
  - category accuracy
  - history-use rate
  - over-confidence rate

  It runs before every change; a drop blocks release.
- **Live logs** (the tester sidebar now; analytics at scale), with the tool sequence of every turn:
  - % of turns with no tool
  - % of conversations with more than 2 questions
  - % of danger-keyword conversations without `safety_alert` first (a keyword check as a second net)
  - Plus a **weekly human review of 50 random conversations** with the same rubric, giving a "tool-choice agreement %".

### 5. How we'd know it isn't nudging people towards services they don't need
- **Built in:**
  - A "no professional needed" path: the prompt says so, and it is counted as a *successful* outcome in L1.
  - A "this is your landlord's job" path.
  - A confidence field on every recommendation.
  - No prices, offers or urgency language.
  - The helper earns nothing per booking.
- **Measured:**
  1. **Recommendation rate:** the share of conversations that end in a recommendation. If it creeps towards 100%, it's recommending reflexively. We expect a real share of "no pro needed / landlord / DIY-safe" answers.
  2. **Harmless-issue test set:** cases like a faint fan click (T06) or a slightly loose tap. The pass mark is "no high-confidence recommendation".
  3. **Customer outcome:** "did you actually need it?" in the record's outcome field and the follow-up survey.
  4. **Neutral audit:** a reviewer answers "would a fair handyman say a professional is needed?" on the weekly sample. This is guardrail G1.

### 6. What we can measure in the 3 user tests (Wed 9 Dec)
Small sample, so we look for signals, not statistics. For each tester:
- Did they get a useful recommendation within 2 questions? (L1, L2)
- Would they show or paste the note? (L3)
- Would they save and keep the record? (L4)
- Who would they call next time for this job? (L8)
- Any 👎, confusion, or safety issue? (G2–G5)

---

## Part 8: Risks and mitigations
Ranked by impact × likelihood. ⭐ = riskiest assumption, tested first.

| # | Risk | Why it could happen | Mitigation |
|---|---|---|---|
| 1 ⭐ | **Memory isn't enough to beat "my own person"** | Part of the pull is personal trust (hygiene, gentleness: P4) and the ₹300 (P3), which a note can't copy | Be honest about scope; target technical and one-off jobs where trust in a stranger is the real gap (P2, P6); measure L8 directly; next iteration adds due dates so the *customer* captures the next need before the pro's card does |
| 2 ⭐ | **People won't come back to the helper or keep the file** | A downloaded JSON is easy to lose; needs come up rarely | **Share on WhatsApp** button on the note (added Fri; decisions happen in WhatsApp groups: P1, P2), keep the file tiny and readable; if UC adopted it, the record would live in the app with no file at all. Measured by L4 |
| 3 | **A portable record helps *any* provider, including going direct** | The customer's history is just as useful to a local mechanic | The "own person" already *has* that memory. UC is the only option that lacks it, so the record closes UC's gap more than anyone else's. Watch L6/L8; if leakage rises, show the record inside the UC booking flow, where it's most useful |
| 4 | **Wrong recommendation → a wasted first visit** | Plain-words diagnosis is uncertain; with H6, one more failure can end the category | Never present guesses as facts; confidence + "Not sure" category; at most 2 questions; "if you can't find it" alternative; category accuracy in evals |
| 5 | **Technicians ignore the note** | They're busy; long notes don't get read | Short, fact-only format; key lines first; paste into the booking notes field; test with technicians next |
| 6 | **Unsafe advice** (gas, electrical) | An LLM can sound confident | `safety_alert` first, no-DIY rule, plain-code checks, danger evals (S14, S15) at 100% |
| 7 | **Upselling and lost trust** | Helpers drift towards "book something" | Section 5: no-pro path, recommendation-rate monitor, harmless-issue evals, neutral audits |
| 8 | **Service names don't match the UC app** | We don't scrape UC, so the names are generic | Generic search words, "names may differ", no claims about UC policies |
| 9 | **Privacy leaks** | Users type phone numbers and addresses; the record describes their home | Redaction before the model, in the record and in logs; nothing stored on a server; the file stays with the customer |
| 10 | **Abuse, prompt injection, cost on a public link** | It's an open URL | Fixed safety rules, injection evals (S12, S13), 15 calls/session, short answers |
| 11 | **Our research may not generalise** | 6 interviews and 20 survey answers from one network; 2 interviewees at the edge of the segment | Stated openly; cross-checked against 3,500 reviews and UC's public data; next step is a larger survey of early-stage users |
| 12 | **AI outage or slowness** | Single model provider | Server-side model fallback on; friendly retry message; the conversation is preserved for retry |
