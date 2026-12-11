# Theme Codebook (Draft v1, for Ishita to review)

> **What this is:** the fixed list of tags the AI will use to label every review and post.
> **How it was made:** the "open pass". Claude read **370 reviews** in full: 300 random (50 per Play Store star rating, 1★–5★, plus 50 App Store reviews) and 70 picked by keyword because they mention coming back, local providers, the same professional, competitors and so on. Sample file: `data/interim/open_pass_sample.jsonl`, which is not committed.
> **Your job:** merge, rename or drop themes, and flag anything that feels wrong. Then this becomes v2 and gets frozen for tagging.

---

## The most important finding from the open pass

**App-store reviews are written at the moment of service, not in the weeks after it.** Almost all 370 reviews describe the booking or service day (it was cancelled, the person was late, the support bot was useless, the price was high). Very few describe **what happened the next time the home needed something**, which is exactly the moment our metric depends on.

So:
1. Reviews are good evidence for **why people leave loudly** (bad experiences).
2. They are weak evidence for **why people drift away quietly** (nothing went wrong, but they never came back).
3. That gap has to be filled by Reddit and YouTube (people asking "who do you use for X?"), the screener survey (Q6–Q7), and the interviews.

This goes into the evidence log as a known limitation of the source, and it's a strong point for the deck.

---

## Tag group A: What the item is about (pick 1 primary + up to 2 secondary)

### Themes that explain a quiet "didn't come back" (our focus)

| Code | Theme | What it looks like in customers' words (paraphrased) | Seen in open pass |
|---|---|---|---|
| **R1** | **Attached to a person, not the platform** | "She is really good, I'll call her again"; "for any future work, you are the only one I will call"; "I keep trying to book him again but he's never available" | Common in 4★–5★ |
| **R2** | **Can't get the same professional again** | The app reassigns the pro; "won't send people we prefer"; an extra fee for a "preferred" helper; a good pro "never available" | Common |
| **R3** | **Pulled off-platform** | The pro asks to come "on a personal basis"; the technician promotes their own private services; the customer pays the pro directly | Occasional, but UC itself tracks this ("disintermediation", Q3 FY26 letter) |
| **R4** | **Local provider is "good enough"** | "Service good but rate is high, go for local"; "local electrician charges 150"; "local technicians respond the same day" | Common, mostly repairs |
| **R5** | **Need is rare or reactive** | "Will book again as needed"; "installed the app after 6 months because I wanted my AC serviced, then uninstalled" | Occasional, but probably big among quiet leavers |
| **R6** | **Menu doesn't fit the need** | No single-bathroom option; minimum order value; can't customise; missing a common fix (fan capacitor); "add floor-only cleaning" | Common |
| **R7** | **Doesn't know what service they need** | "UC should recommend what cleaning would suit me"; the technician finds new issues on site | Occasional, but a sharp signal |
| **R8** | **UC is the default for everything** (returner pattern) | "Any issue at home, I call UC"; "integral part of our life, any service we look for, they have it"; "new city, UC makes it easy" | Common in 5★ |
| **R9** | **Switched to a competitor app** | Snabbit, "other app", Pronto | Common, almost all InstaHelp |

### Experience problems (context: these make loud leavers)

| Code | Theme | Looks like | Seen in open pass |
|---|---|---|---|
| **E1** | Cancellations, no-shows, "no professional available" | Last-minute cancels, auto-reschedules, a slot only 2–4 days later | **Very common** |
| **E2** | Support is a bot, no human | "Ria", AI chat "in a loop", no phone number | **Very common** |
| **E3** | Price and fees | Platform fee, surge or slot fees, rising prices, minimum order, "3× market rate" | **Very common** |
| **E4** | Extra charges or upselling at home | Quote goes up on site, gas refill pushed, parts overpriced | Common (repairs, AC) |
| **E5** | Work quality | Incomplete, rushed, stains left, scope disputes | Common (cleaning) |
| **E6** | Fix didn't last / warranty friction | Same AC issue again, can't claim warranty, "warranty over in 24 hrs" | Common (AC, appliances, pest control) |
| **E7** | Rating pressure | Pros ask for 5★; ratings affect pricing or availability | Occasional |
| **E8** | App bugs | Location stuck, crashes, payment options | Occasional |
| **E9** | Native product issues (water purifier, lock) | Installation, filters, service visits | Common, but **out of scope** (a product, not a service) |
| **P1** | Positive service experience, no reason given | "Excellent service, on time, polite" | Very common in 5★ |
| **X** | Not about a UC customer experience | Partner complaints, other apps, spam | Rare |

---

## Tag group B: Return signal (pick 1)

| Code | Meaning |
|---|---|
| `returned` | Has booked UC more than once ("regular customer", "20 bookings", "using for 3 years") |
| `will_return` | Says they'll book again |
| `wont_return` | Says they'll stop, uninstalled, or "never again" |
| `switched` | Names what they moved to (local, same pro directly, competitor) |
| `unknown` | Can't tell |

## Tag group C: Alternative used or named (pick all that apply)
`local_provider` · `same_pro_direct` · `competitor_app` (name it) · `own_maid_or_bai` · `diy` · `family_neighbour_group` · `none`

## Tag group D: "Nothing went wrong" flag
`yes` = the person didn't return or is drifting away **even though the service itself was fine** (e.g. R1–R7 with a good experience). This is the most important tag for the brief.

## Tag group E: Context (only when mentioned)
- **Category:** cleaning · AC · plumbing · electrician · carpenter · appliance repair · pest control · salon/spa (women) · salon/massage (men) · painting · **InstaHelp** (tagged separately: it's excluded as an anchor, but it *can* count as a return booking) · Native product · other
- **City or tier:** metro / tier 2 / named city
- **Household:** working professional · family with kids · booking for parents/elderly · new to city · living alone
- **How they found UC:** friend/colleague · ad · search · society camp · other

---

## Early patterns worth testing (hypotheses, not findings yet)

1. **People are loyal to a person, not to UC.** Happy customers talk about "her" and "him", not the app. When that person can't be rebooked, or offers to come directly, the reason to open UC disappears, even though nothing went wrong. *(R1 + R2 + R3)*
2. **For rare needs (AC, repairs, pest control), UC is a one-off tool, not a habit.** People install it, use it, uninstall it, and for the next need the cheaper or faster local option wins. *(R4 + R5)*
3. **Returners think of UC as "the place for any home problem"; one-time users think of it as "the AC people" or "the cleaning people".** *(R8 vs the rest)* → Do one-time users even know what else UC does, or when their home will need it next?
4. **Customers often don't know what service they need**, so the menu feels like a mismatch (wrong pack, minimum order, surprise scope). *(R6 + R7)*

Interviews and Reddit should confirm or kill these.

---

## Known limits of this draft
- English reviews only; a few Hindi or Hinglish ones were read but not sampled on purpose.
- Many reviews are about **InstaHelp** (quick housekeeping), which is excluded as an anchor booking. We tag it separately so it doesn't drown out the core categories.
- Theme frequencies above are rough impressions from reading. Real counts come from the tagging step, reweighted by the true star mix.
