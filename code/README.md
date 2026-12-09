# Pool-Based Active Learning for Medical Classification — Code

Solo project by **Kacper Drożdż** (Computational Intelligence, Project Classes 2026/27, AGH University).

## Dataset

- **Name:** Heart Attack Classification Dataset (Kaggle)
- **File expected at project root:** `Heart Attack.csv` (1,319 patients, 8 clinical features, binary target `class`: `positive` / `negative`, 0 missing values).
- **Source:** Kaggle Heart Attack Classification Dataset (place `Heart Attack.csv` in the repository root; raw training data is excluded from the final code zip per submission guidelines).

## Environment Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r code\requirements.txt
```

## Exact Run Commands (Class 4 — Data Audit & Reproducible Baseline)

Run from the project root directory:

```powershell
# 1. Data audit & locked 75/25 stratified split (saved to results/locked_split_indices.json)
.\.venv\Scripts\python code\data_audit.py

# 2. Reproducible baseline: Full-Data Upper Bound + Passive Random Sampling (5 seeds: 42, 100, 2026, 7, 99)
.\.venv\Scripts\python code\run_baseline.py

# 3. Generate Class 4 plots for the presentation
.\.venv\Scripts\python code\make_class4_plots.py
```

## Exact Run Commands (Class 5 — Active Learning: First Research Results)

Run from the project root directory (reuses `results/locked_split_indices.json` and `results/baseline_summary.json`):

```powershell
# 4. Active Learning experiments: Random vs. Entropy, Margin, and QBC (LogReg + RF + MLP) across 5 locked seeds
.\.venv\Scripts\python code\run_active_learning.py

# 5. Generate Class 5 plots for the presentation
.\.venv\Scripts\python code\make_class5_plots.py
```

## Saved Outputs (`results/`)

- `locked_split_indices.json` — Frozen 75% training pool (989 rows) / 25% test set (330 rows), stratified (`split_seed=42`).
- `data_audit_report.json`, `data_audit_summary.csv`, `data_audit_feature_power.csv` — Data quality, anomaly counts, and training-only univariate feature power.
- `baseline_full_data_raw.csv`, `baseline_learning_curves_raw.csv`, `baseline_learning_curves_summary.csv`, `baseline_summary.json` — Class 4 raw per-seed metrics, aggregated learning curves (`mean ± std`), AULC, labels-to-95%, confusion matrices, environment versions, and runtime.
- `al_learning_curves_raw.csv`, `al_learning_curves_summary.csv`, `al_query_diagnostics_raw.csv`, `al_summary.json` — Class 5 per-seed learning curves for all 4 strategies (`RandomSampling`, `EntropySampling`, `MarginSampling`, `QBC`), paired AULC gains and t-tests vs. Random, saved-label percentages, outlier query counts, boundary-distance diagnostics, and runtime.
- `plots/` — Publication-ready PNG figures (`fig1`–`fig3` for Class 4, `fig4`–`fig6` for Class 5) embedded in `prezentacja.html`.
