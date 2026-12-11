# ER Diagram: how the project's data fits together

Three areas, one chain of evidence: **discovery engine → research → MVP**.

```mermaid
erDiagram
  SOURCE_ITEM ||--o| AI_TAG : "labelled as"
  SOURCE_ITEM ||--o| GOLDEN_LABEL : "hand-checked in"
  THEME ||--o{ AI_TAG : "primary theme of"
  THEME ||--o{ HYPOTHESIS : "inspires"
  SCREENER_RESPONSE ||--o| INTERVIEW : "recruited into"
  INTERVIEW }o--o{ HYPOTHESIS : "supports or challenges"
  HOME_RECORD ||--o{ RECORD_ENTRY : contains
  HOME_RECORD ||--o{ CONVERSATION : "gives context to"
  CONVERSATION ||--|{ TURN : has
  TURN ||--o{ TOOL_CALL : makes
  TOOL_CALL |o--o| RECORD_ENTRY : "note saved as"
  SERVICE_CATEGORY ||--o{ TOOL_CALL : "recommended in"
  SERVICE_CATEGORY ||--o{ RECORD_ENTRY : "tagged on"
  EVAL_CASE ||--|{ CONVERSATION : replays

  SOURCE_ITEM {
    string id PK "hash"
    string source "playstore, appstore, investor"
    int rating "1-5 stars"
    date date
    string text
  }
  AI_TAG {
    string item_id PK,FK
    string primary_theme FK
    list secondary_themes
    string return_signal
    bool nothing_went_wrong
    string category
    string evidence "short quote"
  }
  GOLDEN_LABEL {
    string item_id PK,FK
    string human_theme
    string ai_theme
    bool agree
  }
  THEME {
    string code PK "R1-R9, E1-E9"
    string name
    float controllability "0-1"
    bool quiet_leaver
  }
  SCREENER_RESPONSE {
    string id PK "R01-R28"
    string service
    string total_bookings
    string rebooked_90d
    list next_time
    string city
    string household
  }
  INTERVIEW {
    string id PK "P1-P6"
    string screener_id FK
    int total_bookings
    bool returned_90d
    string next_need_went_to
  }
  HYPOTHESIS {
    string id PK "H1-H6"
    string statement
    string verdict "validated, challenged"
  }
  HOME_RECORD {
    int version
    string home_notes "appliance models"
  }
  RECORD_ENTRY {
    string id PK
    date date
    string title
    string problem_summary
    list already_tried
    string service_category FK
    string outcome "filled after visit"
  }
  CONVERSATION {
    list messages
    int turns "max 8"
  }
  TURN {
    string redacted_input
    string text
    string error
  }
  TOOL_CALL {
    string id PK
    string name "one of 5 tools"
    json input
    list blocked "guardrail rules broken"
  }
  SERVICE_CATEGORY {
    string name PK "11 fixed names"
  }
  EVAL_CASE {
    string id PK "S01-S16, T01-T08"
    string group "safety, tool_choice"
    list turns
    list must_call
  }
```

## Reading it
| Area | Entities | Where it lives | Public? |
|---|---|---|---|
| **Discovery engine** | SOURCE_ITEM → AI_TAG → THEME; GOLDEN_LABEL checks the AI against a human | `data/raw/*.jsonl`, `data/processed/tags.jsonl`, `discovery-engine/codebook.py` | Code yes; raw data no |
| **Research** | SCREENER_RESPONSE → INTERVIEW ↔ HYPOTHESIS (H1–H6, some grew out of engine themes) | `research/` | **No** (codes only in docs/09) |
| **MVP** | CONVERSATION → TURN → TOOL_CALL; a technician-note TOOL_CALL can be saved as a RECORD_ENTRY in the customer's HOME_RECORD, which gives context to the next CONVERSATION | In the browser session + the customer's downloaded file | **Nothing stored on a server** |
| **Evals** | EVAL_CASE replays a CONVERSATION and checks its TOOL_CALLs | `mvp/evals/` | Yes |

**The loop that solves the problem:** TOOL_CALL (technician note) → RECORD_ENTRY → HOME_RECORD → next CONVERSATION. That's how "the next professional doesn't start from zero".
