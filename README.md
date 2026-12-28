# Bank Statement Parser with Balance Proof (Sample)

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Python Automation & AI-Assisted Finance · **Tools:** Python, regex parsing

## Problem
Statement PDFs must become structured data before reconciliation, and silent parse errors break the tie-out.

## What this project does
Parser that proves balance continuity on every line before the data is trusted. Sample statement text only.

## Method
1. Parse sample statement lines into date/description/amount/balance.
2. Prove balance continuity line by line.
3. Summarise credits, debits and extremes for reconciliation.

## How to run
```bash
pip install -r requirements.txt
python pdf_bank_statement_parser_sample.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (28 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `pdf_bank_statement_parser_sample.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Python automation, Controls, Exception reporting · Python, regex parsing

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Statement lines parsed: 28
- Total credits (AED): 691345.61
- Total debits (AED): -520644.33
- Opening balance (AED): 125000.0
- Closing balance (AED): 295701.28
- Balance continuity checks passed: 27

Full results: `outputs/results.md`.
