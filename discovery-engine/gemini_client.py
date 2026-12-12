"""Tiny client for Google's Gemini API (free tier), used by the tagger and the Ask tab.

Why this exists: the project has no paid Claude API credits, so the AI steps run on Gemini Flash's
free tier. Claude stays supported: set ENGINE_PROVIDER=anthropic (and ANTHROPIC_API_KEY) to use it.
Credentials: GEMINI_API_KEY in .env (local) or the app's Secrets (online).
"""

from __future__ import annotations

import os
import re
import time

import requests

MODEL = os.getenv("GEMINI_MODEL", "gemma-4-31b-it")  # Gemini Flash free tier allows only ~20 requests/day
URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def provider(get_secret=os.getenv) -> str:
    chosen = (get_secret("ENGINE_PROVIDER") or "").lower()
    if chosen in ("gemini", "anthropic"):
        return chosen
    return "gemini" if get_secret("GEMINI_API_KEY") else "anthropic"


def generate(key: str, system: str, user: str, *, json_schema: dict | None = None,
             thinking: str = "low", max_tokens: int = 32000, tries: int = 5) -> tuple[str, str]:
    """One request -> (text, model_version). Waits and retries on rate limits. Raises RuntimeError."""
    if MODEL.startswith("gemma"):
        thinking = "high"  # Gemma models only accept "high"
    gen = {"maxOutputTokens": max_tokens, "thinkingConfig": {"thinkingLevel": thinking}}
    if json_schema:
        gen |= {"responseMimeType": "application/json", "responseJsonSchema": json_schema}
    body = {"systemInstruction": {"parts": [{"text": system}]},
            "contents": [{"role": "user", "parts": [{"text": user}]}],
            "generationConfig": gen}
    for attempt in range(tries):
        try:
            resp = requests.post(URL.format(model=MODEL), headers={"x-goog-api-key": key}, json=body, timeout=300)
        except requests.RequestException as exc:
            if attempt == tries - 1:
                raise RuntimeError(f"connection failed ({exc.__class__.__name__})") from exc
            time.sleep(5)
            continue
        if resp.status_code == 429 and "PerDay" in resp.text:
            raise RuntimeError("daily free-tier limit reached for this model")
        if resp.status_code in (429, 500, 503) and attempt < tries - 1:
            m = re.search(r'"retryDelay":\s*"(\d+(?:\.\d+)?)s"', resp.text)
            time.sleep(min(float(m.group(1)) + 2 if m else 2 ** attempt * 5, 65))
            continue
        if resp.status_code != 200:
            raise RuntimeError(f"HTTP {resp.status_code}: {resp.text[:200]}")
        data = resp.json()
        cands = data.get("candidates") or []
        if not cands:
            raise RuntimeError("model declined (no candidates)")
        reason = cands[0].get("finishReason", "STOP")
        if reason == "MAX_TOKENS":
            raise RuntimeError("output truncated (max tokens)")
        if reason not in ("STOP", "FINISH_REASON_UNSPECIFIED"):
            raise RuntimeError(f"model stopped: {reason}")
        parts = (cands[0].get("content") or {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        return text, data.get("modelVersion", MODEL)
    raise RuntimeError("no answer")
