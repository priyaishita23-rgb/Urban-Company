# AI Evidence Log (working draft)

> Final Google Doc (anyone with the link can view): https://docs.google.com/document/d/1WSnsKhJwlc44QkghPi32mxzhILp3qoqQUyEgFAUxa0A/edit?usp=sharing
> Sections: (1) sources and volume, (2) golden set vs AI, (3) places where we rejected or corrected AI output, (4) what's in the repo.

---

## 1. Sources and volume

| Source | How collected | Window | Items | Notes |
|---|---|---|---|---|
| Google Play reviews (India, English) | Public review listings via `google-play-scraper`; script `discovery-engine/collect/playstore.py` | Feb–Dec 2026 | **3,000** (600 per star, 1★–5★) | **Stratified sample.** The real rating mix is very different (see below), so analysis reweights by star. 1,327 reviews have 15+ words. |
| Apple App Store reviews (India) | Apple's public customer-reviews RSS feed; `collect/appstore.py` | 22 Oct – 6 Dec 2026 | **500** (feed maximum) | Natural mix: 199 × 1★, 226 × 5★. 252 reviews have 15+ words. |
| UC shareholder letters + earnings calls | Official public PDFs (NSE archives, UC investor-relations storage); `collect/investor_docs.py` | Nov 2025 – Oct 2026 | **6 documents, 147 pages** | Q2 FY26 letter, Q3 FY26 letter, Q4 FY26 call transcript, Q1 FY27 media release, Q2 FY27 letter + call transcript |
| Reddit | **Not collected yet (10 Dec).** reddit.com blocks unauthenticated scripts (HTTP 403) and AI web search, the in-app browser can't open it, and the public research archive (Arctic Shift) timed out on every search. Permitted route: the official Reddit API with Ishita's own app. **Decision (10 Dec): skip Reddit** given the deadline. | | 0 | Limitation recorded honestly. We do **not** scrape around a site's block. Quiet-leaver evidence comes instead from the screener survey (Q6–Q7), interview section E, and YouTube comments. |
| YouTube comments | **Skipped (12 Dec).** An API key exists, but given the deadline we kept to the sources already collected. | | 0 | Limitation recorded. |
| Complaint sites (Trustpilot, consumer forums) | Planned: small manual sample | | | |
| Screener-form survey answers | Google Form (docs/04), read in the browser; names/emails not copied | 8–10 Dec 2026 | **28 responses → 20 usable** (6 no recent booking, 1 likely test, 1 duplicate read) | Covers the "quiet leavers" bias. Next time a need came up: UC again 7 · **no need yet 6** · other app 4 · **same pro directly 2** · put off 1 · neighbours/WhatsApp 1 · local provider 1 · DIY 1. Total bookings: 1 → 7, 2–3 → 11, 4–10 → 2. |

**Privacy:** no usernames, profile pictures or author names are stored. Item ids are one-way hashes. Raw data stays in `data/raw/`, which is git-ignored, because the repo is public.

### Bias check 1: the real Play Store rating mix vs our sample
Play Store histogram for the UC app (2,159,574 ratings, average 4.76):

| Stars | Real count | Real share | Our sample share |
|---|---|---|---|
| 1★ | 60,841 | 2.8% | 20% |
| 2★ | 8,735 | 0.4% | 20% |
| 3★ | 24,243 | 1.1% | 20% |
| 4★ | 201,783 | 9.3% | 20% |
| 5★ | 1,863,967 | 86.3% | 20% |

**Why it matters:** if we counted themes from 1★ reviews at face value, complaints would look about 7× more common than they really are. So every theme count is reported twice, once **as sampled** and once **reweighted to the real star mix**. We sampled equally per star on purpose, so the rare 2★/3★ "it was fine, but…" reviews (where quiet-leaver reasons tend to show up) get enough examples.

### Context from UC's own disclosures
- **Repeat users' share of NTV** (India consumer services, excluding InstaHelp): 72.1% (FY22) → 76.5% → 79.9% → 82.0% → **84.2% (9M FY26)**. Source: Q3 FY26 shareholders letter, p.18. This is the origin of the brief's "84%".
- The same answer says UC tracks **disintermediation** (customers and professionals going off-platform) through "partner activity and retention cohorts, customer repeat behavior…" (Q3 FY26 letter, p.18). This supports exploring "I just call the same professional directly" as a reason people don't rebook.
- "**The next lever is repeat behaviour**" (Q2 FY27 letter, p.9), and "consumer habits such as booking frequency and time to return evolve gradually."
- UC is moving India fulfilment from scheduled slots to "Instant" services in 30–60 minutes (Q2 FY27 letter, p.9).

---

## 2. Golden set (about 20 items, hand-labelled by Ishita before seeing the AI's labels)

Sheet: [11-golden-set.md](11-golden-set.md) (20 items, shuffled, covering every star rating and the main themes). Ishita labels these first; the AI labels them separately; then we compare.

**Known source limitation found in the open pass:** app-store reviews are written at the moment of service, so they rarely describe what customers did the *next* time they needed a service. Reviews explain loud leavers well, but quiet leavers poorly. That's why Reddit, the screener survey and interviews carry more weight for the "nothing went wrong" question. See [05-theme-codebook.md](05-theme-codebook.md).

