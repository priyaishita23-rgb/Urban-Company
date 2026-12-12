# Urban-Company
Next Leap Final Graduation Project

**Goal:** get more Urban Company (UC) customers to book again within 90 days, with a customer-side product and no discounts.

- **Problem:** early customers (1–3 bookings) still need home services. They stop needing UC: the next job goes to "their own person", who already knows the home. Every UC visit starts from zero.
- **Evidence:** 3,500 app reviews and 6 UC investor documents tagged by AI and checked by hand, plus 20 survey answers and 6 interviews. All 6 interviews fit the pattern.
- **Solution:** Home Fix Helper names the right service, writes a note for the technician, and keeps the home's history with the customer.

## Case study deck

[UC repeat bookings deck (PDF, 10 slides)](docs/UC-repeat-bookings-deck.pdf)

## Live apps

- [Discovery engine](https://urban-company-discovery-engine-fixer.streamlit.app/): AI-tagged app reviews, ranked opportunities and an Ask box with cited reviews
- [MVP: Home Fix Helper](https://urban-company-mpeet6vehpnuna3gxtfrvd.streamlit.app): describe a home problem, get the right UC service and a note for the technician

Both run on free Streamlit hosting. If an app has gone to sleep, click the wake-up button and give it about a minute. MVP answers usually take a few seconds; if the free AI is busy, an answer can take up to a minute.

## AI Evidence Log

[AI Evidence Log (Google Doc)](https://docs.google.com/document/d/1WSnsKhJwlc44QkghPi32mxzhILp3qoqQUyEgFAUxa0A/edit?usp=sharing): sources and volume, how the AI was checked against hand labels, and where its output was corrected

## What's in this repo

- [`discovery-engine/`](discovery-engine/): scripts that collect Play Store and App Store reviews and UC investor documents, tag them with AI, rank the opportunities, and the Streamlit app
- [`mvp/`](mvp/): Home Fix Helper, its guardrails, the "My Home" record, and the live test cases and results ([`mvp/evals/`](mvp/evals/))
- [`data/processed/`](data/processed/): the tagged reviews, the AI labels for the golden set, and summary counts
- [`docs/`](docs/): the write-ups behind the deck. Good places to start:
  - [Problem definition](docs/09-problem-definition.md)
  - [Metric tree](docs/08-metric-tree.md)
  - [Target segment](docs/07-target-segment.md)
  - [Golden set: AI vs hand labels](docs/11-golden-set.md)
  - [Success metrics and risks](docs/14-success-metrics-and-risks.md)
  - [MVP test results](docs/15-mvp-test-results.md)

Raw downloads, survey answers and interview notes are kept out of the repo for privacy. The processed files store no usernames, and review ids are one-way hashes.
