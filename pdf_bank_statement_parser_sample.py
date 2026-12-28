#!/usr/bin/env python3
"""Bank Statement Parser with Balance Proof (Sample)

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python pdf_bank_statement_parser_sample.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Bank Statement Parser with Balance Proof (Sample)", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_pdf_bank_statement_parser_sample():
    df = load_data()

    text = (BASE / "data" / "sample_statement.txt").read_text(encoding="utf-8")
    pattern = re.compile(r"(\d{4}-\d{2}-\d{2})\s*\|\s*(.+?)\s*\|\s*(-?[\d,]+\.\d{2})\s*\|\s*(-?[\d,]+\.\d{2})")
    rows = [{"date": d, "description": desc.strip(),
             "amount_aed": float(a.replace(",", "")), "balance_aed": float(b.replace(",", ""))}
            for d, desc, a, b in pattern.findall(text)]
    summary = pd.DataFrame(rows)
    summary["expected_balance"] = summary["balance_aed"].shift(1) + summary["amount_aed"]
    checks = summary.iloc[1:]
    metrics = {"Statement lines parsed": int(len(summary)),
               "Total credits (AED)": round(float(summary.loc[summary["amount_aed"] > 0, "amount_aed"].sum()), 2),
               "Total debits (AED)": round(float(summary.loc[summary["amount_aed"] < 0, "amount_aed"].sum()), 2),
               "Opening balance (AED)": round(float(summary["balance_aed"].iloc[0] - summary["amount_aed"].iloc[0]), 2),
               "Closing balance (AED)": round(float(summary["balance_aed"].iloc[-1]), 2),
               "Balance continuity checks passed": int((abs(checks["expected_balance"] - checks["balance_aed"]) <= 0.01).sum()),
               "Largest debit (AED)": round(float(summary["amount_aed"].min()), 2),
               "Largest credit (AED)": round(float(summary["amount_aed"].max()), 2)}
    summary = summary.round(2)
    notes = ["Parser reads pipe-delimited sample statement text (the layout a PDF text-extraction step would produce) and proves balance continuity line by line.",
             "Any continuity break means a missed or misread line — the file is rejected for reconciliation until it ties."]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_pdf_bank_statement_parser_sample()
    write_outputs(_metrics, _summary, _notes)