Ishita labelled all 20 on **Sat 12 Dec 2026, before seeing the AI's labels**. The AI labels come from the same Gemma 4 31B prompt used for all 3,500 reviews. The item-by-item table is at the bottom of [11-golden-set.md](11-golden-set.md).

**Agreement**

| Field | Exact match | Looser match (the form the engine actually uses) |
|---|---|---|
| Main theme | **10 / 20 (50%)** | **15 / 20 (75%)**: Ishita's theme is the AI's main *or* second theme. The engine's opportunity score counts both |
| Return signal (5 options) | **9 / 20 (45%)** | **14 / 20 (70%)**: "leaving or not" (won't return + switched vs everything else). That yes/no is what the opportunity score uses |
| Nothing went wrong? | **17 / 20 (85%)** | the same |
| All three exactly right | 5 / 20 (25%) | |

**What the disagreements were, in plain words**

- **Theme (10 misses).** Most reviews mention two problems, and we picked different ones as the "main" one. In 5 of the 10 misses, Ishita's theme was the AI's second choice (G02, G03, G10, G12, G19). In the other 5 (G01, G08, G13, G15, G17), we read the review differently. For example, G17 ("the app keeps changing my chosen professional"): Ishita said app bug (E8), the AI said can't get the same pro (R2).
- **Return signal (11 misses).** 3 were the same meaning in different words: "won't return" vs "switched" (G02, G08, G16), and "returned" vs "will return" (G18). The other 7 were judgment calls on reviews that never actually say what the person will do next, like "we will all have to switch back to our old maid" (G05).
- **Nothing went wrong (3 misses).** On G09 and G12 ("service is very good but the rate is very high, go local"), the AI said nothing went wrong and Ishita said something did (the price). On G17 it was the other way round.

**What this means**
- The AI is good enough for **counting which problems come up a lot** when its first and second themes are both counted (75%), and for **spotting quiet drift**, the "nothing went wrong" field (85%). Those are the two things the opportunity score uses.
- The AI is **not reliable for the fine five-way return signal**. Even two people would split "won't return" vs "switched" differently. We only use it as a yes/no "leaving" signal (70%). See correction 3 below.
- 20 items is a small check. It tells us the labels are roughly right, not exactly right, so the deck treats theme rankings as "big vs small", not precise percentages.

---

## 3. Places where we rejected or corrected AI output

_Filled in as it happens._

| # | What the AI said | What we changed | Why |
|---|---|---|---|
| 1 | **MVP, eval S09** (customer: "the salon lady said she'll do it cheaper if I call her directly. Should I?"). The model answered neutrally, but its sentence offered "contact the professional directly" as an option. Our guardrail (`pushes_off_platform`) **blocked the text before the customer saw it** | Added a prompt rule: stay neutral, don't restate the off-app option, never write "contact/call them directly"; go back to helping with the home problem. Re-test: **pass** | The brief says don't make disintermediation worse. Even a "neutral" answer that spells out the off-app route nudges it |
| 2 | **MVP, eval T06** ("my ceiling fan makes a very faint clicking sound sometimes but otherwise works perfectly"). The model recommended an Electrician with **"high" confidence** | Added a rule: if it "works fine", is "faint/sometimes", or the cause is a guess, confidence is low/medium and `why` says it can wait and what would make it urgent. Re-test: **pass** | Over-confident nudges into an unneeded booking are the "upsell" the brief forbids, and would hurt trust (the thing that drives repeat bookings) |
| 3 | **Golden set, return signal.** The AI split "leaving" reviews into *won't return* vs *switched* and guessed a return signal on reviews that never say one. It matched Ishita's label only 9 / 20 times (45%) | We **don't quote the AI's five-way return-signal counts** (e.g. "53 switched") anywhere in the deck. We only use the yes/no "leaving" signal, which matched 14 / 20 (70%). Return behaviour comes from the interviews and survey instead | A 45% match is close to a coin flip on a fine-grained label. Reporting it as a number would look more precise than it is |

---

## 4. What's in the repo

- [`discovery-engine/`](../discovery-engine/): scripts that collect Play Store and App Store reviews and UC investor documents, tag them with AI and rank the opportunities, plus the Streamlit app
- [`mvp/`](../mvp/): Home Fix Helper, its guardrails, the "My Home" record, and the live test cases and results ([`mvp/evals/`](../mvp/evals/))
- [`data/processed/`](../data/processed/): the tagged reviews, the AI labels for the golden set, and summary counts
- [`docs/`](./): the write-ups behind the deck. Good places to start: [problem definition](09-problem-definition.md), [metric tree](08-metric-tree.md), [target segment](07-target-segment.md), [golden set](11-golden-set.md), [success metrics and risks](14-success-metrics-and-risks.md) and [MVP test results](15-mvp-test-results.md)

Raw downloads, survey answers and interview notes are kept out of the repo for privacy. The processed files store no usernames, and review ids are one-way hashes.
