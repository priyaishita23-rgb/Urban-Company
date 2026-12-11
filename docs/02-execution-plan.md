# Execution Plan: Step by Step

> How we get from "nothing built" to the 4 deliverables. Read with [01-project-explained-simply.md](01-project-explained-simply.md).
> Nothing gets coded until you approve this plan.
>
> ⏱️ **Timeline update:** the deadline is 4 days away. The schedule we're following is [03-four-day-sprint-plan.md](03-four-day-sprint-plan.md). This file still describes *what* each step involves.

---

## The big picture

```
Step 0  Set up + start recruiting interviewees        (starts now, runs in the background)
Step 1  Build the AI Discovery Engine                 ─┐
Step 2  Break down the metric (metric tree)            ├─ Weeks 1–2
Step 3  Pick target segment + opportunity             ─┘
Step 4  User interviews (5–6)                         ── Weeks 2–3
Step 5  Define the problem                            ── Week 3
Step 6  Design + build + deploy the MVP               ── Weeks 3–4
Step 7  Test the MVP with 3+ users                    ── Week 5
Step 8  Success metrics + risks                       ── Week 5
Step 9  Package deliverables (deck, evidence log)     ── Week 5
```

**Default timeline: about 5 weeks.** If your deadline is shorter, we squeeze Steps 1–3 and 6. Interviews can't be squeezed much, because they depend on other people's calendars.

Each step ends with a **checkpoint**: you review the output and say "go" before we move on.

---

## Who does what

| You (Ishita, the PM) | Me (Claude, builder + analyst) |
|---|---|
| Recruit and run interviews | Write all the code (data collection, AI pipeline, MVP) |
| Hand-label the 20-item golden set **before** seeing the AI's labels | Run the analysis and draft the findings |
| Make the decisions: segment, problem, solution | Suggest options with evidence, and point out weak spots |
| Correct the AI when it's wrong (this goes in the Evidence Log) | Keep a running log of every correction |
| Own the story in the deck | Draft slides, charts and docs for you to edit |
| Run the MVP user tests | Fix the MVP between test sessions |

The PM thinking has to be yours, since mentors will question you on it. I do the heavy lifting.

---

## Step 0: Set up and start recruiting (Day 1–2, then ongoing)

**Why first:** finding the right interviewees is the slowest part of the whole project.

**Recruiting**
1. Write a short **screener form** (Google Form, about 6 questions, no personal details):
   - Have you completed a UC booking in the last 6 months? Which category?
   - Did you book UC again within 90 days of it? (Yes / No / Not sure)
   - Roughly how many UC bookings have you made in total?
   - City, and household type (living alone / with flatmates / family / with parents, etc.)
   - How did you first hear about UC?
   - OK to do a 30–40 min call? OK to try a prototype later?
2. Share it in your college cohort, friends, family, LinkedIn, and housing-society or WhatsApp groups.
3. Aim for **10–12 sign-ups** so you can pick the best 5–6 (a mix of returners and non-returners, more than one category).

> ⚠️ **Timing rule:** to know whether someone "didn't return within 90 days", their booking must be **at least 90 days old**. Today is 8 Dec 2026, so non-returners should have booked between roughly **June and early September 2026**.

**Choosing the "anchor month"**
The brief says "pick a month". We don't have UC's internal data, so this mostly frames our story and our interview window. **Recommendation: August 2026.** Its 90-day window closes at the end of November, so the outcome is fully known, and it fits inside the "last 6 months" interview rule.

**Accounts and setup**

| Need | For what | Who |
|---|---|---|
| Claude API key (Anthropic Console) | AI tagging inside the discovery engine and the MVP | You create it, then add it locally yourself. Never paste it in chat |
| Reddit API app (free) | Reading Reddit posts the allowed way | You create it, I wire it up |
| YouTube Data API key (free, Google Cloud) | Reading YouTube comments | You create it, I wire it up |
| Streamlit Community Cloud or Vercel (sign in with GitHub) | Hosting the public links | You sign in, I deploy |
| Google Docs | Evidence Log ("anyone with link can view") | You |

