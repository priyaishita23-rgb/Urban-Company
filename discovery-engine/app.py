"""UC Repeat-Booking Discovery Engine: the public, testable web app.

Run locally:  .venv/bin/streamlit run discovery-engine/app.py
Deploy:       Streamlit Community Cloud, main file = discovery-engine/app.py,
              secret GEMINI_API_KEY (free tier) set in the app's Secrets
              (or ANTHROPIC_API_KEY with ENGINE_PROVIDER=anthropic to use Claude).
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import anthropic
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

import gemini_client
from codebook import CONTROLLABILITY, QUIET_THEMES, THEMES

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
load_dotenv(ROOT / ".env")  # local runs; online, keys come from the app's Secrets
MODEL = "claude-opus-5-5"
MAX_QUESTIONS = 10

st.set_page_config(page_title="UC Repeat-Booking Discovery Engine", page_icon="🔎", layout="wide")


@st.cache_data
def load():
    ds = DATA / "engine_dataset.jsonl"
    sm = DATA / "summary.json"
    if not ds.exists() or not sm.exists():
        return None, None
    df = pd.DataFrame([json.loads(line) for line in ds.open(encoding="utf-8")])
    return df, json.loads(sm.read_text())


def secret(name: str) -> str | None:
    try:
        return st.secrets[name] or None
    except Exception:  # noqa: BLE001 - no secrets file locally
        return os.getenv(name) or None


PROVIDER = gemini_client.provider(secret)


def api_key() -> str | None:
    return secret("GEMINI_API_KEY" if PROVIDER == "gemini" else "ANTHROPIC_API_KEY")


df, summary = load()

st.title("🔎 Why don't Urban Company customers book again?")
st.caption("An AI discovery engine over public app reviews (Play Store and App Store) and UC's investor "
           "disclosures, cross-checked with a screener survey and 6 interviews. A student research project, "
           "not affiliated with Urban Company.")

if df is None:
    st.warning("No tagged data yet. Run `discovery-engine/tag.py` then `discovery-engine/analyze.py`.")
    st.stop()

sub = df[df["substantive"]].copy()
sub["themes"] = sub.apply(lambda r: [r["primary"], *r["secondary"]], axis=1)

tab_how, tab_themes, tab_opp, tab_explore, tab_ask = st.tabs(
    ["How it works", "Themes", "Opportunity ranking", "Explore the evidence", "Ask the engine"])

# ---------------------------------------------------------------- How it works
with tab_how:
    v = summary["volumes"]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Items collected", f"{v['items_collected']:,}")
    c2.metric("Items AI-tagged", f"{v['items_tagged']:,}")
    c3.metric("Substantive (6+ words)", f"{v['substantive']:,}")
    c4.metric("'Nothing went wrong' items", summary["nothing_went_wrong"]["count"])
    st.markdown("""
**Pipeline**

1. **Collect** public, permitted sources: Play Store + App Store reviews (Reddit and YouTube were planned but skipped),
   UC shareholder letters & earnings calls. No usernames stored. No UC login pages scraped.
2. **Open pass**: Claude read 370 items and proposed themes, and the researcher edited them into a fixed
   **codebook** of 9 "quiet leaver" mechanisms (R1–R9) and 9 experience problems (E1–E9).
3. **Tag**: an AI model (Gemma 4 31B, Google AI Studio free tier) labels every item with the codebook (theme, return signal, alternative used,
   *nothing-went-wrong* flag, category, household, how they found UC) plus a verbatim evidence quote.
4. **Quantify & correct for bias**: theme shares are reported raw *and* reweighted to the true star mix.
5. **Rank opportunities**: score = real-mix share × link to not returning × how far a
   customer-side product can change it within the brief's rules.
6. **Validate**: a 20-item golden set hand-labelled by the researcher; agreement and failures are in the
   AI Evidence Log, alongside the places where AI output was corrected.
