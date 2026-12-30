"""Schematic figures for the study pages (no IBL data needed).

    python notes/study/figures/make_figures.py

Writes, next to this script:
    D1_design.png               the three parts of phase 1 and how they connect
    M1_trial_and_features.png   trial events and the three hesitation features, on two simulated wheel traces
    P2_windows_and_design.png   phase 2: the spike-count windows and the cross-condition decoding design

The wheel traces in M1 are simulated for illustration; the feature values printed on the figure are
computed with the same function as notebook 02.
"""

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from scipy.ndimage import gaussian_filter1d

HERE = os.path.dirname(os.path.abspath(__file__))
C_BASE, C_ERR, C_ACC, GREY = "#4C78A8", "#E45756", "#7A5195", "#7F7F7F"
plt.rcParams.update(
    {
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def wheel_hesitation_features(timestamps, positions, start, end):
    """Copy of the function in notebooks/02_hesitation_features.ipynb."""
    t = np.asarray(timestamps, dtype=float)
    p = np.asarray(positions, dtype=float)
    if t.size < 5 or p.size < 5 or not np.isfinite(start) or not np.isfinite(end):
        return np.nan, np.nan
    keep = np.isfinite(t) & np.isfinite(p) & (t >= start) & (t <= end)
    t, p = t[keep], p[keep]
    if t.size < 5:
        return np.nan, np.nan
    smooth = gaussian_filter1d(p, sigma=2)
    delta = np.diff(smooth)
    scale = np.nanpercentile(np.abs(delta), 75)
    threshold = max(0.2 * scale, 1e-4)
    direction = np.sign(delta[np.abs(delta) > threshold])
    reversals = np.sum(direction[1:] * direction[:-1] < 0) if direction.size > 1 else 0
    path = np.sum(np.abs(delta))
    displacement = np.abs(smooth[-1] - smooth[0])
    excess_path = np.log1p(max(path / (displacement + 0.01) - 1, 0))
    return float(reversals), float(excess_path)


def box(ax, xy, w, h, text, color, fs=9.5):
    ax.add_patch(
        FancyBboxPatch(
            xy,
            w,
            h,
            boxstyle="round,pad=0.02,rounding_size=0.03",
            fc=matplotlib.colors.to_rgba(color, 0.12),
            ec=color,
            lw=1.4,
        )
    )
    ax.text(xy[0] + w / 2, xy[1] + h / 2, text, ha="center", va="center", fontsize=fs)


def arrow(ax, a, b, text=None, color="0.25", dy=0.035):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", lw=1.4, color=color))
    if text:
        ax.text(
            (a[0] + b[0]) / 2,
            (a[1] + b[1]) / 2 + dy,
            text,
            ha="center",
            va="bottom",
            fontsize=9,
            color=color,
            fontweight="bold",
        )


def design_figure():
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    ax.text(0.20, 0.95, "trial t − 1", ha="center", fontsize=11, fontweight="bold")
    ax.text(0.78, 0.95, "trial t", ha="center", fontsize=11, fontweight="bold")
    box(ax, (0.03, 0.62), 0.34, 0.22, "contrast of t − 1\n(stimulus uncertainty)", C_BASE)
    box(
        ax,
        (0.03, 0.30),
        0.34,
        0.22,
        "hesitation on t − 1\n(latency, reversals, excess path)",
        C_ACC,
    )
    box(
        ax,
        (0.03, 0.04),
        0.34,
        0.16,
        "outcome of t − 1 (win / loss)\nreward history before it",
        GREY,
    )
    box(ax, (0.60, 0.50), 0.36, 0.22, "choice on t:\nstay or shift", GREY)
    box(ax, (0.60, 0.10), 0.36, 0.22, "hesitation on t → error on t?", C_ERR)
    arrow(ax, (0.37, 0.73), (0.60, 0.64), "Part B")
    arrow(ax, (0.37, 0.41), (0.60, 0.57), "Part C")
    arrow(ax, (0.37, 0.12), (0.60, 0.53), None)
    ax.text(0.50, 0.24, "Parts B, C", ha="center", fontsize=9, color="0.25", fontweight="bold")
    ax.text(0.78, 0.36, "Part A", ha="center", fontsize=9, color=C_ERR, fontweight="bold")
    ax.text(
        0.50,
        -0.02,
        "Parts B and C: wins and losses analysed separately, current stimulus and block prior "
        "held constant",
        ha="center",
        fontsize=8.5,
        color="0.35",
    )
    fig.savefig(os.path.join(HERE, "D1_design.png"), bbox_inches="tight")
    plt.close(fig)


def simulated_traces():
    """Two wheel traces between stimulus onset (0 s) and response, sampled at 1 kHz."""
    rng = np.random.default_rng(3)
    t1 = np.arange(0, 0.35, 0.001)
    direct = 0.35 / (1 + np.exp(-(t1 - 0.22) / 0.025))  # one smooth turn
    t2 = np.arange(0, 0.80, 0.001)
    hesitant = (
        0.06 * np.exp(-(((t2 - 0.27) / 0.05) ** 2))  # starts one way ...
        - 0.05 * np.exp(-(((t2 - 0.42) / 0.05) ** 2))  # ... turns back ...
        + 0.35 / (1 + np.exp(-(t2 - 0.62) / 0.03))
    )  # ... then commits
    hesitant += rng.normal(0, 0.0015, t2.size).cumsum() * 0.02
    return (t1, direct, 0.18, 0.35), (t2, hesitant, 0.24, 0.80)


def measures_figure():
    fig = plt.figure(figsize=(11, 6.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[0.8, 2.2], hspace=0.45, wspace=0.25)

    ax = fig.add_subplot(gs[0, :])
    ax.set_xlim(-0.05, 1.05)
    ax.set_ylim(-0.6, 1)
    ax.axis("off")
    ax.plot([0, 1], [0, 0], color="0.3", lw=1.5)
    events = [
        (0.05, "stimulus onset\n(stimOn_times)"),
        (0.30, "first movement\n(firstMovement_times)"),
        (0.62, "response\n(response_times)"),
        (0.90, "feedback\n(feedback_times)"),
    ]
    for x, lab in events:
        ax.plot([x, x], [-0.12, 0.12], color="0.2", lw=1.5)
        ax.text(x, -0.25, lab, ha="center", va="top", fontsize=8.5)
    ax.annotate(
        "",
        xy=(0.30, 0.42),
        xytext=(0.05, 0.42),
        arrowprops=dict(arrowstyle="<->", color=C_BASE, lw=1.5),
    )
    ax.text(0.175, 0.52, "latency", ha="center", color=C_BASE, fontsize=9.5, fontweight="bold")
    ax.annotate(
        "",
        xy=(0.62, 0.78),
        xytext=(0.05, 0.78),
        arrowprops=dict(arrowstyle="<->", color=C_ACC, lw=1.5),
    )
    ax.text(
        0.335,
        0.86,
        "window for wheel reversals and excess path",
        ha="center",
        color=C_ACC,
        fontsize=9.5,
        fontweight="bold",
    )
    ax.set_title(
        "a  Trial events (IBL alf trial fields)", loc="left", fontsize=10.5, fontweight="bold"
    )

    for col, (trace, title) in enumerate(
        zip(simulated_traces(), ["b  Direct trial (simulated)", "c  Hesitant trial (simulated)"])
    ):
        t, pos, first_move, resp = trace
        rev, exc = wheel_hesitation_features(t, pos, 0.0, resp)
        smooth = gaussian_filter1d(pos, sigma=2)
        ax = fig.add_subplot(gs[1, col])
        ax.plot(t, pos, color="0.75", lw=1, label="wheel position")
        ax.plot(t, smooth, color=C_ACC, lw=2, label="smoothed (σ = 2 samples)")
        ax.axvline(0, color="0.3", ls=":", lw=1)
        ax.axvline(first_move, color=C_BASE, ls="--", lw=1)
        ax.axvline(resp, color="0.3", ls=":", lw=1)
        ax.annotate(
            "",
            xy=(resp * 0.98, smooth[-1]),
            xytext=(resp * 0.98, smooth[0]),
            arrowprops=dict(arrowstyle="<->", color=GREY, lw=1.2),
        )
        ax.text(
            resp * 0.96,
            smooth[0] + 0.2 * (smooth[-1] - smooth[0]),
            "net\ndisplacement",
            ha="right",
            va="center",
            fontsize=8,
            color=GREY,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"),
        )
        ax.text(
            0.03,
            0.97,
            f"latency = {first_move:.2f} s\nreversals = {rev:.0f}\nexcess path = {exc:.2f}",
            transform=ax.transAxes,
            va="top",
            fontsize=9,
            bbox=dict(boxstyle="round", fc="white", ec="0.8"),
        )
        ax.set_xlabel("time from stimulus onset (s)")
        ax.set_ylabel("wheel position (rad)" if col == 0 else "")
        ax.set_title(title, loc="left", fontsize=10.5, fontweight="bold")
        ax.set_ylim(-0.12, 0.45)
        if col == 0:
            ax.legend(loc="lower right", frameon=False, fontsize=8.5)
    fig.savefig(os.path.join(HERE, "M1_trial_and_features.png"), bbox_inches="tight")
    plt.close(fig)


def phase2_figure():
    fig = plt.figure(figsize=(11, 6.0))
    gs = fig.add_gridspec(2, 2, height_ratios=[0.75, 1.5], hspace=0.35, wspace=0.12)

    ax = fig.add_subplot(gs[0, :])
    ax.set_xlim(-1.0, 2.7)
    ax.set_ylim(-0.6, 1.45)
    ax.axis("off")
    ax.plot([-1.0, 2.7], [0, 0], color="0.3", lw=1.5)
    ev = {
        "stimulus onset": 0.0,
        "first movement": 0.95,
        "feedback": 1.45,
        "next stimulus onset": 2.5,
    }
    for lab, x in ev.items():
        ax.plot([x, x], [-0.12, 0.12], color="0.2", lw=1.5)
        ax.text(x, -0.22, lab, ha="center", va="top", fontsize=8.5)
    windows = [
        ("ITI\n[−600, −100] ms\n(N3)", -0.75, -0.15, C_BASE),
        ("stimulus\n[0, 100] ms\n(control P1)", 0.0, 0.12, GREY),
        ("pre-movement\n[−100, 0] ms\n(N1, N2, control P2)", 0.83, 0.95, C_ERR),
        ("ITI of the\nnext trial\n(N3)", 1.75, 2.35, C_BASE),
    ]
    for lab, a, b, c in windows:
        ax.add_patch(
            plt.Rectangle(
                (a, 0.18), b - a, 0.32, fc=matplotlib.colors.to_rgba(c, 0.25), ec=c, lw=1.2
            )
        )
        ax.text((a + b) / 2, 0.58, lab, ha="center", va="bottom", fontsize=8.5, color=c)
    ax.set_title(
        "a  Spike-count windows, aligned to trial events (time not to scale)",
        loc="left",
        fontsize=10.5,
        fontweight="bold",
    )

    rng = np.random.default_rng(5)
    handles = []
    for col, (title, ok) in enumerate(
        [
            ("b  Side-invariant error signal: generalises", True),
            ("c  Choice signal only: does not generalise", False),
        ]
    ):
        ax = fig.add_subplot(gs[1, col])
        n = 40
        for side, x0, mk in [("stimulus left", -1.2, "o"), ("stimulus right", 1.2, "s")]:
            for err, c in [(0, C_BASE), (1, C_ERR)]:
                y0 = (
                    (1.0 if err else -1.0)
                    if ok
                    else (1.0 if (err == (side == "stimulus left")) else -1.0)
                )
                h = ax.scatter(
                    x0 + rng.normal(0, 0.35, n),
                    y0 + rng.normal(0, 0.35, n),
                    s=12,
                    marker=mk,
                    color=c,
                    alpha=0.7,
                    label=f"{'error' if err else 'correct'}, {side}",
                )
                if col == 0:
                    handles.append(h)
        ax.axhline(0, color="0.2", lw=1.3, ls="--")
        ax.text(
            -2.3,
            2.55,
            "decision boundary learnt on stimulus-left trials (dashed)",
            fontsize=8,
            va="top",
        )
        ax.text(
            2.3,
            -2.55,
            "on stimulus-right trials: " + ("above chance" if ok else "below chance"),
            fontsize=8.5,
            ha="right",
            va="bottom",
            color="0.15" if ok else C_ERR,
            fontweight="bold",
        )
        ax.set_xlim(-2.4, 2.4)
        ax.set_ylim(-2.7, 2.7)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("population activity, dimension 1")
        ax.set_ylabel("dimension 2" if col == 0 else "")
        ax.set_title(title, loc="left", fontsize=10, fontweight="bold")
    fig.legend(
        handles=handles,
        loc="lower center",
        ncol=4,
        fontsize=8,
        frameon=False,
        bbox_to_anchor=(0.5, -0.04),
    )
    fig.savefig(os.path.join(HERE, "P2_windows_and_design.png"), bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    design_figure()
    measures_figure()
    phase2_figure()
    print("wrote D1_design.png, M1_trial_and_features.png and P2_windows_and_design.png in", HERE)
