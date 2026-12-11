# 4-Day Sprint Plan

## ⏱️ REVISED SCHEDULE (updated Thu 10 Dec): due **Saturday 12 Dec**

Done so far: the plan, the screener form, the YouTube key, 3,647 items collected (Play Store, App Store, investor docs), and a draft theme codebook from a 370-review read.
This revised schedule replaces the day-by-day tables further down.

### Thu 10 Dec (today)
| Ishita | Claude |
|---|---|
| Review [05-theme-codebook.md](05-theme-codebook.md): merge, rename or drop themes | Build the AI tagging pipeline |
| Label the 20 golden-set items ([11-golden-set.md](11-golden-set.md)), **before seeing the AI's labels** | Build the discovery engine web app (Streamlit) |
| Put the Claude API key + YouTube key in `.env`; create the Reddit app in Chrome if possible | Collect YouTube + Reddit (or the Reddit fallback) as soon as keys exist |
| **Tonight: pick the target segment** (with Claude), using codebook hypotheses + screener answers | Tag everything → counts → opportunity scores (reweighted by star) |
| **Book 5–6 interviews for Friday** (a mix of returners and non-returners, 2+ categories). Ask each person to do a 20-min test on Saturday morning. | Draft the interview guide (`docs/06-interview-guide.md`) |