**Repo layout (planned)**
```
docs/               all .md files (plans, findings, problem definition, interview guide)
discovery-engine/   data collection + AI analysis + the testable web app
mvp/                the product we build in Step 6
data/               collected public data (raw data is NOT committed: it contains usernames)
deck/               slide drafts + final PDF
```

> 🔒 **Privacy:** interview notes use codes (P1–P6), never names, phones or addresses. Public data is stripped of usernames before analysis.

✅ **Checkpoint 0:** screener is live, accounts are ready, anchor month is agreed.

---

## Step 1: Build the AI Discovery Engine (Week 1–2)

Think of it as an assembly line with 6 stations.

### 1a. Collect (only public and permitted sources)

| Source | How (the allowed way) | Target volume |
|---|---|---|
| Play Store reviews | Public review listings | ~2,000 |
| App Store reviews | Apple's public reviews RSS feed | ~500 |
| Reddit (r/bangalore, r/mumbai, r/delhi, r/pune, r/hyderabad, r/india, etc.) | Official Reddit API; search "urban company", "urbanclap", "plumber", "maid", "AC service" and similar | ~1,000 posts + comments |
| YouTube comments | Official YouTube Data API on UC, cleaning and AC-service videos | ~500–1,000 |
| Trustpilot / consumer complaint forums | Public pages, checked against each site's rules first; we sample by hand if a site doesn't allow automated reading | ~200–300 |
| UC shareholder letters + earnings-call transcripts | Public PDFs from UC's investor-relations page | All available |
| Other (Twitter/X, Quora, blogs) | Perplexity-style search and manual sampling, since the X API is paid | Small sample |

**Total target: about 4,000–5,000 pieces of text.** This number goes in the Evidence Log.

### 1b. Clean
Remove duplicates, non-English spam and off-topic posts (Reddit is noisy). Strip usernames. Keep the date, source, star rating and city (if mentioned).

### 1c. Find themes (two passes)
1. **Open pass:** the AI reads a random sample of about 300 items and proposes themes freely ("forgot UC does other services", "found a local guy through the professional", "service is once a year"…).
2. **You review** the themes, then merge, rename and drop them. This becomes our **codebook**: a fixed list of tags.

### 1d. Tag everything
The AI tags each item with the codebook (we use a cheaper, faster Claude model here):
- **Journey stage:** deciding to book / during service / right after / later need / re-booking
- **Category:** cleaning, AC, plumbing, electrician, salon, pest control, appliances…
- **Returned?** returned / didn't return / switched away / unknown
- **Reason in their own words** + the theme it maps to
- **Alternative used:** local provider, the same professional directly, neighbour or family, WhatsApp group, did it themselves, nothing
- **"Nothing went wrong" flag:** didn't return even though the service was fine ← the most important tag
- **City, household type, how they found UC** (when mentioned)

### 1e. Count and compare (go beyond sentiment)
- How often each theme appears, overall and by category, city and household
- **Opportunity score** for each theme, e.g. *how often it appears × how strongly it links to not returning × whether we're allowed to fix it (customer-side, no discounts)*
- Pull data points from UC's shareholder letters to put things in context, e.g. the repeat share, or which categories are frequent and which are rare

### 1f. Handle the two biases (the brief asks for this explicitly)

| Bias | What we do about it |
|---|---|
| **Angry people post more** | Analyse complaints separately from neutral and positive content. Give extra weight to non-complaint sources, e.g. Reddit "recommend me a plumber" threads, where people talk normally rather than angrily. Report theme shares **with and without** 1-star reviews. |
| **Quiet leavers leave no trace** | Look for **indirect signals**: "used UC once, now I just call my local guy", "who do you use for X?" threads that don't mention UC, "didn't know UC does Y". Then deliberately include **non-returners in interviews** and, optionally, a short survey (see below). |

> **Optional, strongly recommended:** a 2-minute Google Form survey to 30–50 UC users ("Did you book again? If not, what did you do when you next needed a service?"). It gives real numbers on quiet leavers, which public posts can never give.

### 1g. Make it testable (the "link" deliverable)
A simple public web page where a mentor can:
- See the dashboard: sources, volumes, themes and opportunity scores, filterable by category and city
- **Ask questions** ("Why do AC-service customers not come back?") and get answers that cite real quotes
- See how the pipeline works (one diagram)

