"""Generate clean, high-DPI Class 5 figures for prezentacja.html.

Reads outputs produced by code/run_active_learning.py:
  - results/al_learning_curves_summary.csv
  - results/al_query_diagnostics_raw.csv
  - results/al_summary.json

Produces 3 publication-ready figures matching the Class 4 visual palette:
  - results/plots/fig4_al_learning_curves.png
  - results/plots/fig5_al_efficiency_bars.png
  - results/plots/fig6_al_failure_diagnostics.png
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"
PLOTS_DIR = RESULTS_DIR / "plots"

# Palette matching prezentacja.html and Class 4 plots
PRIMARY = "#1d4ed8"
CYAN = "#0284c7"
EMERALD = "#047857"
VIOLET = "#7c3aed"
AMBER = "#b45309"
RED = "#dc2626"
SLATE = "#334155"
MUTED = "#64748b"
GRID = "#e2e8f0"
BG = "#ffffff"


def setup_style() -> None:
    plt.rcParams.update(
        {
            "figure.facecolor": BG,
            "axes.facecolor": BG,
            "axes.edgecolor": "#cbd5e1",
            "axes.labelcolor": SLATE,
            "axes.titlecolor": "#0f172a",
            "xtick.color": SLATE,
            "ytick.color": SLATE,
            "text.color": "#0f172a",
            "font.family": "DejaVu Sans",
            "font.size": 10.2,
            "axes.titlesize": 12.0,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.2,
            "axes.grid": True,
            "grid.color": GRID,
            "grid.linestyle": "--",
            "grid.linewidth": 0.7,
            "legend.frameon": True,
            "legend.facecolor": "#ffffff",
            "legend.edgecolor": "#e2e8f0",
        }
    )


def plot_al_learning_curves() -> None:
    summary_df = pd.read_csv(RESULTS_DIR / "al_learning_curves_summary.csv")
    report = json.loads((RESULTS_DIR / "al_summary.json").read_text(encoding="utf-8"))
    full = report["full_data_upper_bound"]
    res = report["results"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=220)
    fig.subplots_adjust(wspace=0.23, left=0.065, right=0.985, top=0.84, bottom=0.16)

    panels = [
        (ax1, "LogisticRegression", "1. Logistic Regression: Macro F1 (5 Seeds)", (0.56, 0.99)),
        (ax2, "RandomForest", "2. Random Forest: Macro F1 (5 Seeds)", (0.74, 1.005)),
    ]

    styles = [
        ("RandomSampling", "Random Sampling (Baseline)", MUTED, "--", None, 2.0, 0.10),
        ("EntropySampling", "Entropy Sampling", PRIMARY, "-", "o", 2.5, 0.14),
        ("MarginSampling", "Margin Sampling (≈ Entropy)", CYAN, ":", "x", 2.1, 0.0),
        ("QBC", "QBC (LR + RF + MLP)", VIOLET, "-", "^", 2.2, 0.11),
    ]

    for ax, model_name, title, ylim in panels:
        for strat, label, color, ls, marker, lw, alpha in styles:
            sub = summary_df[
                (summary_df["model"] == model_name) & (summary_df["strategy"] == strat)
            ].sort_values("n_labels")
            x = sub["n_labels"].to_numpy()
            mean = sub["macro_f1_mean"].to_numpy()
            std = sub["macro_f1_std"].to_numpy()

            ax.plot(
                x,
                mean,
                color=color,
                linestyle=ls,
                linewidth=lw,
                marker=marker,
                markersize=4.5 if marker == "x" else 4.0,
                markevery=3,
                label=label,
                zorder=5 if strat == "MarginSampling" else 4,
            )
            if alpha > 0:
                ax.fill_between(
                    x,
                    np.clip(mean - std, 0.0, 1.0),
                    np.clip(mean + std, 0.0, 1.0),
                    color=color,
                    alpha=alpha,
                    zorder=2,
                )

        fd_val = full[model_name]["macro_f1_mean"]
        t95_val = full[model_name]["target_95_macro_f1"]
        ax.axhline(fd_val, color="#0f172a", linestyle="--", linewidth=1.25, alpha=0.75, zorder=3)
        ax.axhline(t95_val, color=EMERALD, linestyle=":", linewidth=1.25, alpha=0.85, zorder=3)

        if model_name == "LogisticRegression":
            ax.text(
                302,
                fd_val + 0.008,
                f"Full-Data (989): {fd_val:.1%}",
                color="#0f172a",
                fontsize=8.3,
                fontweight="bold",
                ha="right",
                va="bottom",
            )
            ax.text(
                302,
                t95_val - 0.012,
                f"95% Target: {t95_val:.1%}",
                color=EMERALD,
                fontsize=8.2,
                fontweight="bold",
                ha="right",
                va="top",
            )
            ent_300 = res[model_name]["EntropySampling"]["macro_f1_at_budget"]["300"][0]
            gain_pp = (ent_300 - fd_val) * 100.0
            ax.annotate(
                f"Entropy/Margin @300: {ent_300:.1%}\n(+{gain_pp:.1f} pp above Full-Data!)",
                xy=(295, ent_300),
                xytext=(32, 0.905),
                fontsize=8.2,
                fontweight="bold",
                color=PRIMARY,
                arrowprops=dict(arrowstyle="->", color=PRIMARY, lw=1.2, connectionstyle="arc3,rad=-0.08"),
                bbox=dict(boxstyle="round,pad=0.28", fc="#eff6ff", ec="#bfdbfe", lw=0.9),
                zorder=7,
            )
            ax.legend(loc="lower right", fontsize=8.0)
        else:
            ax.text(
                302,
                fd_val + 0.004,
                f"Full-Data (989): {fd_val:.1%}",
                color="#0f172a",
                fontsize=8.3,
                fontweight="bold",
                ha="right",
                va="bottom",
            )
            ax.text(
                302,
                t95_val - 0.005,
                f"95% Target: {t95_val:.1%}",
                color=EMERALD,
                fontsize=8.2,
                fontweight="bold",
                ha="right",
                va="top",
            )
            ent_100 = res[model_name]["EntropySampling"]["macro_f1_at_budget"]["100"][0]
            qbc_60 = res[model_name]["QBC"]["macro_f1_at_budget"]["60"][0]
            ax.annotate(
                f"Entropy/Margin hits {ent_100:.1%}\nat 100 labels (= Full-Data)",
                xy=(100, ent_100),
                xytext=(138, 0.870),
                fontsize=8.1,
                fontweight="bold",
                color=PRIMARY,
                arrowprops=dict(arrowstyle="->", color=PRIMARY, lw=1.2),
                bbox=dict(boxstyle="round,pad=0.28", fc="#eff6ff", ec="#bfdbfe", lw=0.9),
                zorder=7,
            )
            ax.annotate(
                f"QBC failure: dips to {qbc_60:.1%}\n(needs 112 vs 58 labels)",
                xy=(60, qbc_60),
                xytext=(34, 0.768),
                fontsize=8.0,
                fontweight="bold",
                color=RED,
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.2),
                bbox=dict(boxstyle="round,pad=0.26", fc="#fff1f2", ec="#fecdd3", lw=0.9),
                zorder=7,
            )
            ax.legend(loc="lower right", fontsize=7.9)

        ax.set_xlim(15, 308)
        ax.set_ylim(*ylim)
        ax.set_xlabel("Number of Labeled Patients (Budget)")
        ax.set_ylabel("Macro F1-Score (Locked Test Set, n=330)")
        ax.set_title(title)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

    fig.savefig(PLOTS_DIR / "fig4_al_learning_curves.png", dpi=220, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def plot_al_efficiency_bars() -> None:
    report = json.loads((RESULTS_DIR / "al_summary.json").read_text(encoding="utf-8"))
    res = report["results"]
    seeds = report["protocol"]["seeds"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.3), dpi=220)
    fig.subplots_adjust(wspace=0.28, left=0.065, right=0.985, top=0.83, bottom=0.17)

    # Panel 1: Labels needed to reach 95% of Full-Data Macro F1 (grouped by model)
    models = ["LogisticRegression", "RandomForest"]
    model_labels = ["Logistic Regression\n(Target: 71.6% F1)", "Random Forest\n(Target: 92.6% F1)"]
    strats = [
        ("RandomSampling", "Random", MUTED),
        ("EntropySampling", "Entropy", PRIMARY),
        ("MarginSampling", "Margin", CYAN),
        ("QBC", "QBC (KL)", VIOLET),
    ]

    x = np.arange(len(models))
    width = 0.19
    offsets = [-1.5 * width, -0.5 * width, 0.5 * width, 1.5 * width]

    for (strat, lbl, color), off in zip(strats, offsets):
        means = [res[m][strat]["labels_to_95_macro_f1_mean"] for m in models]
        stds = [res[m][strat]["labels_to_95_macro_f1_std"] for m in models]
        saved = [res[m][strat]["saved_labels_pct_vs_random"] for m in models]

        # Clip lower error bar at 0 for clean visual display
        yerr_low = [min(m_val - 10, s_val) for m_val, s_val in zip(means, stds)]
        bars = ax1.bar(
            x + off,
            means,
            width=width * 0.92,
            color=color,
            label=lbl,
            yerr=[yerr_low, stds],
            capsize=3,
            error_kw=dict(ecolor=SLATE, lw=1.0, alpha=0.75),
            zorder=3,
        )
        for idx_m, (bar, val, sav) in enumerate(zip(bars, means, saved)):
            err_top = val + stds[idx_m]
            if strat == "RandomSampling":
                txt = f"{val:.0f}\n(base)"
                tcol = SLATE
            else:
                sign_txt = f"-{sav:.0f}%" if sav >= 0 else f"+{abs(sav):.0f}%"
                txt = f"{val:.0f}\n({sign_txt})"
                tcol = EMERALD if sav >= 20 else (PRIMARY if sav > 0 else RED)
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                err_top + 4,
                txt,
                ha="center",
                va="bottom",
                fontsize=7.9,
                fontweight="bold",
                color=tcol,
            )

    ax1.set_xticks(x)
    ax1.set_xticklabels(model_labels, fontsize=9.8, fontweight="bold")
    ax1.set_ylim(0, 248)
    ax1.set_ylabel("Labels Needed for 95% Macro F1 (mean ± std)")
    ax1.set_title("1. Label Efficiency vs. Random Baseline (Lower = Better)")
    ax1.xaxis.grid(False)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper right", ncol=2, fontsize=8.2)

    # Panel 2: Paired AULC Gain vs. Random across all 5 seeds (bar = mean, dots = individual seeds)
    groups = [
        ("LogisticRegression", "EntropySampling", "LogReg\nEntropy/Margin", PRIMARY),
        ("LogisticRegression", "QBC", "LogReg\nQBC (KL)", VIOLET),
        ("RandomForest", "EntropySampling", "RF\nEntropy/Margin", EMERALD),
        ("RandomForest", "QBC", "RF\nQBC (KL)", RED),
    ]
    gx = np.arange(len(groups))
    ax2.axhline(0.0, color="#0f172a", linewidth=1.2, zorder=2)

    for i, (m, strat, lbl, color) in enumerate(groups):
        deltas = np.array(res[m][strat]["delta_aulc_vs_random_per_seed"], dtype=float)
        mean_d = float(np.mean(deltas))
        wins = res[m][strat]["seed_wins_aulc_vs_random"]
        pval = res[m][strat]["paired_ttest_aulc_p"]

        ax2.bar(i, mean_d, width=0.52, color=color, alpha=0.26, edgecolor=color, linewidth=1.8, zorder=3)
        # Jittered per-seed paired dots
        jitter = np.linspace(-0.14, 0.14, len(seeds))
        ax2.scatter(
            np.full(len(deltas), i) + jitter,
            deltas,
            color=color,
            s=34,
            edgecolor="#ffffff",
            linewidth=0.8,
            zorder=5,
            label="Individual seeds (n=5)" if i == 0 else None,
        )

        p_txt = "p<0.001" if pval < 0.001 else f"p={pval:.3f}"
        y_pos = max(deltas.max(), mean_d) + 0.011 if mean_d >= 0 else min(deltas.min(), mean_d) - 0.011
        va = "bottom" if mean_d >= 0 else "top"
        ax2.text(
            i,
            y_pos,
            f"{mean_d:+.3f}\n({wins}/5 wins, {p_txt})",
            ha="center",
            va=va,
            fontsize=8.1,
            fontweight="bold",
            color=color,
        )

    ax2.set_xticks(gx)
    ax2.set_xticklabels([g[2] for g in groups], fontsize=9.2, fontweight="bold")
    ax2.set_ylim(-0.105, 0.215)
    ax2.set_ylabel("Paired ΔAULC (Macro F1) vs. Random")
    ax2.set_title("2. Per-Seed Paired AULC Gain (5 Locked Seeds)")
    ax2.xaxis.grid(False)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.text(
        0.02,
        0.96,
        "Above 0 = beats Random | Below 0 = worse than Random",
        transform=ax2.transAxes,
        fontsize=8.0,
        color=MUTED,
        va="top",
    )

    fig.savefig(PLOTS_DIR / "fig5_al_efficiency_bars.png", dpi=220, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def plot_al_failure_diagnostics() -> None:
    report = json.loads((RESULTS_DIR / "al_summary.json").read_text(encoding="utf-8"))
    res = report["results"]
    pool_ref = report["pool_reference_stats"]

    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12.0, 4.15), dpi=220)
    fig.subplots_adjust(wspace=0.33, left=0.055, right=0.985, top=0.82, bottom=0.19)

    # Panel 1: Outlier Trap — anomalies picked by 100 labels
    p1_specs = [
        ("Random\nBaseline", res["RandomForest"]["RandomSampling"]["diagnostics"], MUTED),
        ("LR\nEntropy", res["LogisticRegression"]["EntropySampling"]["diagnostics"], PRIMARY),
        ("RF\nEntropy", res["RandomForest"]["EntropySampling"]["diagnostics"], EMERALD),
        ("QBC\n(LR+RF+MLP)", res["RandomForest"]["QBC"]["diagnostics"], RED),
    ]
    x1 = np.arange(len(p1_specs))
    w = 0.36
    vals_1111 = [s[1]["n_1111_at_100_mean"] for s in p1_specs]
    vals_anom = [s[1]["n_any_anom_at_100_mean"] for s in p1_specs]

    max_1111 = pool_ref["n_1111_in_pool"]
    max_anom = pool_ref["n_any_anom_in_pool"]
    b1 = ax1.bar(x1 - w / 2, vals_1111, width=w, color=RED, label=f"HR = 1111 (max {max_1111})")
    b2 = ax1.bar(x1 + w / 2, vals_anom, width=w, color=AMBER, alpha=0.82, label=f"All anomalies (max {max_anom})")
    for bar, v in zip(b1, vals_1111):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.14, f"{v:.1f}", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=RED)
    for bar, v in zip(b2, vals_anom):
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.14, f"{v:.1f}", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=AMBER)

    ax1.set_xticks(x1)
    ax1.set_xticklabels([s[0] for s in p1_specs], fontsize=8.3, fontweight="bold")
    ax1.set_ylim(0, 7.2)
    ax1.set_ylabel("Mean Error Rows Picked by 100 Labels")
    ax1.set_title("1. Outlier Trap (Settles Sec. 3.6)")
    ax1.xaxis.grid(False)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.legend(loc="upper left", fontsize=7.8)

    # Panel 2: Why QBC fails RF — distance of queried samples to RF's 0.50 boundary (steps 20->100)
    rf_ent_dist = res["RandomForest"]["EntropySampling"]["diagnostics"]["early_boundary_dist_mean"]
    rf_qbc_dist = res["RandomForest"]["QBC"]["diagnostics"]["early_boundary_dist_mean"]
    rf_rnd_dist = res["RandomForest"]["RandomSampling"]["diagnostics"]["early_boundary_dist_mean"]

    p2_labels = ["RF Entropy /\nMargin", "QBC\n(LR+RF+MLP)", "Random\nSampling"]
    p2_vals = [rf_ent_dist, rf_qbc_dist, rf_rnd_dist]
    p2_cols = [EMERALD, RED, MUTED]
    b_p2 = ax2.bar(np.arange(3), p2_vals, width=0.52, color=p2_cols)
    for bar, v, c in zip(b_p2, p2_vals, p2_cols):
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.012, f"{v:.3f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=c)

    ratio = rf_qbc_dist / max(rf_ent_dist, 1e-6)
    ax2.annotate(
        f"{ratio:.1f}× farther from\nRF's boundary!",
        xy=(0.74, rf_qbc_dist - 0.01),
        xytext=(0.24, 0.405),
        fontsize=8.2,
        fontweight="bold",
        color=RED,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=RED, lw=1.2, connectionstyle="arc3,rad=0.12"),
        bbox=dict(boxstyle="round,pad=0.25", fc="#fff1f2", ec="#fecdd3", lw=0.8),
    )

    ax2.set_xticks(np.arange(3))
    ax2.set_xticklabels(p2_labels, fontsize=8.5, fontweight="bold")
    ax2.set_ylim(0, 0.50)
    ax2.set_ylabel("Mean |P_RF(pos) − 0.50| on Queried Batch")
    ax2.set_title("2. Committee Mismatch on RF")
    ax2.xaxis.grid(False)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    # Panel 3: Why Active LogReg beats Full-Data (+18.2 pp) — Extreme Skew Avoidance
    full_trop = pool_ref["troponin_std_full_pool"]
    rnd_trop = res["LogisticRegression"]["RandomSampling"]["diagnostics"]["troponin_std_at_300_mean"]
    ent_trop = res["LogisticRegression"]["EntropySampling"]["diagnostics"]["troponin_std_at_300_mean"]

    full_kcm = pool_ref["kcm_std_full_pool"]
    rnd_kcm = res["LogisticRegression"]["RandomSampling"]["diagnostics"]["kcm_std_at_300_mean"]
    ent_kcm = res["LogisticRegression"]["EntropySampling"]["diagnostics"]["kcm_std_at_300_mean"]

    x3 = np.arange(3)
    w3 = 0.36
    trop_pct = [100.0, rnd_trop / full_trop * 100.0, ent_trop / full_trop * 100.0]
    kcm_pct = [100.0, rnd_kcm / full_kcm * 100.0, ent_kcm / full_kcm * 100.0]

    b3_t = ax3.bar(x3 - w3 / 2, trop_pct, width=w3 * 0.92, color=PRIMARY, label="troponin std (% of full)")
    b3_k = ax3.bar(x3 + w3 / 2, kcm_pct, width=w3 * 0.92, color=CYAN, label="kcm std (% of full)")

    for bar, v in zip(b3_t, trop_pct):
        ax3.text(bar.get_x() + bar.get_width() / 2, v + 2.5, f"{v:.0f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=PRIMARY)
    for bar, v in zip(b3_k, kcm_pct):
        ax3.text(bar.get_x() + bar.get_width() / 2, v + 2.5, f"{v:.0f}%", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=CYAN)

    ax3.annotate(
        "Skips extreme skew:\nF1: 75.4% → 93.6%!",
        xy=(2.05, 34),
        xytext=(2.0, 66),
        fontsize=8.0,
        fontweight="bold",
        color=PRIMARY,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=PRIMARY, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.25", fc="#eff6ff", ec="#bfdbfe", lw=0.8),
    )

    ax3.set_xticks(x3)
    ax3.set_xticklabels(["Full Pool\n(989 rows)", "Random\n@300", "LR Entropy\n@300"], fontsize=8.5, fontweight="bold")
    ax3.set_xlim(-0.55, 2.65)
    ax3.set_ylim(0, 134)
    ax3.set_ylabel("Feature Spread (% of Full-Pool Std)")
    ax3.set_title("3. Why Active LogReg Beats Full Data")
    ax3.xaxis.grid(False)
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    ax3.legend(loc="upper right", fontsize=7.5)

    fig.savefig(PLOTS_DIR / "fig6_al_failure_diagnostics.png", dpi=220, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def main() -> None:
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    setup_style()
    plot_al_learning_curves()
    plot_al_efficiency_bars()
    plot_al_failure_diagnostics()
    print("Saved 3 Class 5 plots to:", PLOTS_DIR)


if __name__ == "__main__":
    main()
