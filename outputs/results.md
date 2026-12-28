# Results — Bank Statement Parser with Balance Proof (Sample)

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Statement lines parsed:** 28
- **Total credits (AED):** 691345.61
- **Total debits (AED):** -520644.33
- **Opening balance (AED):** 125000.0
- **Closing balance (AED):** 295701.28
- **Balance continuity checks passed:** 27
- **Largest debit (AED):** -78955.9
- **Largest credit (AED):** 81344.35

## Interpretation

- Parser reads pipe-delimited sample statement text (the layout a PDF text-extraction step would produce) and proves balance continuity line by line.
- Any continuity break means a missed or misread line — the file is rejected for reconciliation until it ties.

Full detail: `outputs/summary.csv`.