**Tech we'd use:** Python + Claude API for the pipeline, and a **Streamlit** app (free hosting on Streamlit Community Cloud) for the link.

### 1h. Quality checks (feeds the Evidence Log)
1. **Golden set:** you pick about 20 items and **label them yourself first**, then we compare with the AI. We report the agreement rate (e.g. "17 of 20 match on theme") and explain each miss.
2. **Correction log:** every time you reject or fix an AI output (a wrong theme, an over-confident claim, a made-up pattern), we note what, why and what we changed. We need 2–3 good examples.
3. **Spot check:** before we trust any finding, we read 10 random items behind it.

✅ **Checkpoint 1:** the engine is live at a link, the top themes are ranked, and the golden-set results are in.

---

## Step 2: Break down the metric (Week 2, alongside Step 1)

We build a **metric tree** in two layers.

**Layer 1: the funnel a customer goes through after the first booking**
```
% who complete another booking within 90 days
 = Had another need in 90 days?                  (need arises)
 × Thought of UC for that need?                  (UC is remembered and seen as the place for it)
 × Chose UC over alternatives?                   (vs local guy, direct contact with the pro, family)
 × Booking got completed? (not cancelled/refunded)
```

**Layer 2: split each part by**
- **Same category vs a different category** (rebooking the AC service vs trying salon for the first time)
- **Category frequency:** frequent (salon, cleaning) vs rare (AC, pest control, appliance repair)
- **City and household type**

For each box we mark:
- **Can the product change it from the customer's side?** (Yes / Partly / No)
- **How we'd measure it without UC's data:** interviews, survey, public posts, shareholder letters
- **What the discovery engine says about it**

The boxes that are **big, fixable and backed by evidence** are where we look for opportunities.

✅ **Checkpoint 2:** the metric tree is agreed, with the top 2–3 "leaky" boxes highlighted.

---

## Step 3: Pick the target segment and opportunity (end of Week 2)

Score the 3–4 candidate opportunities in a simple table:

| Opportunity | How often it appears (engine) | Impact on the metric (tree) | Fixable from the customer's side, within the rules? | Strength of evidence | Total |
|---|---|---|---|---|---|

Pick **one segment + one opportunity**, e.g. "working couples in metro cities whose first booking was a rare-need service (AC), and who don't think of UC for other needs". (This is only an example. The real one comes from the data.)

We write down our **hypotheses** now, so the interviews can confirm or challenge them.

✅ **Checkpoint 3:** segment + opportunity + hypotheses chosen. Pick interviewees from the screener to match.

---

## Step 4: User interviews (Weeks 2–3)

**Method:** a semi-structured, 30–40 minute call using a **"timeline" approach**: walk through what *actually happened* from the booking until today, rather than asking "would you…?" questions. Real past behaviour is more reliable than opinions.

**Who:** 5–6 people from the chosen segment. At least 2 returners and at least 2 non-returners, covering more than one category. Note each person's **total UC bookings**.