### Fri 11 Dec
| Ishita | Claude |
|---|---|
| **Interviews 1–6** (30 min each, spread over the day). Send anonymised notes (P1…P6) after each one. | Deploy the discovery engine (link #1); draft the metric tree |
| Evening: synthesis with Claude → **lock the problem statement**, approve the MVP design | Synthesise as notes arrive; build the "validated vs challenged" table; build the MVP |

### Sat 12 Dec (due)
| Ishita | Claude |
|---|---|
| **Morning: 3 MVP tests** (20 min each, real task, think aloud) | MVP live by morning (link #3); quick fixes between tests |
| Afternoon: edit the deck + evidence log in your own words | Draft success metrics, risks, the evidence log (Google Doc) and the 10-slide deck |
| Evening: export the PDF and **submit** | Final check of all links in a logged-out browser |

**If interviews slip:** run at least 5 calls, even 20-minute ones. The brief requires 5–6. A Saturday-morning interview can double as an MVP test for the same person.

---

> The deadline is 4 days away, so this replaces the 5-week timeline in [02-execution-plan.md](02-execution-plan.md).
> The *what* (steps, methods, quality checks) stays the same as in 02. This file changes the *when*, and what we cut to fit.
> **Day 1 = today, Tue 8 Dec 2026 → Day 4 = Fri 11 Dec 2026.** If your 4 days start tomorrow, Saturday becomes a buffer day.

---

## The one rule that makes 4 days possible

**You and I work in parallel the whole time.**
While I build and run the AI engine, you recruit and interview people. While I build the MVP, you finish the interviews. Nobody waits for anyone.

The biggest risk is **not code. It's finding 5–6 interviewees in 2 days.** So recruiting starts in the next hour.

---

## What we cut or simplify (and why it's still OK)

| Original plan | 4-day version | Why it's fine |
|---|---|---|
| 7 kinds of sources, ~5,000 items | **5 kinds of sources, ~2,000–3,000 items**: Play Store, App Store, Reddit, YouTube, UC investor letters. Complaint sites are sampled by hand (~50–100 items) | Still "at scale"; these sources carry most of the signal |
| Separate survey for quiet leavers | **Merged into the screener form.** We add 2 questions about what they did the next time they needed a service | We still get real numbers on quiet leavers, with no extra effort |
| Different tech for engine and MVP | **One stack for both:** Python + Claude API + Streamlit, hosted free on Streamlit Community Cloud | Fastest way to get 2 public links |
| Segment chosen after full analysis | **Segment chosen on Day 2 midday** from early engine results + screener answers | Recruiting broadly on Day 1 keeps our options open |
| Problem locked before any MVP work | **MVP design starts on Day 3 morning** from the strongest hypothesis. The problem is locked after the last interview, before the build is final | The design can still change; the build is short |
| Multiple MVP features | **One core flow**, done well | Mentors test one real task |
| 6 interviews | **5 minimum, 6 if possible** | The brief says 5–6 |

**Not cut (required by the brief):** golden set of 20, 2–3 AI corrections, returners + non-returners, more than one category, 3 MVP user tests, 10-slide deck, all 4 links.

---

## Day by day

### Day 1: Tue 8 Dec (today): Recruit + collect data

| You (Ishita) | Me (Claude) |
|---|---|
| **Next hour:** I draft the screener form questions; you put them into a Google Form and send it to friends, family, cohort, LinkedIn and society/WhatsApp groups. Target: **10–15 sign-ups**. | Set up the repo structure and the data collection code |
| Create accounts and keys: **Claude API key**, **Reddit API app**, **YouTube Data API key**, **Streamlit Community Cloud** (sign in with GitHub). Put keys in a local `.env` file yourself; never paste them in chat. | Collect Play Store, App Store, Reddit, YouTube and investor-letter data; clean it and strip usernames |
| Book interview slots for Day 2 afternoon and Day 3 morning as people sign up | AI "open pass": propose themes from a sample of ~300 items |
| **Evening (~45 min):** review the proposed themes → final codebook. **Hand-label the 20 golden-set items before seeing the AI's labels.** | Draft the interview guide as `docs/04-interview-guide.md` |

**End of Day 1:** data collected, codebook agreed, golden set labelled, screener live, interviews being booked.

### Day 2: Wed 9 Dec: Analyse + choose + start interviews

| You | Me |
|---|---|
| **Morning (~1 hr):** review engine results with me → **choose target segment + opportunity** (Checkpoint 3) | Tag all items, run counts and opportunity scores, and do the bias checks (with/without 1-star reviews, quiet-leaver signals) |
| Pick the 5–6 interviewees that best fit the segment (mix of returners and non-returners, more than one category) | Compare the golden set with the AI → agreement % + failures |
| **Afternoon: interviews 1–3** (30–35 min each). Send me anonymised notes (P1, P2…) right after each one. | Draft the metric tree (`docs/05-metric-tree.md`) |
| Note anything the AI got wrong → correction log | **Deploy the Discovery Engine** to a public link (deliverable #1) |

**End of Day 2:** engine live, segment chosen, 3 interviews done, metric tree drafted.

### Day 3: Thu 10 Dec: Finish interviews + define problem + build MVP

| You | Me |
|---|---|
| **Morning: interviews 4–6** | Synthesise interviews 1–3; build the "validated vs challenged" table |
| Ask each interviewee: *"Can you try a small tool tomorrow for 20 min?"* (we need 3 testers) | Draft the MVP design from the strongest hypothesis (1 page, for you to approve) |
| **Midday (~1 hr):** synthesis session with me → **lock the problem statement** (`docs/06-problem-definition.md`) | Add interviews 4–6 to the synthesis |
| **Approve the MVP design** | **Build the MVP** with its guardrails + an agent test set (~20 cases) |
| Evening: try the MVP yourself on a real task, and list anything that breaks | **Deploy the MVP** to a public link (deliverable #3), check it works on mobile |

**End of Day 3:** problem locked, MVP live, 3 testers booked for Day 4 morning.

### Day 4: Fri 11 Dec: Test + package + submit

| You | Me |
|---|---|
| **Morning: 3 user tests** (20–25 min each): a real task, they think aloud while using it | Quick fixes between tests; write up test findings (`docs/07-user-testing.md`) |
| Review the success metrics + risks drafts | Draft success metrics (`docs/08-success-metrics.md`) + risks (`docs/09-risks.md`); run the agent test set → right-tool % |
| **Afternoon:** finalise the Evidence Log in Google Docs ("anyone with link can view") from my draft | Draft the Evidence Log content (`docs/10-evidence-log.md`) and the 10-slide deck |
| Edit the deck story in your own words → export the PDF | Final check of both links in a logged-out browser |
| **Evening: submit** | |

---

## Your time commitment

| Day | Roughly |
|---|---|
| Day 1 | 3–4 hrs (form, accounts, codebook review, golden-set labelling) |
| Day 2 | 4–5 hrs (decision meeting, 3 interviews, notes) |
| Day 3 | 4–5 hrs (3 interviews, synthesis, MVP review) |
| Day 4 | 5–6 hrs (3 tests, deck, evidence log) |

---

## What could break this plan, and the backup

| Risk | Backup |
|---|---|
| Not enough interviewees by Day 2 | Recruit wider on Day 1 (10–15 people). Accept short 25-min calls. Run interviews in parallel with the Day 2 morning analysis. |
| Interviewees don't fit the chosen segment | Choose a segment that's broad enough to match who signed up (the screener tells us this on Day 2 morning) |
| An API key or data source is blocked or slow | Drop that source and note it in the Evidence Log; the other sources still give enough volume |
| MVP not ready by Day 3 night | Cut it down to the single most important step of the flow; polish matters less than it working |
| No time for MVP fixes after testing | Record the changes as "next iteration" in the deck; the brief asks for that anyway |

---

## Decisions locked for the sprint (unless you say otherwise)

- **Anchor month:** August 2026
- **Survey:** merged into the screener
- **Stack:** Python + Claude API + Streamlit (Streamlit Community Cloud hosting)
- **Raw data and interview notes are never committed to the repo**, whether it's public or private
