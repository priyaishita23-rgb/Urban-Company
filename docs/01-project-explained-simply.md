# The Project, Explained Simply

> This is a plain-language explanation of [00-assignment-brief.md](00-assignment-brief.md). No solution and no code yet. Those come after we agree on the plan.

---

## 1. The story in one paragraph

Someone books a cleaner or an AC service on Urban Company (UC). The job goes fine, they pay, and they get on with life. Some of them come back and book again soon. Many never do. **UC doesn't know why.** You play the Product Manager whose job is to find out why people don't come back (even when nothing went wrong), and then build something that helps more of them come back.

---

## 2. The one number we are trying to move

**"Out of all new customers in a month, what % book another service within 90 days?"**

How it's counted, using an example:

| Rule | What it means |
|---|---|
| Pick a month, e.g. March | We look at customers whose **first completed booking** that month was in a core category (cleaning, AC, plumbing, salon and so on). |
| That first booking is the **anchor booking** | It's day 0 of the 90-day clock. Each customer is counted only once. |
| InstaHelp is excluded | Quick housekeeping bookings don't count as the anchor. |
| "Came back" = any **completed** booking within 90 days, in **any** category | Got AC serviced in March and booked a salon visit in May? That counts. |
| These do **not** count as coming back | Redos, warranty claims, and bookings that ended in a refund. |

Why UC cares: repeat customers bring in about **84%** of UC's money (net transaction value).

---

## 3. The rules (what we are NOT allowed to do)

- ❌ No discounts, coupons, or memberships
- ❌ No price changes
- ❌ No changes to what professionals earn or how they're managed
- ✅ The solution must work **from the customer's side**

And the thing we build later (the MVP):
- ❌ Must not book anything for the customer
- ❌ Must not message UC or the professionals
- ❌ Must not touch the customer's UC account
- ❌ Must not scrape UC's app or website
- ✅ Can only use what the customer tells it plus public information

**So "give them a coupon" is off the table.** We have to find a real reason people don't return and fix *that*.

---

## 4. The 8 parts, in simple words

### Part 1: Build an AI "listening machine" (Discovery Engine)
Build an AI system that reads thousands of public comments about home services in India:
Play Store and App Store reviews, Reddit (city subs like r/bangalore, r/mumbai, r/delhi), Trustpilot and complaint sites, YouTube comments, social media, and UC's own public investor letters and earnings calls.

It shouldn't just say "60% are negative." It should find **patterns** like:
- When do people decide they need a service?
- After the job, what did they expect next?
- When they needed help again, who did they call? (UC, the local guy, a neighbour, a WhatsApp group?)
- In their own words, why did they or didn't they book again?
- Does this change by category, city, or type of household?

**Two traps it must handle:**
1. **Angry people post more.** Happy or neutral people rarely write reviews, so public data looks more negative than reality.
2. **People who quietly left are invisible.** Someone who just never opened the app again leaves no review. We have to find indirect signs of them, e.g. Reddit posts asking "anyone know a good local plumber?"

The engine needs to **count and compare** opportunity areas ("theme X shows up in 18% of posts about not returning"), not just summarise.

### Part 2: Break the number into smaller pieces (Metric Tree)
"% who come back in 90 days" is too big to act on directly. We split it into steps a customer has to go through. Here's an **example only** (we'll build the real one from evidence):

```
Came back within 90 days
 ├─ Did they have another need in those 90 days?     (a pipe leaked, festival cleaning, AC season)
 ├─ Did they think of UC when the need came up?      (or did they forget UC does that?)
 ├─ Did they choose UC over the alternatives?        (local guy, building's handyman, a friend's referral)
 └─ Did the booking actually get completed?          (slots, availability, cancellations)
```

Then we ask: which of these can the **product** change from the customer's side, and which can't it? (For example, we can't make someone's pipe break.)