""")
    st.subheader("Bias 1: angry people post more")
    b = summary["playstore_bias"]
    bias = pd.DataFrame({"Real Play Store rating mix": b["real_share"],
                         "Our stratified sample": b["sample_share"]}).sort_index()
    bias.index = [f"{int(i)}★" for i in bias.index]
    st.bar_chart(bias, stack=False, horizontal=True)
    st.caption("We sampled equally per star (so we can hear the rare 2–3★ 'it was fine, but…' voices), then "
               "reweight every count back to the real mix. Without this, complaints look ~7× more common.")
    st.subheader("Bias 2: quiet leavers leave no trace")
    st.markdown("App reviews are written on the day of service, so few describe what customers did "
                "*the next time* they needed help. The engine therefore flags *nothing went wrong* items "
                "separately, and the findings are checked against a screener survey (20 usable answers) and 6 "
                "interviews that deliberately include people who stopped booking. (Reddit and YouTube were "
                "planned for this but skipped because of time.)")

# ---------------------------------------------------------------- Themes
with tab_themes:
    cats = ["all"] + sorted(sub["category"].unique())
    srcs = ["all"] + sorted(sub["source"].unique())
    c1, c2 = st.columns(2)
    cat = c1.selectbox("Service category", cats)
    src = c2.selectbox("Source", srcs)
    view = sub
    if cat != "all":
        view = view[view["category"] == cat]
    if src != "all":
        view = view[view["source"] == src]
    wt = view["weight"].sum() or 1
    rows = []
    for code, name in THEMES.items():
        hit = view[view["themes"].apply(lambda t, c=code: c in t)]
        rows.append({"code": code, "theme": name, "group": "Quiet leaver" if code in QUIET_THEMES else
                     ("Experience problem" if code.startswith("E") else "Other"),
                     "items": len(hit), "raw %": round(100 * len(hit) / max(len(view), 1), 1),
                     "real-mix %": round(100 * hit["weight"].sum() / wt, 1)})
    tdf = pd.DataFrame(rows).sort_values("real-mix %", ascending=False)
    st.dataframe(tdf, hide_index=True, width="stretch")
    st.caption(f"{len(view):,} substantive items in this view. 'Real-mix %' reweights Play Store items "
               "to the true star distribution.")

# ---------------------------------------------------------------- Opportunity ranking
with tab_opp:
    opp = pd.DataFrame([{"code": k, "theme": s["name"], "real-mix share %": round(100 * s["real_mix_share"], 1),
                         "link to not returning": s["link_to_not_returning"],
                         "customer-side controllability": s["controllability"],
                         "nothing-went-wrong items": s["nothing_went_wrong_count"],
                         "opportunity score": s["opportunity_score"]}
                        for k, s in summary["themes"].items() if s["controllability"] > 0])
    st.dataframe(opp.sort_values("opportunity score", ascending=False), hide_index=True,
                 width="stretch")
    st.markdown("**Score** = real-mix share × (0.5 + share of those items that say they won't return or "
                "switched) × controllability. **Controllability** is a researcher judgement of how much a "
                "*customer-side* product can change the theme without discounts, pricing, or changes to "
                "how professionals are paid or managed (see `codebook.py`).")
    alts = summary.get("alternatives", {})
    if alts:
        st.subheader("What people use instead of UC")
        st.bar_chart(pd.Series(alts).sort_values(), horizontal=True)

# ---------------------------------------------------------------- Explore
with tab_explore:
    c1, c2, c3 = st.columns(3)
    theme = c1.selectbox("Theme", ["any"] + [f"{k}: {v}" for k, v in THEMES.items()])
    ret = c2.selectbox("Return signal", ["any", "returned", "will_return", "wont_return", "switched", "unknown"])
    nww = c3.checkbox("Only 'nothing went wrong'")
    q = st.text_input("Contains text")
    ex = sub
    if theme != "any":
        code = theme.split(":")[0]
        ex = ex[ex["themes"].apply(lambda t: code in t)]
    if ret != "any":
        ex = ex[ex["return_signal"] == ret]
    if nww:
        ex = ex[ex["nothing_went_wrong"]]
    if q:
        ex = ex[ex["text"].str.contains(q, case=False, na=False)]
    st.write(f"{len(ex):,} items")
    st.dataframe(ex[["source", "rating", "primary", "secondary", "return_signal", "alternatives",
                     "category", "evidence", "text"]].head(300), hide_index=True, width="stretch")

# ---------------------------------------------------------------- Ask
with tab_ask:
    st.markdown("Ask a research question. The engine retrieves the most relevant tagged items and the AI "
                "answers **only from them**, citing item numbers so you can check every claim.")
    examples = ["What do customers expect once a booking is complete?",
                "Who do people turn to instead of UC for repairs, and why?",
                "Why do people stop booking even when the service was good?",
                "How does this differ for AC service vs cleaning?"]
    question = st.text_input("Your question", placeholder=examples[2])
    st.caption("Try: " + " · ".join(examples))
    used = st.session_state.setdefault("asked", 0)
    if st.button("Ask", type="primary", disabled=not question):
        key = api_key()
        if not key:
            st.error("This deployment has no API key configured.")
        elif used >= MAX_QUESTIONS:
            st.error(f"Limit of {MAX_QUESTIONS} questions per session reached.")
        else:
            words = [w for w in re.findall(r"[a-z]{4,}", question.lower())]
            scored = sub.assign(score=sub["text"].str.lower().apply(lambda t: sum(t.count(w) for w in words))
                                + sub["nothing_went_wrong"].astype(int) * 0.5)
            pool = scored.sort_values("score", ascending=False).head(60)
            # keep some balance across themes so one loud theme doesn't fill the context
            context = "\n".join(
                f"[{i}] ({r.source}, {r.rating}★, theme {r.primary}, return={r.return_signal}, "
                f"alt={','.join(r.alternatives)}) {r.text[:600]}"
                for i, r in enumerate(pool.itertuples(), 1))
            system = ("You are a product researcher. Answer the question using ONLY the numbered "
                      "items provided. Cite item numbers like [3][17] after each claim. Say how many "
                      "items support each point. Point out where evidence is thin or skewed "
                      "(e.g. mostly 1-star reviews, mostly InstaHelp). Do not invent facts. Keep it "
                      "under 300 words, plain language.")
            user = f"Question: {question}\n\nItems:\n{context}"
            answer, err = None, None
            with st.spinner("Reading the evidence… the free AI can take up to a minute."):
                if PROVIDER == "gemini":
                    try:
                        answer, _ = gemini_client.generate(key, system, user, thinking="medium", max_tokens=8000)
                    except RuntimeError:
                        err = "The AI is busy or rate-limited right now. Please try again in a minute."
                else:
                    resp = anthropic.Anthropic(api_key=key).beta.messages.create(
                        model=MODEL, max_tokens=16000,
                        betas=["server-side-fallback-2026-07-01"], fallbacks="default",
                        output_config={"effort": "medium"}, system=system,
                        messages=[{"role": "user", "content": user}],
                    )
                    if resp.stop_reason == "refusal":
                        err = "The model declined this question."
                    else:
                        answer = next(b.text for b in resp.content if b.type == "text")
            st.session_state["asked"] = used + 1
            if err:
                st.error(err)
            else:
                st.markdown(answer)
                with st.expander("Items the answer was based on"):
                    st.dataframe(pool[["source", "rating", "primary", "return_signal", "text"]]
                                 .reset_index(drop=True).rename(lambda i: i + 1), width="stretch")
