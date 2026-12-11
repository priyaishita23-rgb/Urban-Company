# Parts 3–4: Interview Synthesis and Problem Definition (LOCKED, Fri 11 Dec)

*Respondents are anonymised (P1–P6). Quotes are paraphrased from the interviewer's debriefs. Raw notes are kept offline.*

## 1. Who we interviewed
Segment: **early-stage UC customers (1–3 lifetime bookings)**, recruited through the screener survey (28 responses, 20 usable).

| P# | Anchor category | City | Household | Total UC bookings | Booked again ≤90 days? |
|---|---|---|---|---|---|
| P1 | Regular home cleaning | Delhi | Flatmates | 3 | No |
| P2 | Gas stove repair | Ranchi (Tier 2) | Joint family | 1 (+1 redo) | No |
| P3 | Water purifier service | Delhi | Family with kids | 3–4 | Yes |
| P4 | Salon at home | Bengaluru | Alone | 3–4 | Yes |
| P5 | Home cleaning | Pune | Family, 2 young kids | 2–3 | Yes |
| P6 | Electrician (emergency) | Hyderabad | Flatmates | 1 | No |

Coverage: 3 returners + 3 non-returners · 5 categories · 5 cities · total bookings recorded for everyone. P3 and P4 sit at the upper edge of the segment.

## 2. What we believed vs what we found
| # | Belief going in (from the discovery engine) | Verdict | What the interviews showed |
|---|---|---|---|
| H1 | Early customers have no new need within 90 days | ❌ **Challenged** | 0 of 6 lacked needs. P6 ticked "haven't needed any service" on the survey but described **four** needs: maid, landlord's plumber, and two small jobs put off. Small needs are **absorbed or postponed**, not absent |
| H2 | UC isn't thought of for other categories | ⚠️ Partly | Everyone thought of UC, but as the app for **urgent, one-off, technical, verified** jobs (P1, P6) |
| H3 | Professionals pull customers off-platform | ✅ **Validated** | Both direct cases were **offered by the professional at packing-up, citing commission** (P3, P4). The pull was being known, more than the ~₹300 saving |
| H4 | Customers can't tell what to book | ✅ Validated | P2: repair labels "too technical to guess" → generic check-up → wrong diagnosis twice |
| **H5** | *(new)* Customers leave UC for a job once they have **"their own person"** who knows their home; they stay where they don't | ✅ **6 of 6 consistent** | Left: society cleaner (P1), area gas mechanic (P2), the RO tech (P3), the beautician (P4). Stayed: no verified local option with kids (P5); new to the area (P6) |
| **H6** | *(new)* One bad visit is forgiven; a second failure ends UC for that job | ✅ 3 cases | P5 stayed after one failure; P6 said so directly; P2 left after two |

## 3. Patterns
1. **Each UC visit starts from zero.** "I don't have to explain my brow shape or wax temperature every single time" (P4). "He already knew our purifier model" (P3). "The same senior technician who already knew the history" (P2).
2. **The next job is captured outside UC:** at packing-up by the pro (P3, P4), in WhatsApp groups (P1, P2), via the landlord or watchman (P6).
3. **Events and urgency trigger bookings** (5 of 6): landlord visit, stove down, guests, family function, moving, sparking switchboard.
4. **What UC still owns:** verification, safety tracking, warranty and receipt, fixed prices, no haggling, reliable slots.
5. **Known leak we won't solve:** itemised vs package pricing loses large or routine cleans (P1, P5). Pricing is out of scope.

## 4. Problem statement (LOCKED)
> **Early UC customers (1–3 bookings) don't stop needing home services. They stop needing *UC*, because every UC visit starts from zero.** They can't describe the problem the way the app does, and nothing about their home or past fixes carries to the next professional. So the next job goes to **"their own person"**: a local helper, the landlord's plumber, or the professional's personal WhatsApp.

**Where it sits in the metric tree (docs/08):** mainly **C1/C2** (losing to the same pro directly or to a local helper), plus **B3** (knowing what to book), which drives the first-fix failures that end a category (H6).

**Why this problem:**
| Test | Result |
|---|---|
| Size | The strongest pattern in the interviews (6/6); the "attached to a person" and "off-platform" themes in reviews; UC itself tracks disintermediation |
| Customer-side? | ✅ The customer keeps the memory; UC's systems and pros aren't touched |
| Within the rules? | ✅ No discounts or pricing, no pro management, no booking, messaging or account actions |
| Asked for by users? | ✅ P2 (history + pre-visit diagnosis), P3 and P4 (being known) |

**Honest limits:** a customer-kept record cuts the "explain every time" cost, but it can't copy personal trust in one individual (P4). It doesn't fix price-led losses (P1, P5).

## 5. What we will build (MVP direction)
**Home Fix Helper**: an AI assistant the customer uses *before* booking:
1. Describe what's wrong in plain words (or Hinglish) → it asks 1–2 questions if needed → it says **which kind of service to look for** in the UC app.
2. It writes a short **note for the technician** (symptoms, when it started, what was tried, appliance details, what to show) that the customer can show or paste into the booking notes.
3. The note is saved to **"My Home" record**, a file the customer downloads and keeps. Next time, the helper uses that history, so the next professional doesn't start from zero.

**Next iteration (not in this MVP):** due dates for predictable jobs (filter change, AC before summer), based only on the customer's own record.
