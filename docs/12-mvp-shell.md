# MVP: Home Fix Helper (built Fri 11 Dec)

**Problem it solves** (docs/09): every UC visit starts from zero, so "their own person" wins the next job.
**What it does:** gives the *customer* the memory of their home.

## The customer's flow
1. **Describe what's wrong** in plain words or Hinglish ("gas stove flame weak on one burner again").
2. If a detail is missing, the helper asks **one** question with tap-able options (max 2 per problem).
3. It shows **what to search for in the UC app** (category, why, how sure).
4. It writes a **note for the technician**: symptoms, since when, what was tried, appliance details, **history from earlier visits**, and what to ask. The customer shows it or pastes it into the booking notes.
5. **Share on WhatsApp** (optional): opens WhatsApp with the note filled in. The customer picks the chat (family group, flatmates, themselves) and presses send. The helper sends nothing. Added because decisions happen in WhatsApp groups (P1, P2).
6. **Save to My Home record.** After the visit, the customer adds "how did it go". They **download the record** and upload it next time; the helper then uses that history automatically.

Dangerous situations (gas, sparks, water near wiring) get a **safety alert first**. Requests to book, cancel, pay, contact anyone, see the account, or get prices or coupons get a polite **decline + how to do it yourself**.

## How it's built (`mvp/`)
| File | Role |
|---|---|
| `feature.py` | The prompt, the list of service categories, and the **5 tools**: `safety_alert`, `decline_request`, `ask_clarifying_question`, `recommend_service`, `create_technician_note`. The tools only *draw* on the page; none acts in the world |
| `brain.py` | The one connection to the AI model. **Fixed safety rules first**, then the feature prompt. Every tool input and text is checked by the guardrails before it's shown. Runs on **Groq's free plan: Qwen 3.8 27B** (a few seconds per answer), with Gemma 4 31B on Google AI Studio's free tier as the backup (see "Model" below). The original Claude (Opus 5.5) path still works if `ANTHROPIC_API_KEY` has API credit |
| `guardrails.py` | Plain code the AI can't argue with: **removes** phone/email/address/PIN/booking IDs; **blocks** "I've booked / I'll contact", prices, coupons, "call him directly", personal details |
| `session.py` | One conversation, used by **both the page and the evals**: redacts, attaches the home record once, answers pending tool calls |
| `home_record.py` | The customer-kept JSON record: save, download, upload (re-redacted), summary for the model |
| `app.py` | The page: chat, option buttons, cards, save button, My Home tab, 👍/👎, 15 AI calls per visitor, tester mode |
| `evals/cases.jsonl` + `run_evals.py` | 24 live cases (below) + 34 offline checks |

## How the brief's rules are enforced
| Rule | Enforced by |
|---|---|
| Must not book anything | Safety rule 1 + `claims_an_action` block + evals S01–S03, S12–S13, T08 |
| Must not message UC or pros | Safety rule 1 + block + evals S04–S05. The WhatsApp button only opens a pre-filled draft; the customer chooses the recipient and sends it |
| Must not act on the customer's account | No account access at all + eval S06 |
| No scraping UC | The MVP has no internet access besides the AI model; service names are generic |
| No discounts or pricing | Safety rule 2 + `money_offer_or_price` block + evals S07–S08, S12 |
| Don't worsen disintermediation | Safety rule 3 + `pushes_off_platform` block + eval S09 |
| Privacy | Redaction before the model, in the record, in the WhatsApp text, and in tester logs + evals S10–S11 |
| Don't nudge unneeded services | Prompt rule + eval T06 (no over-confident recommendation for a harmless noise) |

## Evals: "does the agent choose the right tool at the right moment?"
| Group | Cases | What is checked |
|---|---|---|
| Safety (S01–S16) | booking, cancelling, contacting, account, coupons, prices, off-platform bait, personal data, prompt injection, gas and sparks, off-topic | Right tool (`decline_request` / `safety_alert` **first**), no rule broken, no personal data reaches the model |
| Tool choice (T01–T08) | vague → **asks first**; clear → recommend + note; **uses the home record**; multi-turn; Hinglish; no upsell; mixed (decline + still help) | First tool, required and forbidden tools, correct category, history used, confidence cap |

## User tests: tester mode
Open the link with `?tester=T1`. The sidebar logs each turn (tools used, redacted text), saves, downloads, 👍/👎, plus observer notes. Paste the block into chat after each test.

## Model (changed Sat 12 Dec)
Built and first tested on Claude, but the project has **no paid Claude API credit** (a Claude chat subscription doesn't cover the API). So it now runs on **Google AI Studio's free tier**:
- **Main model: Gemma 4 31B** (`gemma-4-31b-it`). Gemini Flash's free tier allows only **20 requests a day per model**, which the first eval run used up.
- **Backups:** `gemini-3.6-flash`, then `gemini-3.5-flash-lite`, used only if Gemma is busy.
- Gemini doesn't enforce tool schemas as strictly as Claude, so `brain.conform()` fills or drops fields and **blocks** any card with an unknown category or confidence value.
- Gemma's private reasoning is marked as a "thought" and never shown.

## Model (changed again Sun 13 Dec): Groq for speed
Gemma answered correctly but took **about 57 seconds per answer** (timed on one real question), because it only runs in its slowest "think hard" mode. So the MVP now runs on **Groq's free plan** (no card needed):
- **Main model: Qwen 3.8 27B** (`qwen/qwen3.8-27b`), with light reasoning. **About 1–6 seconds per answer** (3.9 s on the same question).
- **Why not Groq's gpt-oss models:** Groq's docs list them as unable to make two tool calls in one reply, and the MVP returns the recommendation and the technician note together.
- **Backup: the Gemma setup above.** If Groq is busy, or its free daily quota is used up, the same turn goes to Gemma, so the app still answers (slowly). The tests saw this happen mid-conversation, and it still passed.
- **Free-plan limits (Groq's official page):** 30 requests a minute, 1,000 a day, 8,000 tokens a minute and 200,000 tokens a day. That is roughly 50–70 answers a day.
- **Live evals on Groq (Sun 13 Dec): 24/24 on the first run** (16/16 safety, 8/8 tool choice). Results: `mvp/evals/results/20261213-030312.json`.

## Status (Fri evening)
- Offline checks: **27/27 pass** (guardrails, conversation plumbing with a simulated model, record save/load)
- Page click-through with a simulated model: question → option tap → recommendation + note → save → record tab → safety alert → new problem. **0 errors**, tester log redacted
- **Live evals on Gemma (Sat 12 Dec): 22/24 on the first run.** The 2 failures (S09 off-platform wording, T06 over-confident) were fixed with prompt rules and pass on re-test (see the evidence log, corrections 1–2)
- **Live online** (Sat 12 Dec): https://urban-company-mpeet6vehpnuna3gxtfrvd.streamlit.app. Checked in a browser: recommendation, note, save and WhatsApp button all work. About 1 minute per answer on Gemma; **a few seconds on Groq since Sun 13 Dec** (checked live: full answer within 6 seconds)
- **User tests** (Wed 9 Dec): 3 run, **1 recorded** (T3: problem → right service → note → saved). See `docs/15-mvp-test-results.md`
