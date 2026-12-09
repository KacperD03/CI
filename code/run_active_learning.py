"""Class 5 — Active Learning Experiment Pipeline (First Research Results).

Implements the locked Class 3/4 experimental protocol with 4 query strategies:
  1. RandomSampling  — Passive baseline (identical to Class 4)
  2. EntropySampling — Uncertainty Sampling via Shannon entropy H(p) (Settles 2010, Sec. 3.1)
  3. MarginSampling  — Uncertainty Sampling via smallest margin |2p - 1| (Settles 2010; Lu et al. 2025)
  4. QBC             — Query-By-Committee (LogReg + RandomForest + MLP) via KL divergence
                       to committee consensus (Settles 2010, Sec. 3.2)

Protocol guarantees (identical to Class 4):
  - Locked stratified 75/25 split from results/locked_split_indices.json (989 pool / 330 test)
  - 5 fixed random seeds: [42, 100, 2026, 7, 99]
  - Exact same initial balanced labeled set |L_0| = 20 (10 pos, 10 neg) per seed
  - +10 samples/step up to 300 labels (29 steps)
  - Zero data leakage: StandardScaler fitted strictly on current L_t inside sklearn Pipeline
  - Evaluated on LogisticRegression and RandomForest (same hyperparameters as Class 4)
"""

from __future__ import annotations

import json
import os
import platform
import sys
import time
import warnings
from pathlib import Path

# Avoid BLAS oversubscription on small tabular matrices
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import pandas as pd
import scipy
from scipy import stats
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, recall_score, roc_auc_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "Heart Attack.csv"
RESULTS_DIR = ROOT / "results"

FEATURES = [
    "age",
    "gender",
    "impluse",
    "pressurehight",
    "pressurelow",
    "glucose",
    "kcm",
    "troponin",
]
TARGET_COL = "class"
SEEDS = [42, 100, 2026, 7, 99]
INIT_PER_CLASS = 10  # |L_0| = 20 balanced
STEP_SIZE = 10
MAX_BUDGET = 300  # 20, 30, ..., 300 -> 29 steps
EVAL_MODELS = ["LogisticRegression", "RandomForest"]
STRATEGIES = ["RandomSampling", "EntropySampling", "MarginSampling", "QBC"]


def build_model(model_name: str, seed: int) -> Pipeline:
    """Return a leak-free Pipeline with fixed hyperparameters matching Class 4."""
    if model_name == "LogisticRegression":
        return Pipeline(
            [
                ("scaler", StandardScaler()),
                ("clf", LogisticRegression(max_iter=1000, random_state=seed)),
            ]
        )
    if model_name == "RandomForest":
        return Pipeline(
            [
                ("scaler", StandardScaler()),
                (
                    "clf",
                    RandomForestClassifier(
                        n_estimators=100,
                        random_state=seed,
                        n_jobs=1,
                    ),
                ),
            ]
        )
    if model_name == "MLP":
        return Pipeline(
            [
                ("scaler", StandardScaler()),
                (
                    "clf",
                    MLPClassifier(
                        hidden_layer_sizes=(32, 16),
                        max_iter=500,
                        random_state=seed,
                    ),
                ),
            ]
        )
    raise ValueError(f"Unknown model_name: {model_name}")


def entropy_scores(probs: np.ndarray) -> np.ndarray:
    """Binary Shannon entropy H(p) in bits; higher = more uncertain."""
    p = np.clip(probs, 1e-12, 1.0 - 1e-12)
    return -(p * np.log2(p) + (1.0 - p) * np.log2(1.0 - p))


def margin_scores(probs: np.ndarray) -> np.ndarray:
    """Negative margin -|2p - 1|; higher = closer to 50/50 boundary."""
    return -np.abs(2.0 * probs - 1.0)


def qbc_kl_scores(probs_list: list[np.ndarray]) -> np.ndarray:
    """Average KL divergence to the committee consensus probability (Settles 2010, Sec. 3.2)."""
    P = np.stack([np.clip(p, 1e-12, 1.0 - 1e-12) for p in probs_list], axis=0)  # (C, N)
    P_mean = np.mean(P, axis=0, keepdims=True)  # (1, N)
    kl = P * np.log2(P / P_mean) + (1.0 - P) * np.log2((1.0 - P) / (1.0 - P_mean))
    return np.mean(kl, axis=0)


