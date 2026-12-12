# Part 2: Breaking Down the Business Metric (Metric Tree)

*Draft v1, Fri 11 Dec. Engine numbers get filled in after AI tagging; interview findings after synthesis.*

## 1. The metric, exactly
**90-day repeat rate = customers in the anchor cohort who complete another counted booking within 90 days ÷ all customers in the anchor cohort.**

| Part | Definition (from the brief) | Our choice |
|---|---|---|
| Anchor month | Pick one month | **August 2026** (window closes end of November, so it's fully observable by now) |
| Cohort | Every customer whose **first completed booking that month** is in a core category, counted once | InstaHelp anchors excluded |
| Counts as a return | **Any** later completed booking, **any category** (InstaHelp included), within 90 days of the anchor | Same category *or* a new one |
| Doesn't count | Redos, warranty claims, bookings that end in a refund | Cancelled bookings never "complete" either |

*Example:* Riya gets a bathroom deep clean on 5 Aug (anchor). A salon booking on 20 Sep counts. A redo of the cleaning on 8 Aug doesn't. Nothing until 10 Nov → she's a non-returner.

## 2. Context from public data (what "normal" looks like)
| Fact | Number | Source |
|---|---|---|
| Share of NTV from retained (repeat) users, India consumer services | 72.1% (FY22) → 82.0% (FY25) → **84.9% (H1 FY26)**; 84.2% (9M FY26) | Q2 FY26 letter p.18; Q3 FY26 letter p.18 |
| Spend per transacting user ÷ average order value | ₹4,079 ÷ ₹1,336 ≈ **3 bookings per customer per year** (FY25) | Q3 FY26 letter p.15; Q2 FY26 letter p.7 |
| Where growth is expected to come from | "predominantly from higher **transaction frequency**" | Q3 FY26 letter, p.15 |
| UC on going direct to the pro | "exists to some extent but has been steadily declining" | Q2 FY26 letter, p.18 |
| UC on smaller cities | "The next lever is **repeat behaviour**" | Q2 FY27 letter, p.9 |

**Inference:** about 3 bookings a year averages to ~0.75 per 90 days. But repeat users bring in ~85% of value, so that average is pulled up by heavy users. For a typical early customer (1–3 bookings, our segment), the chance of another booking within 90 days is likely well under half. *This is an estimate from public data; UC's real number isn't public.*

## 3. The tree
A customer only returns if **all four** things happen in the 90 days after the anchor:

```
90-DAY REPEAT RATE
│
├── A. A NEW NEED COMES UP (within 90 days)
│     ├── A1  Same-category need comes round again (salon ~4–6 wks, cleaning, pest ~3 mo, AC ~6 mo)
│     ├── A2  A different need appears (repair, seasonal AC, festival cleaning, moving, guests)
│     └── A3  Need is NOTICED AND ACTED ON now, not postponed  ← "fan not needed in winter"
│
├── B. URBAN COMPANY COMES TO MIND FOR THAT NEED
│     ├── B1  UC is remembered at the moment of need (app still installed, front of mind)
│     ├── B2  UC is seen as the place for THIS kind of job (not "the cleaning app")
│     └── B3  Customer knows WHAT to book (can name the problem / service)  ← "nobody could find the issue"
│
├── C. URBAN COMPANY IS CHOSEN OVER THE ALTERNATIVES
│     ├── C1  vs the same professional directly (off-platform)
│     ├── C2  vs a local provider / society WhatsApp / family & friends
│     ├── C3  vs another app
│     ├── C4  vs doing it yourself / not doing it
│     └── shaped by: trust from the last visit (quality, cancellations, support), perceived value, slot availability
│
└── D. THE BOOKING COMPLETES AND COUNTS
      ├── D1  Not cancelled (by the customer or the pro)
      └── D2  Not a redo / warranty claim / refund
```

## 4. Every box: can we move it, how do we measure it, what does the evidence say?
*Controllability = can a **customer-side** product move it **within the rules** (no discounts, pricing, memberships, pro pay/management changes; no booking, messaging or acting on the account).*

| Box | Controllable? | How we can measure it (customer-side / public only) | Evidence so far |
|---|---|---|---|
| **A1** recurring same-category need | Partly: can help people *notice* due dates, can't create need | Survey/interview: "when did you next need X?"; category cadence | Most "rebooked" answers come from salon and cleaning anchors (R10, R18, R19 cleaning; R21 salon) |
| **A2** different need appears | No (life events), but it can be *anticipated* | Interview timeline (section E: "everything since") | 6 of 20 say "haven't needed anything since" |
| **A3** need acted on, not postponed | **Yes**: reminders, "is it worth fixing now?" help | Survey: "put it off"; interviews | R09: fan postponed till summer. Reviews theme R5 "need is rare/reactive" |
| **B1** UC remembered | **Yes** | Interview: "did UC cross your mind?"; uninstall mentions in reviews | R20 uninstalled the same day; reviews: "installed the app again after 6 months" |
| **B2** UC seen as right for *this* job | **Yes**: show what else UC covers, in context | Interview: "what is UC *for*?"; cross-category share in survey | Reviews: returners describe UC as "for everything" (R8); one-timers as a one-job tool |
| **B3** knows what to book | **Yes**: help describe the problem → the right service | Interview: "how did you pick the service?" | R13: two visits, nobody diagnosed the gas stove → went to neighbours. Reviews theme R7 |
| **C1** vs same pro directly | Partly: can't change pro rules; can make on-app value visible | Survey option "contacted the same professional directly" | **2 of 20**, and both times the *pro* offered it (R12, R24). UC says it's declining |
| **C2** vs local / neighbours | Partly | Survey options; interviews | 2 of 20 (R22 "prices high", R13) |
| **C3** vs another app | Partly | Survey option | 4 of 20 (R02, R10, R19, R20; mostly after a poor job or for price) |
| **C4** DIY / not doing it | Partly | Survey option | 1 of 20 |
| Trust from last visit (quality, cancellations, support) | **No / low**: mostly operations and pro management | Reviews: E1–E7 themes | Large share of 1–2★ reviews; R20 "wrong pro, couldn't cancel, support didn't work" |
| Perceived price / value | **Off-limits** (no pricing or discount changes) | Survey reasons | R19, R22 cite price |
| **D1/D2** completion, no redo/refund | **No** from the customer side | Reviews E1 (cancellations), E6 (warranty) | Out of scope for the solution |

**Survey snapshot (n = 20, self-selected, multi-select):** the next time a need came up → UC again 7 · nothing needed yet 6 · another app 4 · same pro directly 2 · put off 1 · neighbours/WhatsApp 1 · local provider 1 · DIY 1. *Small and not representative: used for direction, not for sizing.*

## 5. Splits that change the picture (Layer 2)
| Split | What we expect | Why it matters |
|---|---|---|
| **Category frequency**: high (salon, cleaning) vs low (AC, appliance repair, carpentry, painting, pest) | High-frequency anchors return naturally via **A1**. Low-frequency anchors depend on **A2 + B2/B3**: a *different* need has to be routed to UC | Our segment's anchors are mostly low-frequency (electrician, plumber, purifier, carpenter, painting, appliance) |
| **Tenure**: 1st booking vs 2–3 vs habit | Habit users already return; the cliff is after booking 1–3 | Hence the locked segment (1–3 bookings) |
| **City tier** | Smaller cities have fewer services available ("base service SKUs"), so B2 (UC for more jobs) is weaker | UC itself names repeat behaviour as the next lever there |
| **Household**: family with kids / joint family vs alone / flatmates | Families have more and more varied needs (A2 ↑) but also more local contacts (C2 ↑). Flatmates/renters may defer to the landlord | Interviews will test this |

## 6. What the product can't change (and won't try to)
- **Whether a need exists.** We must not push services people don't need. This becomes a **guardrail metric** in Part 7.
- **Price, discounts, memberships**: off-limits.
- **Pro quality, cancellations, pay, availability**: operations and supply, not customer-side.
- **Seasonality** (AC in summer, painting before Diwali): we can only time help around it.

## 7. Where the biggest leaks are (to be confirmed by the engine and interviews)
| Rank | Leak | Why it's a top candidate | Fits the rules? |
|---|---|---|---|
| **1** | **A3 + B1: the need is there but isn't acted on, or UC isn't remembered** | Largest group in the survey (6–7 of 20); the most common "nothing went wrong" pattern in reviews; customer-side and fully within the rules | ✅ |
| **2** | **B2 + B3: UC isn't seen as the place for this job, or the customer can't tell what to book** | Explains why low-frequency anchors don't turn into a *different* booking; R13 is a clean example | ✅ |
| 3 | C1: the pro pulls the customer off-platform | Real (2 of 20, UC tracks it), but the cause is on the pro side, and the rules stop us changing pro management | ⚠️ Partly |
| — | Quality / cancellations / price | Big in 1★ reviews but not controllable from the customer side within the rules | ❌ |

**Engine cross-check (Sat 12 Dec, 3,500 reviews tagged by Gemma 4; 2,344 long enough to read):**

| Theme | Reviews | Share at the real star mix | Opportunity score |
|---|---|---|---|
| R5 need is rare / reactive | **0** | 0% | 0.00 |
| R7 doesn't know what service they need | 7 | 0.1% | 0.05 |
| R8 UC is the default for any home need (returners) | 40 | 4.7% | **1.96** (2nd overall) |
| R3 pulled off-platform | 7 | 0.1% | 0.01 |
| R4 local provider is good enough | 56 | 0.7% | 0.40 |
| *For scale:* E2 support is a bot / can't reach a human | 514 | 9.9% | 3.75 (1st) |
| *For scale:* E1 cancellations / no-shows | 647 | 11.4% | 1.63 |

**What this means, in plain words:**
- **Reviews barely show the quiet leaks.** People who simply never needed UC again (R5) or didn't know what to book (R7) don't write app reviews, so the engine finds almost none. Reviews are dominated by loud problems: cancellations, support bots, prices.
- **That's why the survey and interviews carry leaks 1–2.** In the survey, "no need yet" was the second-biggest answer (6 of 20), and all 6 interviews fit H5: people leave UC for a job once they have "their own person" who knows their home, and stay where they don't.
- **R8 supports the direction.** The returners' pattern ("whenever I have any problem at home, I know I can simply book") ranks 2nd and is almost always "nothing went wrong" (36 of 40). It's the habit we want first-time customers to form.
- **Limitation:** an R5 count of zero may partly be the model under-using that label. The 20-item golden set (Ishita's labels vs the AI's) checks this.

**Interview check (fill after Friday):** which of leaks 1–2 shows up more, and in which categories?
