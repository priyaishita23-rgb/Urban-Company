# MVP test results (Wed 9 Dec 2026)

**What was tested:** the live Home Fix Helper (Streamlit) with 3 testers. Each tester opened the link in tester mode (`?tester=T1/T2/T3`).

> **Update, Sun 13 Dec:** these tests ran on the earlier, slower AI setup (about a minute per answer). The MVP now runs on Groq (Qwen 3.8 27B) and answers in a few seconds, with Gemma kept as the backup. See the "Model" sections in [12-mvp-shell.md](12-mvp-shell.md).

## Honest summary
- **3 sessions were run, but only 1 (T3) was recorded.** The T1 and T2 logs came back empty, most likely because those testers used their own device or the page was reloaded before the log was copied. We have no reliable notes for them, so they are **left out** rather than reconstructed from memory.
- **So this is a smoke test, not evidence of impact.** It shows the core loop works end to end for a real person. It can't show whether people come back.

## T3: what happened
| Time | What happened |
|---|---|
| 16:13:23 | Typed: *"washing machine isn't draining, shows an error"* (the page's own example, word for word) |
| (≈1 min wait) | The helper recommended **Appliance repair → "washing machine repair"** and wrote a **technician note**, with no clarifying question first |
| 16:13:51 | **Saved the note to My Home**, 28 seconds after the answer |
| — | No 👍/👎 given. WhatsApp taps aren't logged, so we can't tell. No observer notes |

**What it suggests (n = 1, so treat it as a signal only):**
- ✅ **The core loop works for a real user:** problem → right service → note → saved to their own record. No safety blocks, no errors.
- ✅ **The note looked worth keeping.** Saving it is the behaviour the feature depends on (Risk #2 in doc 14: "people may not keep the file").
- ⚠️ **The tester used the example text.** It's a sign that coming up with a problem on the spot is hard. Real use starts when something actually breaks, which a lab test can't create.
- ⚠️ **No question was asked about the error code or brand.** For "shows an error", the error code is exactly what a technician needs. The note would be stronger if the helper asked for it (or added "note the error code shown" to the note).

## What we learned about the test method
| Problem | Fix next time |
|---|---|
| Logs only live in the tester's browser tab, so 2 of 3 were lost | Save each tester log on the server, or add a **"Download my test log"** button and copy it before the tab closes |
| WhatsApp taps aren't logged | Log the tap (the link can go through a small redirect that records it) |
| An example prompt was used | Ask testers to describe **a real problem from the last 3 months**, and hide the examples in tester mode |
| ~1 minute per answer on the free AI | **Done (Sun 13 Dec):** switched to Groq's free plan, so answers take a few seconds. Gemma stays as the backup, and the page still warns that a busy moment can take up to a minute |
| No 👍/👎 given | Ask for one at the end of each test ("was this note useful?") |

## Next iteration (from this test)
1. **"Shows an error" → ask for the error code** (or add it as a line in the note to fill in). A one-line prompt rule plus one new eval case.
2. **Tester logging that survives a reload**, plus WhatsApp-tap logging.
3. **A real-need test:** recruit people from the screener who had a home problem in the last month, and walk through it with them.

## What this means for the success metrics (doc 14)
- The leading indicator **"note saved to My Home"** was seen in **1 of 1** recorded sessions. That is directionally positive, but too small to quote as a rate.
- The business metric (another booking within 90 days) **can't be measured in a one-day prototype test**. It needs the holdout test described in doc 14.