def evaluate_predictions(y_true: np.ndarray, y_pred: np.ndarray, y_prob: np.ndarray) -> dict:
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro")),
        "pos_recall": float(recall_score(y_true, y_pred, pos_label=1)),
        "neg_recall": float(recall_score(y_true, y_pred, pos_label=0)),
        "roc_auc": float(roc_auc_score(y_true, y_prob)),
    }


def compute_aulc(budgets: np.ndarray, scores: np.ndarray) -> float:
    """Normalized Area Under Learning Curve (average score over budget span)."""
    trapezoid_fn = getattr(np, "trapezoid", None) or np.trapz
    area = float(trapezoid_fn(scores, budgets))
    return area / float(budgets[-1] - budgets[0])


def first_budget_reaching(budgets: np.ndarray, scores: np.ndarray, threshold: float) -> int | None:
    hits = budgets[scores >= threshold]
    return int(hits[0]) if len(hits) > 0 else None


def init_seed_pool(y_pool: np.ndarray, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Exact same initial |L_0|=20 balanced split and pool shuffle as Class 4 run_baseline.py."""
    rng = np.random.default_rng(seed)
    pos_pool = np.where(y_pool == 1)[0]
    neg_pool = np.where(y_pool == 0)[0]

    init_pos = rng.choice(pos_pool, size=INIT_PER_CLASS, replace=False)
    init_neg = rng.choice(neg_pool, size=INIT_PER_CLASS, replace=False)
    labeled = np.concatenate([init_pos, init_neg])
    rng.shuffle(labeled)

    labeled_set = set(labeled.tolist())
    unlabeled = np.array([i for i in range(len(y_pool)) if i not in labeled_set], dtype=int)
    rng.shuffle(unlabeled)
    return labeled, unlabeled


def load_locked_split() -> tuple[np.ndarray, np.ndarray]:
    split_file = RESULTS_DIR / "locked_split_indices.json"
    if not split_file.exists():
        raise FileNotFoundError(
            f"Missing {split_file}. Run code/data_audit.py first to generate the locked split."
        )
    payload = json.loads(split_file.read_text(encoding="utf-8"))
    return np.array(payload["train_indices"], dtype=int), np.array(payload["test_indices"], dtype=int)


def run_experiments() -> dict:
    warnings.filterwarnings("ignore", category=ConvergenceWarning)
    t0 = time.perf_counter()
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(DATA_PATH)
    X_all = df[FEATURES].to_numpy(dtype=float)
    y_all = (df[TARGET_COL] == "positive").astype(int).to_numpy()

    train_idx, test_idx = load_locked_split()
    X_pool, y_pool = X_all[train_idx], y_all[train_idx]
    X_test, y_test = X_all[test_idx], y_all[test_idx]

    # Identify known physiological anomalies inside the training pool (from Class 4 Data Audit)
    pool_df = df.iloc[train_idx].reset_index(drop=True)
    idx_1111 = set(np.where(pool_df["impluse"] > 300)[0].tolist())  # 3 rows (impluse=1111)
    idx_bp_err = set(np.where(pool_df["pressurelow"] >= pool_df["pressurehight"])[0].tolist())
    idx_any_anom = set(
        np.where(
            (pool_df["impluse"] > 220)
            | (pool_df["impluse"] < 35)
            | (pool_df["pressurelow"] >= pool_df["pressurehight"])
            | (pool_df["pressurehight"] < 70)
        )[0].tolist()
    )

    # Load Full-Data Upper Bounds from Class 4 baseline_summary.json for exact 95% targets
    baseline_summary = json.loads((RESULTS_DIR / "baseline_summary.json").read_text(encoding="utf-8"))
    full_data = baseline_summary["full_data_upper_bound"]

    curve_rows: list[dict] = []
    diag_rows: list[dict] = []
    cm_at_100 = {(s, m): np.zeros((2, 2), dtype=float) for s in STRATEGIES for m in EVAL_MODELS}
    cm_at_300 = {(s, m): np.zeros((2, 2), dtype=float) for s in STRATEGIES for m in EVAL_MODELS}

    def run_strategy_loop(
        eval_models: list[str],
        strategy: str,
        query_model_name: str | None = None,
    ) -> None:
        for seed in SEEDS:
            labeled, unlabeled = init_seed_pool(y_pool, seed)
            n_steps = (MAX_BUDGET - len(labeled)) // STEP_SIZE + 1  # 29 steps: 20..300

            queried_1111_budgets: list[int] = []
            # Track how close queried batches (steps 0..7, i.e., budgets 20->100) are to each eval model's 0.50 boundary
            early_boundary_dist = {m: [] for m in eval_models}
            # Track anomaly counts at key budgets
            snap = {}

            for step in range(n_steps):
                n_cur = len(labeled)
                X_L, y_L = X_pool[labeled], y_pool[labeled]

                fitted: dict[str, Pipeline] = {}
                for m in eval_models:
                    pipe = build_model(m, seed)
                    pipe.fit(X_L, y_L)
                    fitted[m] = pipe

                    y_pred = pipe.predict(X_test)
                    y_prob = pipe.predict_proba(X_test)[:, 1]
                    metrics = evaluate_predictions(y_test, y_pred, y_prob)
                    curve_rows.append(
                        {
                            "strategy": strategy,
                            "model": m,
                            "seed": seed,
                            "step": step,
                            "n_labels": int(n_cur),
                            **metrics,
                        }
                    )
                    if n_cur == 100:
                        cm_at_100[(strategy, m)] += confusion_matrix(y_test, y_pred, labels=[0, 1])
                    elif n_cur == 300:
                        cm_at_300[(strategy, m)] += confusion_matrix(y_test, y_pred, labels=[0, 1])

                labeled_set = set(labeled.tolist())
                if n_cur in (60, 100, 300):
                    snap[n_cur] = {
                        "n_1111": len(labeled_set & idx_1111),
                        "n_bp_err": len(labeled_set & idx_bp_err),
                        "n_any_anom": len(labeled_set & idx_any_anom),
                        "pos_frac": float(y_L.mean()),
                        "troponin_std": float(X_L[:, 7].std()),
                        "troponin_q95": float(np.quantile(X_L[:, 7], 0.95)),
                        "troponin_max": float(X_L[:, 7].max()),
                        "kcm_std": float(X_L[:, 6].std()),
                        "kcm_q95": float(np.quantile(X_L[:, 6], 0.95)),
                    }

                if n_cur < MAX_BUDGET:
                    X_U = X_pool[unlabeled]
                    if strategy == "RandomSampling":
                        take_idx = np.arange(STEP_SIZE)
                    elif strategy == "EntropySampling":
                        assert query_model_name is not None
                        u_probs = fitted[query_model_name].predict_proba(X_U)[:, 1]
                        scores = entropy_scores(u_probs)
                        take_idx = np.argsort(-scores, kind="stable")[:STEP_SIZE]
                    elif strategy == "MarginSampling":
                        assert query_model_name is not None
                        u_probs = fitted[query_model_name].predict_proba(X_U)[:, 1]
                        scores = margin_scores(u_probs)
                        take_idx = np.argsort(-scores, kind="stable")[:STEP_SIZE]
                    elif strategy == "QBC":
                        # 3-member heterogeneous committee: LogReg + RandomForest + MLP
                        c_lr = fitted.get("LogisticRegression") or build_model("LogisticRegression", seed).fit(X_L, y_L)
                        c_rf = fitted.get("RandomForest") or build_model("RandomForest", seed).fit(X_L, y_L)
                        c_mlp = build_model("MLP", seed).fit(X_L, y_L)
                        p_list = [
                            c_lr.predict_proba(X_U)[:, 1],
                            c_rf.predict_proba(X_U)[:, 1],
                            c_mlp.predict_proba(X_U)[:, 1],
                        ]
                        scores = qbc_kl_scores(p_list)
                        take_idx = np.argsort(-scores, kind="stable")[:STEP_SIZE]
                    else:
                        raise ValueError(f"Unknown strategy: {strategy}")

                    # Record distance from each evaluated model's 0.50 decision boundary on early queries (20->100)
                    if n_cur < 100:
                        for m in eval_models:
                            p_chosen = fitted[m].predict_proba(X_U[take_idx])[:, 1]
                            early_boundary_dist[m].extend(np.abs(p_chosen - 0.5).tolist())

                    chosen = unlabeled[take_idx]
                    for idx_val in chosen:
                        if int(idx_val) in idx_1111:
                            queried_1111_budgets.append(int(n_cur + STEP_SIZE))

                    keep_mask = np.ones(len(unlabeled), dtype=bool)
                    keep_mask[take_idx] = False
                    unlabeled = unlabeled[keep_mask]
                    labeled = np.concatenate([labeled, chosen])

            for m in eval_models:
                diag_rows.append(
                    {
                        "strategy": strategy,
                        "model": m,
                        "seed": seed,
                        "n_1111_at_60": snap[60]["n_1111"],
                        "n_1111_at_100": snap[100]["n_1111"],
                        "n_1111_at_300": snap[300]["n_1111"],
                        "n_bp_err_at_100": snap[100]["n_bp_err"],
                        "n_any_anom_at_100": snap[100]["n_any_anom"],
                        "n_any_anom_at_300": snap[300]["n_any_anom"],
                        "first_1111_budget": min(queried_1111_budgets) if queried_1111_budgets else -1,
                        "pos_frac_at_100": snap[100]["pos_frac"],
                        "pos_frac_at_300": snap[300]["pos_frac"],
                        "early_boundary_dist_mean": float(np.mean(early_boundary_dist[m])),
                        "troponin_std_at_300": snap[300]["troponin_std"],
                        "troponin_q95_at_300": snap[300]["troponin_q95"],
                        "kcm_std_at_300": snap[300]["kcm_std"],
                        "kcm_q95_at_300": snap[300]["kcm_q95"],
                    }
                )

    # Run all 4 strategies cleanly (model-agnostic loops run once per seed to avoid redundant fits)
    print("Running RandomSampling...", flush=True)
    run_strategy_loop(EVAL_MODELS, "RandomSampling")

    for m in EVAL_MODELS:
        print(f"Running EntropySampling & MarginSampling for {m}...", flush=True)
        run_strategy_loop([m], "EntropySampling", query_model_name=m)
        run_strategy_loop([m], "MarginSampling", query_model_name=m)

    print("Running QBC (LogReg + RandomForest + MLP committee)...", flush=True)
    run_strategy_loop(EVAL_MODELS, "QBC")

    raw_df = pd.DataFrame(curve_rows)
    raw_df.to_csv(RESULTS_DIR / "al_learning_curves_raw.csv", index=False)

    diag_df = pd.DataFrame(diag_rows)
    diag_df.to_csv(RESULTS_DIR / "al_query_diagnostics_raw.csv", index=False)

    summary_df = (
        raw_df.groupby(["strategy", "model", "n_labels"], as_index=False)
        .agg(
            accuracy_mean=("accuracy", "mean"),
            accuracy_std=("accuracy", "std"),
            macro_f1_mean=("macro_f1", "mean"),
            macro_f1_std=("macro_f1", "std"),
            roc_auc_mean=("roc_auc", "mean"),
            roc_auc_std=("roc_auc", "std"),
            pos_recall_mean=("pos_recall", "mean"),
            neg_recall_mean=("neg_recall", "mean"),
        )
        .sort_values(["model", "strategy", "n_labels"])
    )
    summary_df.to_csv(RESULTS_DIR / "al_learning_curves_summary.csv", index=False)

    # Aggregate metrics, paired comparisons vs RandomSampling, and query diagnostics
    results_summary: dict[str, dict] = {}
    for m in EVAL_MODELS:
        target_f1 = full_data[m]["target_95_macro_f1"]
        target_acc = full_data[m]["target_95_accuracy"]
        results_summary[m] = {}

        # Precompute per-seed Random baseline arrays for paired statistics
        rand_aulc_f1 = []
        rand_lbl95_f1 = []
        for seed in SEEDS:
            sub_r = raw_df[
                (raw_df["model"] == m) & (raw_df["strategy"] == "RandomSampling") & (raw_df["seed"] == seed)
            ].sort_values("n_labels")
            rand_aulc_f1.append(compute_aulc(sub_r["n_labels"].to_numpy(), sub_r["macro_f1"].to_numpy()))
            rand_lbl95_f1.append(first_budget_reaching(sub_r["n_labels"].to_numpy(), sub_r["macro_f1"].to_numpy(), target_f1))
        rand_aulc_f1_arr = np.array(rand_aulc_f1, dtype=float)
        rand_lbl95_f1_arr = np.array(rand_lbl95_f1, dtype=float)

        for strat in STRATEGIES:
            aulc_f1_list, aulc_acc_list = [], []
            lbl95_f1_list, lbl95_acc_list = [], []
            at_pts = {b: [] for b in (20, 40, 60, 100, 200, 300)}

            for seed in SEEDS:
                sub = raw_df[
                    (raw_df["model"] == m) & (raw_df["strategy"] == strat) & (raw_df["seed"] == seed)
                ].sort_values("n_labels")
                b = sub["n_labels"].to_numpy()
                f1s = sub["macro_f1"].to_numpy()
                accs = sub["accuracy"].to_numpy()
                aulc_f1_list.append(compute_aulc(b, f1s))
                aulc_acc_list.append(compute_aulc(b, accs))
                lbl95_f1_list.append(first_budget_reaching(b, f1s, target_f1))
                lbl95_acc_list.append(first_budget_reaching(b, accs, target_acc))
                for pt in at_pts:
                    at_pts[pt].append(float(sub.loc[sub["n_labels"] == pt, "macro_f1"].iloc[0]))

            aulc_f1_arr = np.array(aulc_f1_list, dtype=float)
            valid_f1 = [x for x in lbl95_f1_list if x is not None]
            valid_acc = [x for x in lbl95_acc_list if x is not None]

            # Paired comparison against RandomSampling across the 5 locked seeds
            delta_aulc = aulc_f1_arr - rand_aulc_f1_arr
            if strat != "RandomSampling":
                t_stat, p_val = stats.ttest_rel(aulc_f1_arr, rand_aulc_f1_arr)
                t_stat_val = float(t_stat) if not np.isnan(t_stat) else None
                p_val_val = float(p_val) if not np.isnan(p_val) else None
                wins_aulc = int(np.sum(aulc_f1_arr > rand_aulc_f1_arr))
                # Saved labels (%) from mean budgets (positive = saved labels, negative = needed more labels)
                mean_lbl = float(np.mean(valid_f1))
                mean_rand = float(np.mean(rand_lbl95_f1_arr))
                saved_labels_pct = float((1.0 - mean_lbl / mean_rand) * 100.0)
                wins_or_ties_lbl95 = int(np.sum(np.array(lbl95_f1_list) <= rand_lbl95_f1_arr))
                strict_wins_lbl95 = int(np.sum(np.array(lbl95_f1_list) < rand_lbl95_f1_arr))
            else:
                t_stat_val, p_val_val = None, None
                wins_aulc = 0
                saved_labels_pct = 0.0
                wins_or_ties_lbl95 = 0
                strict_wins_lbl95 = 0

            dsub = diag_df[(diag_df["model"] == m) & (diag_df["strategy"] == strat)]

            results_summary[m][strat] = {
                "aulc_macro_f1_per_seed": [round(float(x), 6) for x in aulc_f1_list],
                "aulc_macro_f1_mean": float(np.mean(aulc_f1_arr)),
                "aulc_macro_f1_std": float(np.std(aulc_f1_arr, ddof=1)),
                "aulc_accuracy_mean": float(np.mean(aulc_acc_list)),
                "aulc_accuracy_std": float(np.std(aulc_acc_list, ddof=1)),
                "delta_aulc_vs_random_per_seed": [round(float(x), 6) for x in delta_aulc.tolist()],
                "delta_aulc_vs_random_mean": float(np.mean(delta_aulc)),
                "delta_aulc_vs_random_std": float(np.std(delta_aulc, ddof=1)),
                "paired_ttest_aulc_t": t_stat_val,
                "paired_ttest_aulc_p": p_val_val,
                "seed_wins_aulc_vs_random": wins_aulc,
                "labels_to_95_macro_f1_per_seed": lbl95_f1_list,
                "labels_to_95_macro_f1_mean": float(np.mean(valid_f1)) if valid_f1 else None,
                "labels_to_95_macro_f1_std": float(np.std(valid_f1, ddof=1)) if len(valid_f1) > 1 else 0.0,
                "labels_to_95_accuracy_per_seed": lbl95_acc_list,
                "labels_to_95_accuracy_mean": float(np.mean(valid_acc)) if valid_acc else None,
                "labels_to_95_accuracy_std": float(np.std(valid_acc, ddof=1)) if len(valid_acc) > 1 else 0.0,
                "saved_labels_pct_vs_random": round(saved_labels_pct, 2),
                "seed_strict_wins_lbl95": strict_wins_lbl95,
                "seed_wins_or_ties_lbl95": wins_or_ties_lbl95,
                "macro_f1_at_budget": {
                    str(pt): [float(np.mean(vals)), float(np.std(vals, ddof=1))]
                    for pt, vals in at_pts.items()
                },
                "confusion_matrix_100_mean": (cm_at_100[(strat, m)] / len(SEEDS)).round(2).tolist(),
                "confusion_matrix_300_mean": (cm_at_300[(strat, m)] / len(SEEDS)).round(2).tolist(),
                "diagnostics": {
                    "n_1111_at_60_mean": float(dsub["n_1111_at_60"].mean()),
                    "n_1111_at_100_mean": float(dsub["n_1111_at_100"].mean()),
                    "n_1111_at_300_mean": float(dsub["n_1111_at_300"].mean()),
                    "n_bp_err_at_100_mean": float(dsub["n_bp_err_at_100"].mean()),
                    "n_any_anom_at_100_mean": float(dsub["n_any_anom_at_100"].mean()),
                    "n_any_anom_at_300_mean": float(dsub["n_any_anom_at_300"].mean()),
                    "pos_frac_at_100_mean": float(dsub["pos_frac_at_100"].mean()),
                    "pos_frac_at_300_mean": float(dsub["pos_frac_at_300"].mean()),
                    "early_boundary_dist_mean": float(dsub["early_boundary_dist_mean"].mean()),
                    "troponin_std_at_300_mean": float(dsub["troponin_std_at_300"].mean()),
                    "troponin_q95_at_300_mean": float(dsub["troponin_q95_at_300"].mean()),
                    "kcm_std_at_300_mean": float(dsub["kcm_std_at_300"].mean()),
                    "kcm_q95_at_300_mean": float(dsub["kcm_q95_at_300"].mean()),
                },
            }

    elapsed = time.perf_counter() - t0
    report = {
        "protocol": {
            "dataset": DATA_PATH.name,
            "n_train_pool": int(len(train_idx)),
            "n_test_locked": int(len(test_idx)),
            "seeds": SEEDS,
            "initial_labels": INIT_PER_CLASS * 2,
            "step_size": STEP_SIZE,
            "max_budget": MAX_BUDGET,
            "n_steps": 29,
            "strategies": STRATEGIES,
            "qbc_committee": [
                "LogisticRegression(max_iter=1000)",
                "RandomForestClassifier(n_estimators=100, n_jobs=1)",
                "MLPClassifier(hidden_layer_sizes=(32, 16), max_iter=500)",
            ],
            "qbc_disagreement": "Average KL divergence to committee consensus (Settles 2010, Sec. 3.2)",
            "zero_leakage": "StandardScaler fitted strictly inside sklearn Pipeline on current L_t",
        },
        "pool_reference_stats": {
            "n_1111_in_pool": len(idx_1111),
            "n_bp_err_in_pool": len(idx_bp_err),
            "n_any_anom_in_pool": len(idx_any_anom),
            "troponin_std_full_pool": float(X_pool[:, 7].std()),
            "troponin_q95_full_pool": float(np.quantile(X_pool[:, 7], 0.95)),
            "kcm_std_full_pool": float(X_pool[:, 6].std()),
            "kcm_q95_full_pool": float(np.quantile(X_pool[:, 6], 0.95)),
        },
        "environment": {
            "python": sys.version.split()[0],
            "platform": platform.platform(),
            "processor": platform.processor() or platform.machine(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "scikit_learn": sklearn.__version__,
            "runtime_seconds": round(elapsed, 3),
        },
        "full_data_upper_bound": full_data,
        "results": results_summary,
    }
    (RESULTS_DIR / "al_summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"\n=== CLASS 5 ACTIVE LEARNING SUMMARY (Runtime: {elapsed:.2f}s) ===")
    for m in EVAL_MODELS:
        fd = full_data[m]
        print(f"\n[{m}] Full-Data F1 = {fd['macro_f1_mean']:.4f} | 95% Target = {fd['target_95_macro_f1']:.4f}")
        for strat in STRATEGIES:
            r = results_summary[m][strat]
            d = r["diagnostics"]
            p_str = f"p={r['paired_ttest_aulc_p']:.4f}" if r["paired_ttest_aulc_p"] is not None else "baseline"
            print(
                f"  {strat:16s} | AULC-F1={r['aulc_macro_f1_mean']:.4f}±{r['aulc_macro_f1_std']:.4f} "
                f"(Δ={r['delta_aulc_vs_random_mean']:+.4f}, {r['seed_wins_aulc_vs_random']}/5, {p_str}) | "
                f"@100={r['macro_f1_at_budget']['100'][0]:.3f} @300={r['macro_f1_at_budget']['300'][0]:.3f} | "
                f"Lbl95={r['labels_to_95_macro_f1_mean']:.1f}±{r['labels_to_95_macro_f1_std']:.1f} "
                f"(Saved={r['saved_labels_pct_vs_random']:+.1f}%) | "
                f"1111@100={d['n_1111_at_100_mean']:.2f}/3 Anom@100={d['n_any_anom_at_100_mean']:.2f} "
                f"BndDist={d['early_boundary_dist_mean']:.3f}"
            )
    return report


if __name__ == "__main__":
    run_experiments()
