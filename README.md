# Bank Statement Parser with Balance Proof (Sample)

**Parser that proves balance continuity on every line before the data is trusted. Sample statement text only.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Python Automation & AI-Assisted Finance · Tools: Python, regex parsing

> Trend first, then the numbers behind it.

![Bank Statement Parser with Balance Proof (Sample) — dashboard summary from sample data](outputs/dashboard.png)
*Trend view computed from synthetic sample data by running the code.*

![Bank Statement Parser with Balance Proof (Sample) — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Statement lines parsed | 28 |
| Total credits (AED) | 691,346 |
| Total debits (AED) | -520,644 |
| Opening balance (AED) | 125,000 |
| Closing balance (AED) | 295,701 |
| Balance continuity checks passed | 27 |

> **Insight:** Parser reads pipe-delimited sample statement text (the layout a PDF text-extraction step would produce) and proves balance continuity line by line.

## Why this matters
Statement PDFs must become structured data before reconciliation, and silent parse errors break the tie-out.

## Method
1. Parse sample statement lines into date/description/amount/balance.
2. Prove balance continuity line by line.
3. Summarise credits, debits and extremes for reconciliation.

## What this proves — work with me on
This project demonstrates bank-statement parsing with balance proof — and finance automation that fails safe to a review queue. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python pdf_bank_statement_parser_sample.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (28 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `pdf_bank_statement_parser_sample.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Python automation, Controls, Exception reporting · Python, regex parsing

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [invoice-extraction-ai-pipeline-sample](https://github.com/kabilanramachandran/invoice-extraction-ai-pipeline-sample) · [journal-entry-anomaly-detector](https://github.com/kabilanramachandran/journal-entry-anomaly-detector)