**Interview guide** (I'll write it in full as `docs/04-interview-guide.md`). Sections:
1. The trigger: how did you decide you needed this service, and why UC? How did you first find UC?
2. The service day and right after: what happened, and what did you expect next?
3. Since then: what else has your home needed? Walk through each one: who or what did you turn to?
4. The return decision: what made you book again, or what stopped you?
5. Your general style: do you plan home services, react when something breaks, or avoid them?

**Rules:** get consent to take notes or record. **Don't** collect screenshots, invoices, addresses or phone numbers. Use codes P1–P6.

**Making sense of it:**
- Fill one summary card per person, then group the quotes into themes (affinity mapping)
- Build a **"validated vs challenged" table**: each discovery-engine hypothesis → what the interviews said. Mentors look hard at this.

✅ **Checkpoint 4:** interview synthesis done, and we know which hypotheses survived.

---

## Step 5: Define the problem (Week 3)

One-page problem statement in `docs/05-problem-definition.md`:
- Target segment
- The journey moment we're solving for
- The product outcome we want to move (a box from the metric tree)
- **Root cause** (not "bad experience", not "needs a discount")
- Current workarounds
- Why it matters to users
- Why it matters to UC (link it to the 84% repeat value)
- **How our thinking evolved:** Metric → Outcomes → AI Discovery → Interviews → Problem

✅ **Checkpoint 5:** problem statement locked. **This is the last step before any MVP code.**

---

## Step 6: Design, build and deploy the MVP (Weeks 3–4)

1. **Design (no code):** the one job the user hires it for, the main user flow, and what the AI is allowed and not allowed to do.
2. **Decide the form:** likely a small **AI agent in a web app** that works only from what the customer types plus public info. Part 7 asks whether the agent "chooses the right tool at the right moment", so an agent with a few clear tools fits well.
3. **Hard guardrails built in:** never books anything, never messages UC or professionals, never touches the account, never scrapes UC, and never pushes services the user doesn't need.
4. **Build** a small, polished version 1. A few things that work well beat many half-built features.
5. **Test set for the agent:** about 20–30 example situations with the "right" tool and answer written down, so we can measure whether it picks correctly (this is needed for Part 7).
6. **Deploy** on a public link (Vercel or Streamlit Cloud) and check it on mobile.

✅ **Checkpoint 6:** the MVP is live, and you've tried it yourself on a real task.

---

## Step 7: Test the MVP with users (Week 5)

- **3+ people** from the target segment (ideally interviewees who agreed to come back)
- Give them a **real task** from their own life, and ask them to think aloud while using it
- Track: did they finish the task? where did they get stuck? would they use it again? did anything feel pushy?
- Write up what we learned and a "next version" change list. Small fixes can be made between sessions.

✅ **Checkpoint 7:** test write-up done.

---

## Step 8: Success metrics and risks (Week 5)

**Metrics** (`docs/08-success-metrics.md`)
- **Main metric:** the 90-day repeat %
- **Leading indicators:** early signals the MVP moves, e.g. how many people use it after a booking, and the share who act on a genuinely needed next service
- **Guardrails:** cancellations, refunds, complaints, "this felt pushy" feedback, and bookings people later regret
- **Agent quality:** right tool chosen % (from the Step 6 test set), and how often the AI says "you don't need anything right now" when that's the truth
- A definition and the reason for each one

**Risks** (`docs/08-risks.md`): the top 5–6 risks for *our* solution, each with a mitigation, e.g. "users don't come back to the tool", "AI gives wrong maintenance advice", "it feels like marketing".

✅ **Checkpoint 8:** metrics and risks agreed.

---

## Step 9: Package the deliverables (end of Week 5)

| Deliverable | What we do |
|---|---|
| **AI Discovery Engine link** | Final check that it works logged-out, on mobile, and for a stranger |
| **AI Evidence Log** | One Google Doc set to "anyone with link can view": sources and volumes, the golden set (20 items, agreement %, failures), and 2–3 corrections with reasons |
| **MVP link** | Final check: a stranger can complete a real task without help |
| **10-slide PDF deck** | See the slide plan below |

**10-slide plan**
1. The metric and its breakdown (metric tree)
2. How the discovery engine works (**the required 1-slide explanation**)
3. Discovery engine findings (top themes, with numbers)
4. User research (method, who, key insights, validated vs challenged)
5. Target segment and why we chose it
6. Root cause and problem definition (+ how our thinking evolved)
7. Solution rationale (why this, why not alternatives, how it stays within the rules)
8. MVP + user testing (screens, what users did, what we'll change)
9. Success metrics (main, leading, guardrails, agent quality)
10. Risks and limitations

**Final dry run:** a friend who knows nothing about the project tries both links and reads the deck. Fix whatever confuses them.

---

## Decisions we need from you before starting

1. **Your deadline.** It sets the real timeline; 5 weeks is the default above.
2. **Anchor month.** Recommended: August 2026.
3. **Claude API budget.** The bulk tagging uses a cheap model; I'll estimate the cost before running anything large.
4. **Optional survey:** yes or no. It helps a lot with the "quiet leavers" bias.
5. **Repo visibility:** public or private? If public, we must be extra careful that no raw data or interview notes get committed.
