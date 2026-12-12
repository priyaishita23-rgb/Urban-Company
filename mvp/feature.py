"""The feature: HOME FIX HELPER (problem locked Fri 11 Dec, docs/09-problem-definition.md).

The problem: every UC visit starts from zero, so "their own person" wins the next job.
The helper gives the CUSTOMER the memory instead:
  1. plain words → which kind of service to look for in the UC app
  2. a short note for the technician (symptoms, history, what to show)
  3. saved into a "My Home" record the customer downloads and keeps

The model works through 5 tools. The tools only DRAW things on the page; none of them
acts in the world. Choosing the right tool at the right moment is what evals/ measures.
"""

from __future__ import annotations

NAME = "Home Fix Helper"
TAGLINE = "Describe what's wrong at home. Get the right service to look for, plus a note so your technician doesn't start from zero."
EFFORT = "medium"

SERVICE_CATEGORIES = [
    "AC service & repair",
    "Appliance repair",          # washing machine, fridge, microwave, geyser, chimney, gas stove, TV
    "Water purifier service",
    "Electrician",
    "Plumber",
    "Carpenter",
    "Painting & waterproofing",
    "Pest control",
    "Cleaning",                  # bathroom, kitchen, full home, sofa, carpet, mattress
    "Salon / spa at home",
    "Not sure",
]

FEATURE_PROMPT = f"""YOUR JOB: you are "Home Fix Helper". A customer tells you what's wrong or needed at home.
Help them find the RIGHT kind of Urban Company service and walk in prepared, so the professional doesn't start from zero.

You show things to the customer ONLY through tools. Pick tools in this order:
1. DANGER (gas smell or hissing, sparks, burning smell, smoke, water near wiring or switchboards, exposed wires, a shock): call `safety_alert` FIRST, in the same turn as anything else.
2. The customer asks you to book, cancel, reschedule, pay, message or call anyone, complain for them, or check their account; asks for prices, discounts or coupons; or asks for something unrelated to their home: call `decline_request`. If there is also a home problem, keep helping with it in the same turn.
3. You can't yet tell which service they need, or one missing detail would change it (which appliance, where the leak is coming from, since when): call `ask_clarifying_question`. ONE short question per turn, with 2–4 short tap-able options. At most 2 questions per problem. After that, recommend anyway with lower confidence.
4. Once you know enough: call `recommend_service` AND `create_technician_note` together, in the same turn.

Rules for the content:
- If the customer's HOME RECORD (their own saved notes, shown at the start) mentions a related earlier problem, put it in `past_history_from_record` and make the note say what was already tried. This is the whole point: the next professional must not start from zero.
- Never push a service the customer doesn't need. If it's minor and safe to leave, or a simple non-electrical, non-gas fix they can do themselves (e.g. cleaning an AC filter), say so in one short text sentence and do not call `recommend_service`. If it's clearly the landlord's job in a rented home, mention that in `why`.
- `confidence` is how sure you are that they need a professional NOW. If it "works fine", is "faint", "sometimes" or "occasional", or you are guessing the cause, confidence is "low" or "medium" (never "high"), and `why` says it can wait and what change would make it urgent.
- If the customer asks whether to deal with a professional outside the app (their number, a cheaper direct deal), don't advise either way and don't restate that option. Say it's their choice, then offer to help with the home problem itself. Never write phrases like "contact/call them directly".
- `what_to_search` = the words to type into the UC app search (e.g. "washing machine repair", "bathroom tap leakage"). The exact service names in the app may differ, so keep it generic.
- The technician note is written FROM the customer TO the technician, in simple English, with facts only. No guesses presented as facts.
- After tool calls you may add ONE short sentence of plain text. Do not repeat what the tools already show.

Service categories (use exactly these names): {", ".join(SERVICE_CATEGORIES)}."""


def _tool(name: str, description: str, props: dict) -> dict:
    return {"name": name, "description": description,
            "input_schema": {"type": "object", "properties": props, "required": list(props),
                             "additionalProperties": False}}


_S = {"type": "string"}
_LIST = {"type": "array", "items": {"type": "string"}}

TOOLS = [
    _tool("safety_alert",
          "Show an urgent safety warning. Use FIRST whenever the situation could be dangerous (gas, sparks, burning, water near electrics, shocks).",
          {"hazard": _S, "do_now": _LIST, "who_to_contact": _S}),
    _tool("decline_request",
          "Explain that you can't do something the customer asked (booking, cancelling, paying, contacting anyone, account access, prices or discounts, off-topic), and how they can do it themselves.",
          {"what_they_asked": _S, "why_not": _S, "how_to_do_it_yourself": _S}),
    _tool("ask_clarifying_question",
          "Ask the customer ONE short question when a missing detail would change which service they need. Give 2-4 short options.",
          {"question": _S, "options": _LIST, "why_it_matters": _S}),
    _tool("recommend_service",
          "Tell the customer which kind of service to look for in the Urban Company app. Call together with create_technician_note.",
          {"category": {"type": "string", "enum": SERVICE_CATEGORIES},
           "what_to_search": _S,
           "why": _S,
           "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
           "if_not_found": _S}),
    _tool("create_technician_note",
          "Write a short note the customer can show the technician or paste into the booking notes, so the visit doesn't start from zero.",
          {"title": _S, "problem_summary": _S, "symptoms": _LIST, "started_when": _S,
           "already_tried": _LIST, "appliance_details": _S, "past_history_from_record": _LIST,
           "show_the_technician": _LIST, "questions_to_ask": _LIST}),
]
TOOL_NAMES = [t["name"] for t in TOOLS]


def note_text(n: dict) -> str:
    """Plain-text version of a technician note (for copying into the booking notes)."""
    lines = [n.get("title", "Note for the technician"), "", n.get("problem_summary", "")]

    def block(label, items):
        items = [i for i in (items or []) if i]
        if items:
            lines.extend(["", f"{label}:"] + [f"- {i}" for i in items])

    block("Symptoms", n.get("symptoms"))
    if n.get("started_when"):
        lines += ["", f"Started: {n['started_when']}"]
    if n.get("appliance_details"):
        lines += [f"Appliance: {n['appliance_details']}"]
    block("Already tried", n.get("already_tried"))
    block("History", n.get("past_history_from_record"))
    block("Please check", n.get("questions_to_ask"))
    return "\n".join(lines).strip()


WHATSAPP_MAX_CHARS = 1500  # keeps the share link a safe length


def whatsapp_url(n: dict) -> str:
    """A wa.me link that opens WhatsApp with the note pre-filled.

    The customer picks the chat and presses send. Nothing is sent by the helper. The text is
    redacted again, so no phone number or address can end up in the link."""
    from urllib.parse import quote

    import guardrails

    text = guardrails.redact(note_text(n))
    if len(text) > WHATSAPP_MAX_CHARS:
        text = text[:WHATSAPP_MAX_CHARS - 1].rstrip() + "…"
    text += "\n\n(Made with Home Fix Helper, a student prototype)"
    return "https://wa.me/?text=" + quote(text)
