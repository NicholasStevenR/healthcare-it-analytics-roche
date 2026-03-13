"""
Roche Diagnostics Canada Project 2: Companion Diagnostics & NGS Adoption Analytics
XmR (CDx test volume) + p-chart (NGS/CGP adoption rate)
Author: Nicholas Steven | github.com/nicholasstevenr
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE   = "#1F4E79"
ORANGE = "#E36C09"
TEAL   = "#00B0A8"
RED    = "#C00000"
LGREY  = "#F2F2F2"

np.random.seed(47)

def cdx_xmr(n=24):
    base  = 4240.0
    noise = np.random.normal(0, 80, n)
    x = base + noise
    x[5]  = 6284.0   # pembrolizumab PD-L1 indication expansion
    x[13] = 2842.0   # CDx lab consolidation + OHIP moratorium
    x[20] = 5842.0   # FOUNDATION One CDx + HER2-low launch
    mr     = np.abs(np.diff(x))
    mr_bar = mr.mean()
    x_bar  = x.mean()
    sigma  = mr_bar / 1.128
    ucl    = x_bar + 3 * sigma
    lcl    = max(0, x_bar - 3 * sigma)
    return x, x_bar, ucl, lcl

def ngs_pchart(n=24):
    p_bar = 0.284
    ni    = 8420
    ucl   = p_bar + 3 * np.sqrt(p_bar * (1 - p_bar) / ni)
    lcl   = max(0, p_bar - 3 * np.sqrt(p_bar * (1 - p_bar) / ni))
    base  = np.random.normal(p_bar, 0.003, n)
    p     = np.clip(base, p_bar - 0.01, p_bar + 0.01)
    p[6]  = 0.314   # Ontario precision oncology strategy
    p[14] = 0.258   # NGS TAT crisis
    p[21] = 0.324   # CADTH pan-tumour recommendation
    return p, p_bar, ucl, lcl

def plot_charts():
    months = [f"M{i+1}" for i in range(24)]
    x_vals, x_bar, ucl_x, lcl_x = cdx_xmr()
    p_vals, p_bar, ucl_p, lcl_p = ngs_pchart()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
    fig.patch.set_facecolor("white")

    # Left: CDx Volume XmR
    ax1.set_facecolor(LGREY)
    ax1.plot(range(24), x_vals, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax1.axhline(x_bar, color=TEAL, linestyle="--", linewidth=1.2, label=f"X-bar={x_bar:.0f}")
    ax1.axhline(ucl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_x:.0f}")
    ax1.axhline(lcl_x, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_x:.0f}")

    ooc = [i for i in range(24) if x_vals[i] > ucl_x or x_vals[i] < lcl_x]
    for i in ooc:
        ax1.plot(i, x_vals[i], "o", color=ORANGE, markersize=9, zorder=4)

    ann = {5: "Pembro\nPD-L1 Exp.", 13: "Lab Consol.\nMoratorium", 20: "F1CDx +\nHER2-Low"}
    for i, lbl in ann.items():
        offset = 10 if x_vals[i] > x_bar else -40
        ax1.annotate(lbl, (i, x_vals[i]), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    # CDx mix breakdown
    cats   = ["PD-L1\n44.4%", "HER2\n28.4%", "KRAS\n14.4%", "F1CDx\n12.8%"]
    c_vals = [1882.6, 1204.2, 610.6, 542.7]
    c_col  = [BLUE, TEAL, ORANGE, RED]
    for j, (lbl, val, col) in enumerate(zip(cats, c_vals, c_col)):
        ax1.bar(14.5 + j * 1.9, val * 0.18, 1.5, bottom=lcl_x + 30,
                color=col, alpha=0.82, zorder=3)
        ax1.text(14.5 + j * 1.9, lcl_x + 30 + val * 0.18 + 15, lbl.split("\n")[1],
                 ha="center", fontsize=5.5, fontweight="bold")
        ax1.text(14.5 + j * 1.9, lcl_x - 90, lbl.split("\n")[0], ha="center", fontsize=5.5, color=col)

    ax1.set_xticks(range(24))
    ax1.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax1.set_ylabel("Companion Diagnostics Tests / Month", fontsize=8)
    ax1.set_title("CDx Test Volume XmR\n(X-bar=4,240 | Pembro Expansion +48% | HER2-Low + F1CDx +38%)", fontsize=9, fontweight="bold", color=BLUE)
    ax1.legend(fontsize=7)
    ax1.grid(axis="y", alpha=0.4)
    ax1.tick_params(axis="y", labelsize=8)

    # Right: NGS Adoption p-chart
    ax2.set_facecolor(LGREY)
    ax2.plot(range(24), p_vals * 100, color=BLUE, marker="o", markersize=4, linewidth=1.6, zorder=3)
    ax2.axhline(p_bar * 100, color=TEAL, linestyle="--", linewidth=1.2, label=f"p-bar={p_bar*100:.1f}%")
    ax2.axhline(ucl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"UCL={ucl_p*100:.1f}%")
    ax2.axhline(lcl_p * 100, color=RED,  linestyle=":",  linewidth=1.2, label=f"LCL={lcl_p*100:.1f}%")

    ooc_p = [i for i in range(24) if p_vals[i] > ucl_p or p_vals[i] < lcl_p]
    for i in ooc_p:
        ax2.plot(i, p_vals[i] * 100, "o", color=ORANGE, markersize=9, zorder=4)

    ann_p = {6: "ON Precision\nOncology", 14: "NGS TAT\nCrisis", 21: "CADTH\nPan-Tumour"}
    for i, lbl in ann_p.items():
        offset = 12 if p_vals[i] > p_bar else -30
        ax2.annotate(lbl, (i, p_vals[i] * 100), textcoords="offset points",
                     xytext=(0, offset), fontsize=6.5, ha="center", color=ORANGE, fontweight="bold")

    ax2.set_xticks(range(24))
    ax2.set_xticklabels(months, fontsize=6.5, rotation=45)
    ax2.set_ylabel("Eligible Cancer Patients Receiving NGS/CGP (%)", fontsize=8)
    ax2.set_title("NGS/CGP Adoption p-Chart\n(p-bar=28.4% | Academic Mandate +3.0pp | TAT Crisis -2.6pp | CADTH +4.0pp)", fontsize=9, fontweight="bold", color=BLUE)
    ax2.legend(fontsize=7, loc="upper left")
    ax2.grid(axis="y", alpha=0.4)
    ax2.tick_params(axis="y", labelsize=8)

    fig.text(0.5, 0.01, "Nicholas Steven - github.com/nicholasstevenr",
             ha="center", fontsize=7, color="#888888", style="italic")
    plt.tight_layout(rect=[0, 0.04, 1, 1])
    out = "/sessions/focused-epic-turing/mnt/job application/Applications/Roche/chart_p2.png"
    plt.savefig(out, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  Saved: {out}")

if __name__ == "__main__":
    plot_charts()