### Part 3: Talk to real people (5–6 interviews)
AI findings are only guesses until real people confirm them. Interview **5–6 people** who:
- Booked UC in the **last 6 months**
- Are a **mix**: some booked again within 90 days, some didn't
- Together cover **more than one service category**
- For each person, note **how many UC bookings they've made in total**

Ask about the whole story: why they booked, how they found UC, what happened after, what they needed since and who they called, and what would have brought them back.

⚠️ **Don't collect** screenshots, invoices, addresses, phone numbers, or any personal documents.

### Part 4: Write down the real problem
Using the AI findings and the interviews, clearly state:
- **Who** we're solving for (target segment)
- **Which moment** in their journey
- **What outcome** we want to change
- **The root cause**: the real *why*
- **What people do today instead** (workarounds)
- **Why it matters** to the customer and why it makes money sense for UC

🚫 Not allowed as the answer: "they had a bad experience" or "they need a discount." The interesting question is **why people don't return even when everything went well.**

Also show the journey of our thinking: **Metric → smaller outcomes → AI findings → interviews → final problem**, including where the interviews **disagreed** with the AI.

### Part 5: Build and launch the MVP
Build a small, working AI product that solves that problem. It could be an app feature mock, an AI agent, a workflow, or a standalone web experience. It must be **live on the internet** so mentors can open it and try a real task.

### Part 6: Test it with real users
Go back to **at least 3** people from the target group. Have them use the MVP on a real task, then write down what worked, what confused them, and what we'd change next.

### Part 7: Define success (metrics)
- **Main metric:** the 90-day repeat %
- **Leading indicators:** early signals that move before the main metric does
- **Guardrails:** things that must *not* get worse, e.g. people booking services they don't need, complaints, or cancellations
- **Agent quality:** does the AI pick the right action at the right moment?
- **Proof we're not pushy:** how we'd know we aren't nudging people into unneeded services

### Part 8: Risks
Why might this fail? List the biggest risks for *our* solution and how we'd reduce each one.

---

## 5. What we hand in (4 things)

| # | Deliverable | Format | What's inside |
|---|---|---|---|
| 1 | **AI Discovery Engine** | Link | A working link where someone can test the listening machine, plus 1 slide in the deck explaining how it works |
| 2 | **Deck** | PDF, **10 slides** | Metric tree, AI findings, interviews, target segment, root cause, why this solution, MVP and testing, success metrics, risks |
| 3 | **Live MVP** | Link | Public, anyone can use it |
| 4 | **AI Evidence Log** | Link to one doc, viewable by anyone with the link | Which sources and how many posts were analysed; a **"golden set" of about 20 posts you labelled yourself** and how often the AI agreed with you (and where it got it wrong); **2–3 times you corrected or rejected the AI**, and why |

---

## 6. Things worth knowing before we plan

1. **The order matters.** AI discovery → metric tree → interviews → problem → MVP → user tests. Each step feeds the next, so we can't build the MVP first.
2. **Interviews take calendar time.** Finding 5–6 people who used UC in the last 6 months (a mix of returners and non-returners) is the slowest part and depends on you, not on code. **Start recruiting early.**
3. **You'll come back to the same people.** Part 6 needs at least 3 users from the target group, so ask interviewees up front if they'd try the MVP later.
4. **The golden set is manual work by you.** You hand-label about 20 posts so we can check the AI's accuracy. That's what makes the evidence log credible.
5. **Only public, permitted data.** No logging into UC to scrape. Use official or allowed ways to read reviews, Reddit and so on.
6. **"Nothing went wrong, they still didn't return"** is the heart of this project. Likely areas to explore (to be proven, not assumed): people forget UC offers other services, the need doesn't come up, the local person is "good enough", or they don't know when the next service is due.

---

## 7. What happens next
1. You read this and tell me if anything is unclear.
2. We make a **step-by-step execution plan** (tools, timeline, who does what), saved as a new file in this `docs/` folder.
3. Only after the plan is agreed do we start building.
