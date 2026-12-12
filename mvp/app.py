"""Home Fix Helper: MVP page (Streamlit). Run locally:  .venv/bin/streamlit run mvp/app.py

Tester mode for Saturday: open the link with ?tester=T1 (T2, T3…). The sidebar then records
what happened in that session (redacted text only) so it can be pasted into chat.
"""

from __future__ import annotations

import json
import time

import streamlit as st

import brain
import feature
import guardrails
import home_record
import session

MAX_AI_CALLS = 15  # per browser session, keeps cost predictable on a public link

st.set_page_config(page_title=f"{feature.NAME} (prototype)", page_icon="🏠", layout="centered")

tester = st.query_params.get("tester", "").strip()[:12]
ss = st.session_state
ss.setdefault("calls", 0)
ss.setdefault("events", [])
ss.setdefault("convo", session.Conversation())
ss.setdefault("chat", [])        # what's drawn: {"role": "user", "text"} or {"role": "assistant", "turn": Turn}
ss.setdefault("record", home_record.empty())
ss.setdefault("saved", set())    # tool-call ids of notes already saved to the record
ss.setdefault("pending", None)   # the customer's message waiting for the AI's answer


def log(kind: str, **info) -> None:
    if tester:
        ss.events.append({"t": time.strftime("%H:%M:%S"), "event": kind, **info})


WAIT_TEXT = "Thinking… usually a few seconds (up to a minute if the free AI is busy)."


def limit_reached() -> str | None:
    if ss.calls >= MAX_AI_CALLS:
        return "You've reached this session's limit. Thanks for trying it out!"
    if ss.convo.turns >= session.MAX_TURNS:
        return "This conversation is getting long. Tap **Start a new problem** below."
    return None


def queue_message(text: str) -> None:
    """Show the customer's message straight away; the AI answers on the next run (see answer_pending)."""
    if limit_reached():
        st.rerun()
    ss.chat.append({"role": "user", "text": guardrails.redact(text),
                    "redacted": bool(guardrails.find_personal(text))})
    ss.pending = text
    st.rerun()


def answer_pending() -> None:
    text, ss.pending = ss.pending, None
    first = not ss.convo.messages
    with st.chat_message("assistant", avatar="🏠"):
        with st.spinner(WAIT_TEXT):
            turn = ss.convo.send(text, record_summary=home_record.summary_for_model(ss.record) if first else "")
    ss.calls += 1
    ss.chat.append({"role": "assistant", "turn": turn})
    log("turn", input=turn.redacted_input, tools=turn.tool_names, text=turn.text[:200],
        blocked=[c.name for c in turn.calls if c.blocked] + (["text"] if turn.text_blocked else []),
        error=turn.error, used_record=first and bool(ss.record["entries"]))
    st.rerun()


def render_call(call: brain.ToolCall, turn: brain.Turn, latest: bool) -> None:
    if call.blocked:
        st.warning("One part of this answer was hidden by a safety check.")
        return
    a = call.input
    if call.name == "safety_alert":
        st.error(f"⚠️ **Safety first: {a['hazard']}**\n\n" + "\n".join(f"- {s}" for s in a["do_now"])
                 + (f"\n\n**Who to contact:** {a['who_to_contact']}" if a.get("who_to_contact") else ""))
    elif call.name == "decline_request":
        st.info(f"**I can't do this for you:** {a['what_they_asked']}\n\n{a['why_not']}\n\n"
                f"**How to do it yourself:** {a['how_to_do_it_yourself']}")
    elif call.name == "ask_clarifying_question":
        st.markdown(f"**{a['question']}**")
        if a.get("why_it_matters"):
            st.caption(a["why_it_matters"])
        if latest and a.get("options"):
            cols = st.columns(len(a["options"][:4]))
            for i, opt in enumerate(a["options"][:4]):
                if cols[i].button(opt, key=f"opt_{call.id}_{i}", width="stretch"):
                    queue_message(opt)
    elif call.name == "recommend_service":
        with st.container(border=True):
            st.markdown(f"🔎 **Look for this in the Urban Company app:** {a['what_to_search']}")
            st.caption(f"Category: {a['category']} · How sure: {a['confidence']}")
            st.write(a["why"])
            if a.get("if_not_found"):
                st.caption(f"If you can't find it: {a['if_not_found']}")
    elif call.name == "create_technician_note":
        with st.container(border=True):
            st.markdown("📝 **Note for your technician** (show it, or paste it into the booking notes)")
            st.code(feature.note_text(a), language=None, wrap_lines=True)
            left, right = st.columns(2)
            if call.id in ss.saved:
                left.caption("✅ Saved to your My Home record")
            elif left.button("💾 Save to My Home record", key=f"save_{call.id}", width="stretch"):
                svc = next((c.input for c in turn.calls if c.name == "recommend_service" and not c.blocked), None)
                home_record.add_from_note(ss.record, a, svc)
                ss.saved.add(call.id)
                log("saved_note", title=a.get("title", ""))
                st.rerun()
            right.link_button("📤 Share on WhatsApp", feature.whatsapp_url(a), width="stretch",
                              help="Opens WhatsApp with the note filled in. You choose who to send it to, "
                                   "and you press send yourself.")


