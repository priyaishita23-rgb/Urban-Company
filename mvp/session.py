"""One conversation about one home problem. Used by the page (app.py) AND by the evals,
so what we test is exactly what users get.

- Redacts the customer's text before it goes anywhere.
- On the first message, attaches the customer's own home record (if any).
- Answers the model's previous tool calls (tool_result) before the customer's new message.
"""

from __future__ import annotations

import brain
import feature
import guardrails

MAX_TURNS = 8  # per problem; then the page suggests starting a new one


class Conversation:
    def __init__(self) -> None:
        self.messages: list[dict] = []
        self.pending: list[brain.ToolCall] = []
        self.turns = 0

    def send(self, user_text: str, record_summary: str = "", client=None) -> brain.Turn:
        clean = guardrails.redact(user_text)
        content: list[dict] = []
        for call in self.pending:
            if call.blocked:
                content.append({"type": "tool_result", "tool_use_id": call.id, "is_error": True,
                                "content": f"Not shown to the customer: blocked by the safety filter ({', '.join(call.blocked)})."})
            elif call.name == "ask_clarifying_question":
                content.append({"type": "tool_result", "tool_use_id": call.id,
                                "content": "The customer's answer is in the next message."})
            else:
                content.append({"type": "tool_result", "tool_use_id": call.id, "content": "Shown to the customer."})

        text = clean
        if not self.messages and record_summary.strip():
            text = (f"[MY HOME RECORD: the customer's own saved notes]\n{guardrails.redact(record_summary)}\n\n"
                    f"[CUSTOMER'S MESSAGE]\n{clean}")
        content.append({"type": "text", "text": text})

        self.messages.append({"role": "user", "content": content})
        turn = brain.agent_turn(feature.FEATURE_PROMPT, feature.TOOLS, self.messages,
                                effort=feature.EFFORT, client=client)
        turn.redacted_input = clean
        if turn.assistant_content is None:      # failed: undo, so the history stays valid for a retry
            self.messages.pop()
            return turn
        self.messages.append({"role": "assistant", "content": turn.assistant_content})
        self.pending = list(turn.calls)
        self.turns += 1
        return turn
