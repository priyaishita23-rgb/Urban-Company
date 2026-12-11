"""Collect Urban Company's public shareholder letters and earnings-call transcripts.

Sources are official public filings (NSE archives and UC's investor-relations
storage). PDFs go to data/raw/investor_pdfs/, and the extracted text is saved
page by page to data/raw/investor.jsonl so the analysis can cite the page.

Usage:  .venv/bin/python discovery-engine/collect/investor_docs.py
"""

from __future__ import annotations

import io

import requests
from pypdf import PdfReader

from common import RAW_DIR, record, write_jsonl

DOCS = [
    ("Q2 FY26 shareholders letter", "2025-11-01",
     "https://nsearchives.nseindia.com/corporate/URBANCO_01112025144033_shareholdersletterfinal.pdf"),
    ("Q3 FY26 shareholders letter", "2026-01-23",
     "https://nsearchives.nseindia.com/corporate/URBANCO_23012026153501_UC_Shareholders_Letter_23012026.pdf"),
    ("Q4 FY26 earnings call transcript", "2026-05-08",
     "https://uc-investor-reports.s3.amazonaws.com/Urban_Company_Earnings_Call_Transcript_Q4_FY26.pdf"),
    ("Q1 FY27 results media release", "2026-07-31",
     "https://nsearchives.nseindia.com/corporate/URBANCO_31072026160748_Urban_Company_Q1_FY27_results___Media_release.pdf"),
    ("Q2 FY27 shareholders letter", "2026-10-16",
     "https://nsearchives.nseindia.com/corporate/URBANCO_16102026160706_Urban_Company_Shareholders_Letter_Q2_FY27.pdf"),
    ("Q2 FY27 earnings call transcript", "2026-10-16",
     "https://nsearchives.nseindia.com/corporate/URBANCO_17102026193006_Urban_Company_Transcript_16102026.pdf"),
]

HEADERS = {"User-Agent": "Mozilla/5.0 (research; student project)", "Accept": "application/pdf"}
PDF_DIR = RAW_DIR / "investor_pdfs"
PDF_DIR.mkdir(exist_ok=True)


def main() -> None:
    out = []
    session = requests.Session()
    session.headers.update(HEADERS)
    for name, date, url in DOCS:
        try:
            resp = session.get(url, timeout=60)
            resp.raise_for_status()
            if not resp.content.startswith(b"%PDF"):
                raise ValueError("not a PDF")
        except Exception as exc:  # noqa: BLE001
            print(f"SKIP {name}: {exc}")
            continue
        (PDF_DIR / (name.replace(" ", "_") + ".pdf")).write_bytes(resp.content)
        reader = PdfReader(io.BytesIO(resp.content))
        pages = 0
        for i, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if len(text) < 80:
                continue
            pages += 1
            out.append(record(source="investor", native_id=f"{url}#p{i}", url=f"{url}#page={i}",
                              date=date, title=f"{name}, p.{i}", text=text, doc=name, page=i))
        print(f"{name}: {pages} pages of text")
    write_jsonl("investor", out)


if __name__ == "__main__":
    main()