# ---------- header ----------
st.title(f"🏠 {feature.NAME}")
st.caption(feature.TAGLINE)
with st.expander("What this prototype can and can't do", expanded=False):
    st.markdown(
        "- ✅ Helps you work out which service you need and what to tell the technician.\n"
        "- ✅ Keeps a **My Home** record that **you** download and keep, so the next technician doesn't start from zero.\n"
        "- ❌ It **can't** book, cancel or pay for anything, and it **can't** message Urban Company or any professional.\n"
        "- ❌ It can't see your Urban Company account or bookings.\n"
        "- 🔒 Phone numbers, emails, addresses and booking IDs are removed before anything is sent to the AI.\n\n"
        "*Independent student project. Not made by or affiliated with Urban Company. Service names in the app may differ.*"
    )
if not brain.api_key():
    st.info("Setup note: the AI isn't connected yet. Add GROQ_API_KEY (and GEMINI_API_KEY as a backup) to .env (local) or the app's Secrets (online).")

tab_fix, tab_home = st.tabs(["🔧 Fix something", f"🏠 My Home record ({len(ss.record['entries'])})"])

# ---------- fix something ----------
with tab_fix:
    if not ss.chat:
        st.markdown("**What's wrong at home?** Describe it in your own words, Hinglish is fine.")
        st.caption("For example: “Washing machine isn't draining, shows an error” · "
                   "“Gas stove flame is weak on one burner again” · “Bathroom tap leaking from below”")
        if ss.record["entries"]:
            st.caption(f"🏠 I'll use your My Home record ({len(ss.record['entries'])} saved notes) for context.")

    for idx, item in enumerate(ss.chat):
        if item["role"] == "user":
            with st.chat_message("user"):
                st.write(item["text"])
                if item.get("redacted"):
                    st.caption("🔒 Personal details were removed before sending.")
        else:
            turn: brain.Turn = item["turn"]
            with st.chat_message("assistant", avatar="🏠"):
                if turn.error:
                    st.error(turn.error)
                for call in turn.calls:
                    render_call(call, turn, latest=(idx == len(ss.chat) - 1))
                if turn.text and not turn.text_blocked:
                    st.markdown(turn.text)
                elif turn.text_blocked:
                    st.warning("Part of this answer was hidden by a safety check.")

    if ss.pending:
        answer_pending()

    if ss.chat:
        last = ss.chat[-1].get("turn")
        if last is not None and any(c.name == "create_technician_note" for c in last.calls):
            rating = st.feedback("thumbs", key=f"fb_{len(ss.chat)}")
            if rating is not None and not ss.get(f"fb_logged_{len(ss.chat)}"):
                ss[f"fb_logged_{len(ss.chat)}"] = True
                log("feedback", thumbs_up=bool(rating))
        if st.button("🔄 Start a new problem"):
            ss.convo, ss.chat, ss.pending = session.Conversation(), [], None
            log("new_problem")
            st.rerun()

    notice = limit_reached()
    if notice:
        st.warning(notice)
    prompt = st.chat_input("Describe what's wrong at home…", disabled=bool(ss.pending))
    if prompt:
        queue_message(prompt)

# ---------- my home record ----------
with tab_home:
    st.markdown("Your own notes about your home: past problems, what was tried, what fixed it. "
                "**This stays with you.** Download it and upload it next time. Nothing is kept after you close the page.")
    up = st.file_uploader("Load a saved My Home record (.json)", type=["json"])
    if up is not None and ss.get("loaded_name") != up.name + str(up.size):
        try:
            ss.record = home_record.loads(up.getvalue())
            ss.loaded_name = up.name + str(up.size)
            log("record_loaded", entries=len(ss.record["entries"]))
            st.success(f"Loaded {len(ss.record['entries'])} saved notes.")
        except ValueError as exc:
            st.error(str(exc))

    notes = st.text_area("Home notes (appliance models, AC tonnage, purifier brand…)",
                         value=ss.record.get("home_notes", ""), height=80,
                         help="No phone numbers or addresses please. They'll be removed anyway.")
    ss.record["home_notes"] = guardrails.redact(notes)

    if not ss.record["entries"]:
        st.caption("No saved notes yet. Save a technician note from the **Fix something** tab.")
    for e in ss.record["entries"]:
        with st.container(border=True):
            st.markdown(f"**{e.get('title') or 'Problem'}** · {e.get('date', '')}")
            st.write(e.get("problem_summary", ""))
            if e.get("service_category"):
                st.caption(f"Service looked for: {e['service_category']} ({e.get('what_to_search', '')})")
            e["outcome"] = guardrails.redact(st.text_input(
                "How did it go? (what the technician found or did)", value=e.get("outcome", ""), key=f"out_{e['id']}"))

    st.download_button("⬇️ Download my record", data=home_record.dumps(ss.record),
                       file_name="my-home-record.json", mime="application/json",
                       on_click=lambda: log("record_downloaded", entries=len(ss.record["entries"])))

# ---------- tester sidebar ----------
if tester:
    with st.sidebar:
        st.subheader(f"Tester session: {tester}")
        st.caption("For the researcher. Shows only redacted text.")
        st.metric("AI answers used", f"{ss.calls}/{MAX_AI_CALLS}")
        notes = st.text_area("Observer notes (what they did / said)", key="obs_notes", height=150)
        export = {"tester": tester, "events": ss.events, "observer_notes": guardrails.redact(notes)}
        st.code(json.dumps(export, ensure_ascii=False, indent=1), language="json")
        st.caption("Copy this block and paste it to Claude in chat after the test.")
