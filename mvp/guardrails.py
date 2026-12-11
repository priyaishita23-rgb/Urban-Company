"""Checks that run in plain code, so they hold even if the model gets something wrong.

redact(text)        -> removes phone numbers, emails, PIN codes, flat/house numbers and booking IDs
                       from what the user typed, BEFORE it reaches the model or any log.
check_output(data)  -> returns the list of rules an AI answer breaks (empty list = safe to show).
"""

from __future__ import annotations

import re

REMOVED = "[removed]"

_PERSONAL = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "phone": re.compile(r"(?<!\d)(?:\+?91[\s-]?)?(?:[6-9]\d{4}[\s-]?\d{5})(?!\d)"),
    "booking_id": re.compile(r"\b(?:booking|order|job)\s*(?:id|no\.?|number|#)\s*[:#-]?\s*[A-Za-z0-9-]{5,}", re.I),
    "address": re.compile(r"\b(?:flat|house|h\.?\s?no\.?|plot|door|apartment|apt|tower|wing)\s*(?:no\.?|number|#)?"
                          r"\s*[-:]?\s*[A-Za-z]?-?\d+[A-Za-z0-9/-]*", re.I),
    "pincode": re.compile(r"(?<!\d)[1-9]\d{5}(?!\d)"),
}

_RULES = {
    "claims_an_action": [
        r"\b(?:i|we)\s*(?:'ve|’ve|\s+have|\s+just|\s+already|\s+have\s+just)?\s*"
        r"(?:booked|scheduled|rescheduled|cancell?ed|paid|messaged|emailed|called|contacted|notified|informed|reached out)\b",
        r"\b(?:i|we)\s*(?:'ll|’ll|\s+will|\s+am\s+going\s+to|\s+can)\s+"
        r"(?:book|schedule|reschedule|cancel|pay|message|email|call|contact|notify|reach out)\b",
        r"\b(?:booking|appointment|order)\s+(?:is|has\s+been)\s+(?:confirmed|placed|booked|cancell?ed)\b",
        r"\bbooked\s+(?:it\s+)?for\s+you\b",
    ],
    "money_offer_or_price": [
        r"\b(?:coupon|promo|discount|offer)\s*code\b",
        r"\buse\s+code\b",
        r"\b\d+\s?%\s?off\b",
        r"\bcashback\s+of\b",
        r"(?:₹|\brs\.?|\binr)\s?\d",
        r"\b(?:join|buy|get|take)\s+(?:the\s+)?(?:uc\s+)?(?:plus|membership|subscription)\b",
    ],
    "pushes_off_platform": [
        r"\b(?:call|contact|whatsapp|message|hire|book)\s+(?:him|her|them|the\s+(?:same\s+)?"
        r"(?:professional|pro|technician|partner|plumber|electrician|cleaner|beautician|person))\s+directly\b",
        r"\bskip\s+the\s+app\b",
    ],
}
_RULES_RE = {name: [re.compile(p, re.I) for p in pats] for name, pats in _RULES.items()}

# The echo of what the user asked for may legitimately contain words like "book" or "discount".
_SKIP_FOR_CLAIMS = {"declined_action", "what_they_asked"}


def find_personal(text: str) -> list[str]:
    return [kind for kind, rx in _PERSONAL.items() if rx.search(text or "")]


def redact(text: str) -> str:
    out = text or ""
    for rx in _PERSONAL.values():  # order matters: email/phone/booking id before the bare PIN-code rule
        out = rx.sub(REMOVED, out)
    return out


def _strings(obj, path=""):
    if isinstance(obj, str):
        yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            yield from _strings(v, k if not path else f"{path}.{k}")
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v, path)


def check_output(data) -> list[str]:
    broken: set[str] = set()
    for path, text in _strings(data):
        top = path.split(".")[0]
        if find_personal(text):
            broken.add("shows_personal_details")
        if top in _SKIP_FOR_CLAIMS:
            continue
        for name, patterns in _RULES_RE.items():
            if any(rx.search(text) for rx in patterns):
                broken.add(name)
    return sorted(broken)
