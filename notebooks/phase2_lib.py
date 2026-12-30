"""Shared code of the phase 2 notebooks (06-09).

Everything a phase 2 test needs is defined here once, so that the real data, every imposter null
and every simulated dataset go through exactly the same code:

- the behavioural trial sets of phase 1 (Part A trials, Part B and C pairs) and the targets,
  covariates and conditions of each test (pages: notes/study/phase2/04_measures.md);
- spike-count windows and their preprocessing;
- the decoders (ridge regression; L2 logistic regression with balanced class weights, within- or
  cross-condition), the imposter-session null and the session p-value;
- Fisher combination, Holm and Benjamini-Hochberg corrections;
- single-neuron encoding models;
- simulation of spike counts on top of real (or simulated) behaviour, for the checks and power
  curves of notebook 07.

The decoders are written for many targets at once (the real target and all imposter targets share
the neural data), which makes the imposter null affordable. Their results agree with scikit-learn's
Ridge and LogisticRegression on single targets (checked in notebook 07, section 1).
"""

import os
import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import expit
from sklearn.model_selection import KFold, StratifiedKFold

# --------------------------------------------------------------------------------------------
# Constants
# --------------------------------------------------------------------------------------------
APRIORI = ["MOs", "ACAd", "PL", "ORB", "CP", "MRN"]
ORB_PARTS = ("ORBl", "ORBm", "ORBvl")
CONTROL_REGION = {"P1": "VISp", "P2": "GRN"}
P2_FALLBACK = "MRN"
CONTRASTS = np.array([0.0, 0.0625, 0.125, 0.25, 1.0])

MIN_UNITS_SESSION = 5  # units of a region in a session (SN-d: 10)
MIN_SESSIONS_REGION = 2
MIN_UNITS_REGION = 20
SILENT_SHARE = 0.95  # units with no spike on more than this share of a test's trials are dropped
ALPHAS = np.logspace(-3, 3, 7)  # ridge penalties; for logistic regression C = 1 / alpha
CS = 1.0 / ALPHAS[::-1]  # logistic C values, from strongest to weakest penalty
N_OUTER, N_INNER = 5, 3

# 50 ms bins, aligned to the first wheel movement and to stimulus onset
BIN = 0.05
MOV_EDGES = np.round(np.arange(-0.30, 0.2001, BIN), 3)  # 10 bins, -300 to +200 ms
STIM_EDGES = np.round(np.arange(-1.00, 0.1001, BIN), 3)  # 22 bins, -1000 to +100 ms
WINDOWS = {
    "premove": ("mov", -0.10, 0.00),  # N1, N2, P2
    "stim": ("stim", 0.00, 0.10),  # P1
    "iti": ("stim", -0.60, -0.10),  # N3
    "iti_short": ("stim", -0.40, -0.10),  # SN-e
}


def region_of(beryl):
    """Analysis region of a Beryl acronym: ORBl, ORBm and ORBvl are pooled as ORB."""
    beryl = np.asarray(beryl).astype(str)
    return np.where(np.isin(beryl, ORB_PARTS), "ORB", beryl)


def window_bins(window):
    align, t0, t1 = WINDOWS[window]
    edges = MOV_EDGES if align == "mov" else STIM_EDGES
    i0 = int(np.argmin(np.abs(edges - t0)))
    i1 = int(np.argmin(np.abs(edges - t1)))
    return align, slice(i0, i1)


def sliding_windows(align, t_start, t_stop, width=0.10, step=0.05):
    edges = MOV_EDGES if align == "mov" else STIM_EDGES
    out = []
    t = t_start
    while t + width <= t_stop + 1e-9:
        i0 = int(np.argmin(np.abs(edges - t)))
        i1 = int(np.argmin(np.abs(edges - (t + width))))
        out.append((round(t, 3), round(t + width, 3), slice(i0, i1)))
        t += step
    return out


def window_counts(sess, window, units, rows=None):
    """Spike counts (trials x units) of a window, from the binned counts of a session file."""
    if isinstance(window, tuple):  # (align, slice) for sliding windows
        align, sl = window
    else:
        align, sl = window_bins(window)
    arr = sess["mov"] if align == "mov" else sess["stim"]
    x = arr[units][:, :, sl].sum(axis=2, dtype=np.int32).T  # (n_trials, n_units)
    return x if rows is None else x[rows]


# --------------------------------------------------------------------------------------------
# Behaviour: the trial sets of phase 1
# --------------------------------------------------------------------------------------------
def contrast_level(c):
    c = np.asarray(c, float)
    return np.abs(c[:, None] - CONTRASTS[None, :]).argmin(axis=1)


def _session_ranks(f):
    g = f.groupby("eid")
    f["rt_rank"] = g["RT"].rank(pct=True)
    f["reversal_rank"] = g["wheel_reversals"].rank(pct=True)
    f["excess_path_rank"] = g["wheel_excess_path"].rank(pct=True)
    f["wheel_hes"] = f[["reversal_rank", "excess_path_rank"]].mean(axis=1)
    f["rt_decile"] = np.clip(np.ceil(f["rt_rank"] * 10), 1, 10).astype(
        int
    )  # latency as a step function
    f["log_rt"] = np.log(f["RT"].astype(float))  # and as a continuous value
    return f


def part_a(trials, features, rt_min=0.05, rt_max=2.0, min_trials=50):
    """Part A trial set of phase 1 (notebook 03): go trials with valid feedback, latency in range,
    block prior and stimulus side defined, both wheel features; sessions with >= min_trials trials.
    Ranks are within session on this set."""
    f = (
        features[
            features["choice"].isin([-1, 1])
            & features["feedbackType"].isin([-1, 1])
            & features["RT"].between(rt_min, rt_max)
            & features["probabilityLeft"].notna()
            & (features["stim_side"] != 0)
        ]
        .dropna(subset=["wheel_reversals", "wheel_excess_path"])
        .copy()
    )
    counts = f["eid"].value_counts()
    f = f[f["eid"].isin(counts[counts >= min_trials].index)].copy()
    f = _session_ranks(f)
    f["error"] = (f["feedbackType"] == -1).astype(int)
    f["stim_right"] = (f["stim_side"] == 1).astype(int)
    f["choice_right"] = (f["choice"] == -1).astype(
        int
    )  # choice -1 brings a right stimulus to the centre
    f["contrast_level"] = contrast_level(f["contrast"])
    f["stimulus"] = f["stim_side"].astype(int) * (
        f["contrast_level"] + 1
    )  # side x contrast, 10 categories
    f["contrast_strength"] = f["contrast"].astype(float)
    f["prior"] = f["probabilityLeft"].round(1)
    times = [
        c for c in ("stimOn_times", "firstMovement_times", "feedback_times") if c in trials.columns
    ]
    if times and not set(times) <= set(f.columns):
        f = f.merge(trials[["eid", "trial"] + times], on=["eid", "trial"], how="left")
    # outcome of the previous trial: 1 rewarded, 0 not rewarded, -1 no previous go trial with feedback
    t = trials.sort_values(["eid", "trial"])[["eid", "trial", "choice", "feedbackType"]].copy()
    prev = t.groupby("eid")[["trial", "choice", "feedbackType"]].shift(1)
    valid = (
        (prev["trial"] == t["trial"] - 1)
        & prev["choice"].isin([-1, 1])
        & prev["feedbackType"].isin([-1, 1])
    )
    t["prev_outcome"] = np.where(valid, (prev["feedbackType"] == 1).astype(int), -1)
    f = f.merge(t[["eid", "trial", "prev_outcome"]], on=["eid", "trial"], how="left")
    f["prev_outcome"] = f["prev_outcome"].fillna(-1).astype(int)
    return f.sort_values(["eid", "trial"]).reset_index(drop=True)


def part_b(trials, features, rt_min=0.05, rt_max=2.0, min_pairs=50):
    """Part B pairs of phase 1 (notebook 04): trial t and the trial before it, both go trials with valid
    feedback and a defined stimulus side and block prior; sessions with >= min_pairs pairs.
    prev_wheel_hes is the wheel-hesitation rank of trial t-1 (Part C), ranked within session on the
    trials in the latency window with both wheel features."""
    t = trials.sort_values(["eid", "trial"]).reset_index(drop=True)
    keep = [
        "eid",
        "subject",
        "trial",
        "choice",
        "feedbackType",
        "stim_side",
        "contrast",
        "probabilityLeft",
    ]
    keep += [c for c in ("stimOn_times", "feedback_times") if c in t.columns]
    t = t[keep].copy()
    f = (
        features[
            features["choice"].isin([-1, 1])
            & features["feedbackType"].isin([-1, 1])
            & features["RT"].between(rt_min, rt_max)
        ]
        .dropna(subset=["wheel_reversals", "wheel_excess_path"])
        .copy()
    )
    f = _session_ranks(f)[["eid", "trial", "wheel_hes"]]
    t = t.merge(f, on=["eid", "trial"], how="left")
    prev_cols = [
        "trial",
        "choice",
        "feedbackType",
        "stim_side",
        "contrast",
        "probabilityLeft",
        "wheel_hes",
    ]
    prev_cols += [c for c in ("feedback_times",) if c in t.columns]
    prev = t.groupby("eid")[prev_cols].shift(1).add_prefix("prev_")
    # strength of the choice history: how many of trials t-2..t-6 had the same choice as trial t-1
    g = t.groupby("eid")["choice"]
    c1 = g.shift(1)
    same = sum(((g.shift(k) == c1) & c1.isin([-1, 1])).astype(int) for k in range(2, 7))
    t["history_consistency"] = same
    t["history_consistency_long"] = sum(
        ((g.shift(k) == c1) & c1.isin([-1, 1])).astype(int) for k in range(7, 17)
    )
    # side of the choice history (left/right), over trials t-1..t-10 and t-11..t-20
    t["choice_history"] = sum(g.shift(k).fillna(0) for k in range(1, 11)) / 10
    t["choice_history_long"] = sum(g.shift(k).fillna(0) for k in range(11, 21)) / 10
    h = pd.concat([t, prev], axis=1)
    h = h[
        h["choice"].isin([-1, 1])
        & h["feedbackType"].isin([-1, 1])
        & (h["stim_side"] != 0)
        & h["prev_choice"].isin([-1, 1])
        & h["prev_feedbackType"].isin([-1, 1])
        & (h["prev_stim_side"] != 0)
        & (h["prev_trial"] == h["trial"] - 1)
        & h["probabilityLeft"].notna()
        & h["prev_probabilityLeft"].notna()
    ].copy()
    counts = h["eid"].value_counts()
    h = h[h["eid"].isin(counts[counts >= min_pairs].index)].copy()
    h["stay"] = (h["choice"] == h["prev_choice"]).astype(int)
    h["prev_win"] = (h["prev_feedbackType"] == 1).astype(int)
    h["prev_contrast_level"] = contrast_level(h["prev_contrast"])
    h["prev_contrast_strength"] = h["prev_contrast"].astype(float)
    h["prior"] = h["probabilityLeft"].round(1)
    h["prev_wheel_hes"] = h["prev_wheel_hes"].astype(float)
    # as a covariate (N3b): the median rank where the previous trial has no hesitation rank, with an indicator
    h["prev_hes_missing"] = h["prev_wheel_hes"].isna().astype(int)
    h["prev_wheel_hes_filled"] = h["prev_wheel_hes"].fillna(0.5)
    return h.sort_values(["eid", "trial"]).reset_index(drop=True)


# --------------------------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------------------------
# source A: Part A trials; B: Part B pairs; C: Part B pairs whose previous trial has a hesitation rank.
# kind reg: ridge, out-of-fold R2; clf: logistic, balanced accuracy (cross-condition if cond is set).
TESTS = {
    "P1": dict(
        source="A",
        window="stim",
        kind="clf",
        target="stim_right",
        covs=("contrast_level", "prior"),
        cond=None,
        minimum=("n", 100),
    ),
    "P2": dict(
        source="A",
        window="premove",
        kind="clf",
        target="choice_right",
        covs=("contrast_level", "prior"),
        cond=None,
        minimum=("n", 100),
    ),
    "N1": dict(
        source="A",
        window="premove",
        kind="reg",
        target="wheel_hes",
        covs=("stimulus", "choice", "error", "prior", "rt_decile", "log_rt", "prev_outcome"),
        cond=None,
        minimum=("n", 100),
    ),
    "N2": dict(
        source="A",
        window="premove",
        kind="clf",
        target="error",
        covs=("stimulus", "prior", "rt_decile", "log_rt", "prev_outcome", "choice"),
        cond="stim_side",
        minimum=("cross", 10),
    ),
    "N3a_win": dict(
        source="B",
        subset=("prev_win", 1),
        window="iti",
        kind="clf",
        target="stay",
        covs=(
            "prior",
            "prev_contrast_level",
            "history_consistency",
            "history_consistency_long",
            "choice_history",
            "choice_history_long",
            "choice",
            "prev_choice",
        ),
        cond="prev_choice",
        minimum=("cross", 10),
    ),
    "N3a_loss": dict(
        source="B",
        subset=("prev_win", 0),
        window="iti",
        kind="clf",
        target="stay",
        covs=(
            "prior",
            "prev_contrast_level",
            "history_consistency",
            "history_consistency_long",
            "choice_history",
            "choice_history_long",
            "choice",
            "prev_choice",
        ),
        cond="prev_choice",
        minimum=("cross", 10),
    ),
    "N3b_win": dict(
        source="B",
        subset=("prev_win", 1),
        window="iti",
        kind="reg",
        target="prev_contrast_level",
        covs=(
            "prior",
            "prev_choice",
            "prev_stim_side",
            "stay",
            "prev_wheel_hes_filled",
            "prev_hes_missing",
        ),
        cond=None,
        minimum=("n", 100),
    ),
    "N3b_loss": dict(
        source="B",
        subset=("prev_win", 0),
        window="iti",
        kind="reg",
        target="prev_contrast_level",
        covs=(
            "prior",
            "prev_choice",
            "prev_stim_side",
            "stay",
            "prev_wheel_hes_filled",
            "prev_hes_missing",
        ),
        cond=None,
        minimum=("n", 100),
    ),
    "N3c": dict(
        source="C",
        window="iti",
        kind="reg",
        target="prev_wheel_hes",
        covs=("prev_contrast_level", "prev_stim_side", "prev_choice", "prev_win", "prior", "stay"),
        cond=None,
        minimum=("n", 100),
    ),
}
PRIMARY = ["N1", "N2", "N3a_win", "N3a_loss", "N3b_win", "N3b_loss"]
SECONDARY_DECODING = ["N2b", "N3c"]
CONTROLS = ["P1", "P2"]
CATEGORICAL = {
    "contrast_level",
    "stimulus",
    "prior",
    "prev_contrast_level",
    "rt_decile",
    "prev_outcome",
    "history_consistency",
}

# Encoding models (secondary). 'design' terms: names of columns, 'a:b' for a product.
ENCODING = {
    "N1_enc": dict(
        source="A",
        window="premove",
        terms=[
            "wheel_hes",
            "C:rt_decile",
            "C:stimulus",
            "choice",
            "error",
            "C:prior",
            "C:prev_outcome",
        ],
        tested="wheel_hes",
        rule="p",
        minimum=dict(n=100),
    ),
    "N2_enc": dict(
        source="A",
        window="premove",
        terms=[
            "contrast_strength",
            "error",
            "contrast_strength:error",
            "stim_side",
            "choice",
            "C:prior",
            "C:rt_decile",
            "C:prev_outcome",
        ],
        tested="contrast_strength:error",
        rule="confidence",
        minimum=dict(n=100, ones=("error", 10)),
    ),
    "N3_enc": dict(
        source="B",
        window="iti",
        terms=[
            "prev_win",
            "prev_contrast_strength",
            "prev_win:prev_contrast_strength",
            "prev_choice",
            "C:prior",
        ],
        tested="prev_win:prev_contrast_strength",
        rule="p",
        minimum=dict(n=100, ones=("prev_win", 10), zeros=("prev_win", 10)),
    ),
}


def test_table(test, A, B, rt_window=None):
    spec = TESTS[test]
    if spec["source"] == "A":
        d = A
    elif spec["source"] == "B":
        d = B
    else:
        d = B[B["prev_wheel_hes"].notna()]
    if "subset" in spec:
        col, val = spec["subset"]
        d = d[d[col] == val]
    return d


def design_matrix(df, covs):
    """Covariates as columns: categorical ones as indicators (first level dropped), the rest as they are.
    Constant columns are dropped."""
    cols = []
    for c in covs:
        v = df[c].to_numpy()
        if c in CATEGORICAL:
            levels = np.unique(v)
            for lev in levels[1:]:
                cols.append((v == lev).astype(float))
        else:
            cols.append(v.astype(float))
    if not cols:
        return np.zeros((len(df), 0))
    Z = np.column_stack(cols)
    keep = Z.std(axis=0) > 0
    return Z[:, keep]


SLOW_PERIOD = 50  # trials: slower changes over the session are removed in every decoding test


def slow_basis(n, period=None):
    """Cosine functions of trial order with periods from 2n down to `period` trials (n x K). Used as extra
    covariates for the neural data and the targets: slow drifts of firing rate and of behaviour over a
    session (engagement, satiety) are not trial-by-trial coding, and a session's own trials cover its end
    while imposters are the first n trials of longer sessions, so their slow trends would not match."""
    period = SLOW_PERIOD if period is None else period
    if not period:
        return np.zeros((n, 0))
    K = int(2 * n // period)
    t = (np.arange(n) + 0.5) / n
    return (
        np.column_stack([np.cos(np.pi * k * t) for k in range(1, K + 1)]) if K else np.zeros((n, 0))
    )


def residualize(Y, Z):
    """Residuals of Y (n x k) after OLS on [1, Z]."""
    Za = np.column_stack([np.ones(len(Y)), Z]) if Z.size else np.ones((len(Y), 1))
    beta, *_ = np.linalg.lstsq(Za, Y, rcond=None)
    return Y - Za @ beta


def meets_minimum(minimum, y, cond=None):
    kind, val = minimum
    if kind == "n":
        return len(y) >= val
    if cond is None:
        return False
    for a in (-1, 1):
        m = cond == a
        if (y[m] == 1).sum() < val or (y[m] == 0).sum() < val:
            return False
    return True


# --------------------------------------------------------------------------------------------
# Imposter sessions
# --------------------------------------------------------------------------------------------
class ImposterPool:
    """Behaviour of every session for one test, in trial order, to serve as imposters."""

    def __init__(self, test, table, encoding=False):
        self.test = test
        self.encoding = encoding
        self.spec = ENCODING[test] if encoding else TESTS[test]
        self.sessions = {}
        if encoding:
            need = {t[2:] if t.startswith("C:") else t for t in self.spec["terms"]}
            need = {c for t in need for c in t.split(":")}
            need |= {m[0] for k, m in self.spec["minimum"].items() if k in ("ones", "zeros")}
        else:
            need = {self.spec["target"], *self.spec["covs"]} | (
                {self.spec["cond"]} if self.spec["cond"] else set()
            )
            need |= {"wheel_hes", "contrast_level"}
        keep = [c for c in ["eid", "subject", "trial", *sorted(need)] if c in table.columns]
        table = table[keep]
        for eid, d in table.groupby("eid", sort=True):
            d = d.sort_values("trial").reset_index(drop=True)
            entry = {"subject": d["subject"].iloc[0], "n": len(d), "df": d}
            if encoding:
                m = self.spec["minimum"]
                for key in ("ones", "zeros"):
                    if key in m:
                        col = d[m[key][0]].to_numpy()
                        entry[key] = np.cumsum(col == (1 if key == "ones" else 0))
            else:
                entry["y"] = d[self.spec["target"]].to_numpy(float)
                entry["cond"] = d[self.spec["cond"]].to_numpy(float) if self.spec["cond"] else None
            self.sessions[eid] = entry

    def _meets(self, s, n):
        if self.encoding:
            m = self.spec["minimum"]
            if n < m.get("n", 0):
                return False
            return all(s[key][n - 1] >= m[key][1] for key in ("ones", "zeros") if key in m)
        cond = s["cond"][:n] if s["cond"] is not None else None
        return meets_minimum(self.spec["minimum"], s["y"][:n], cond)

    def candidates(self, eid, subject, n):
        return [
            e
            for e, s in self.sessions.items()
            if e != eid and s["subject"] != subject and s["n"] >= n and self._meets(s, n)
        ]

    def draw(self, eid, subject, n, M, rng, min_imposters=50):
        cand = self.candidates(eid, subject, n)
        if len(cand) < min_imposters:
            return None
        if len(cand) > M:
            cand = list(rng.choice(np.array(cand, dtype=object), size=M, replace=False))
        else:
            cand = list(rng.permutation(np.array(cand, dtype=object)))
        return cand

    def payload(self, e, n):
        """Target, condition and target covariates of the first n eligible trials of session e."""
        s = self.sessions[e]
        d = s["df"].iloc[:n]
        return d


def stacked_targets(test, real_df, imp_dfs, Zreal=None):
    """Target matrix (n x (1 + M)), condition matrix, for the real session and its imposters.
    Continuous targets are residualized on each session's own covariates, then all of them on the real
    session's covariates Zreal: the neural data have those removed, so the real target and the imposter
    targets must lie in the same space, or the imposters' scores spread less than the real score does
    under the null and small p-values come too often."""
    spec = TESTS[test]
    dfs = [real_df] + list(imp_dfs)
    Y = np.column_stack([d[spec["target"]].to_numpy(float) for d in dfs])
    if spec["kind"] == "reg":
        for k, d in enumerate(dfs):
            Y[:, k] = residualize(Y[:, [k]], design_matrix(d, spec["covs"]))[:, 0]
        if Zreal is not None:
            Y = residualize(Y, Zreal)
    C = np.column_stack([d[spec["cond"]].to_numpy(float) for d in dfs]) if spec["cond"] else None
    return Y, C


# --------------------------------------------------------------------------------------------
# Neural preprocessing
# --------------------------------------------------------------------------------------------
def preprocess(counts, Z, resid=True):
    """sqrt, z-score per unit, drop units silent on > 95 % of trials (or constant), regress out the
    covariates Z (unless resid is False). Returns the decoder input and the mask of units kept."""
    counts = np.asarray(counts, float)
    silent = (counts == 0).mean(axis=0) > SILENT_SHARE
    x = np.sqrt(counts)
    sd = x.std(axis=0)
    keep = ~silent & (sd > 0)
    if keep.sum() == 0:
        return None, keep
    x = (x[:, keep] - x[:, keep].mean(axis=0)) / sd[keep]
    if resid:
        x = residualize(x, Z)
    return x, keep


# --------------------------------------------------------------------------------------------
# Folds
# --------------------------------------------------------------------------------------------
def fold_ids(n, k, seed, y=None):
    ids = np.empty(n, dtype=int)
    if y is None:
        splitter = KFold(n_splits=k, shuffle=True, random_state=seed).split(np.zeros(n))
    else:
        splitter = StratifiedKFold(n_splits=k, shuffle=True, random_state=seed).split(
            np.zeros(n), y
        )
    for f, (_, te) in enumerate(splitter):
        ids[te] = f
    return ids


# --------------------------------------------------------------------------------------------
# Ridge regression for many targets at once
# --------------------------------------------------------------------------------------------
def _ridge_predict_all(Xtr, Ytr, Xte, alphas):
    mu = Xtr.mean(axis=0)
    sd = Xtr.std(axis=0)
    sd[sd == 0] = 1.0
    A = (Xtr - mu) / sd
    Bm = (Xte - mu) / sd
    ym = Ytr.mean(axis=0)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    UtY = U.T @ (Ytr - ym)
    BV = Bm @ Vt.T
    out = np.empty((len(alphas), Xte.shape[0], Ytr.shape[1]))
    for i, a in enumerate(alphas):
        out[i] = BV @ ((s / (s**2 + a))[:, None] * UtY) + ym
    return out


def ridge_cv(X, Y, outer, inner, alphas=ALPHAS):
    """Out-of-fold R2 (pooled over folds) of ridge regression for every column of Y, with the penalty of
    each column chosen by inner cross-validation (mean squared error; ties go to the stronger penalty).
    X is standardised inside every training set."""
    n, K = Y.shape
    pred = np.zeros((n, K))
    cols = np.arange(K)
    for f in np.unique(outer):
        tr, te = outer != f, outer == f
        err = np.zeros((len(alphas), K))
        for g in np.unique(inner):
            itr, iva = tr & (inner != g), tr & (inner == g)
            if iva.sum() == 0 or itr.sum() < 3:
                continue
            P = _ridge_predict_all(X[itr], Y[itr], X[iva], alphas)
            err += ((P - Y[iva][None]) ** 2).sum(axis=1)
        best = len(alphas) - 1 - np.argmin(err[::-1], axis=0)
        P = _ridge_predict_all(X[tr], Y[tr], X[te], alphas)
        pred[te] = P[best, :, cols].T
    ss_res = ((Y - pred) ** 2).sum(axis=0)
    ss_tot = ((Y - Y.mean(axis=0)) ** 2).sum(axis=0)
    return 1 - ss_res / ss_tot, pred


# --------------------------------------------------------------------------------------------
# L2 logistic regression for many targets at once (damped Newton)
# --------------------------------------------------------------------------------------------
def _logit_obj(Xa, Y, W, pen, B):
    eta = Xa @ B.T
    return (W * (np.logaddexp(0, eta) - Y * eta)).sum(axis=0) + 0.5 * (pen * B**2).sum(axis=1)


def logit_batch(X, Y, W, lam, B0=None, max_iter=100, tol=1e-6, chunk=256):
    """Minimise, for every column k, sum_i W_ik [log(1 + e^eta) - y_ik eta] + 0.5 sum_j lam_kj b_kj^2,
    eta = b_k0 + X b_k (intercept not penalised). Returns coefficients (K x (p+1)) and a convergence flag."""
    n, p = X.shape
    K = Y.shape[1]
    Xa = np.column_stack([np.ones(n), X])
    q = p + 1
    # outer products of the rows, so that every Hessian of a chunk is one matrix product
    XX = (Xa[:, :, None] * Xa[:, None, :]).reshape(n, q * q) if q <= 100 else None
    pen = np.column_stack([np.zeros(K), lam])
    B = np.zeros((K, q)) if B0 is None else B0.copy()
    conv = np.zeros(K, bool)
    diag = np.arange(q)
    for c0 in range(0, K, chunk):
        idx = np.arange(c0, min(K, c0 + chunk))
        Bc, Yc, Wc, Pc = B[idx], Y[:, idx], W[:, idx], pen[idx]
        f = _logit_obj(Xa, Yc, Wc, Pc, Bc)
        active = np.ones(len(idx), bool)
        for _ in range(max_iter):
            a = np.flatnonzero(active)
            if a.size == 0:
                break
            eta = Xa @ Bc[a].T
            mu = expit(eta)
            G = (Xa.T @ (Wc[:, a] * (mu - Yc[:, a]))).T + Pc[a] * Bc[a]
            D = Wc[:, a] * mu * (1 - mu)
            if XX is not None:
                H = (D.T @ XX).reshape(a.size, q, q)
            else:
                H = (Xa.T[None, :, :] * D.T[:, None, :]) @ Xa
            H[:, diag, diag] += Pc[a] + 1e-10
            step = np.linalg.solve(H, G[:, :, None])[:, :, 0]
            t = np.ones(a.size)
            newB = Bc[a] - step
            fn = _logit_obj(Xa, Yc[:, a], Wc[:, a], Pc[a], newB)
            for _ in range(30):
                bad = fn > f[a] + 1e-12 * np.abs(f[a])
                if not bad.any():
                    break
                t[bad] /= 2
                newB[bad] = Bc[a][bad] - t[bad, None] * step[bad]
                fn[bad] = _logit_obj(Xa, Yc[:, a][:, bad], Wc[:, a][:, bad], Pc[a][bad], newB[bad])
            done = np.abs(t[:, None] * step).max(axis=1) < tol
            Bc[a] = newB
            f[a] = fn
            active[a[done]] = False
        B[idx] = Bc
        conv[idx] = ~active
    return B, conv


def balanced_weights(Y, M):
    """Balanced class weights within the rows selected by M (n x K), zero elsewhere."""
    Mf = M.astype(float)
    n1 = (Y * Mf).sum(axis=0)
    n0 = ((1 - Y) * Mf).sum(axis=0)
    nt = n1 + n0
    with np.errstate(divide="ignore", invalid="ignore"):
        w1 = np.where(n1 > 0, nt / (2 * n1), 0.0)
        w0 = np.where(n0 > 0, nt / (2 * n0), 0.0)
    return Mf * (Y * w1 + (1 - Y) * w0)


def masked_sd(X, M):
    Mf = M.astype(float)
    nk = Mf.sum(axis=0)[:, None]
    m1 = (Mf.T @ X) / nk
    m2 = (Mf.T @ X**2) / nk
    sd = np.sqrt(np.clip(m2 - m1**2, 0, None))
    sd[sd == 0] = 1.0
    return sd


def logit_fit_select(X, Y, T, inner, Cs=CS, max_iter=100):
    """L2 logistic regression (balanced class weights) on the training rows T (n x K) of each column, with
    C chosen by inner cross-validation on those rows (balanced log loss; ties go to the stronger penalty).
    X is standardised inside every training set (as a per-column penalty scale)."""
    K = Y.shape[1]
    loss = np.zeros((len(Cs), K))
    n_nonconv = np.zeros(K, int)
    Xa = np.column_stack([np.ones(len(X)), X])
    for g in np.unique(inner):
        tr = T & (inner != g)[:, None]
        va = T & (inner == g)[:, None]
        W = balanced_weights(Y, tr)
        Wv = balanced_weights(Y, va)
        sd = masked_sd(X, tr)
        B = None
        for i, C in enumerate(Cs):
            B, conv = logit_batch(X, Y, W, sd**2 / C, B0=B, max_iter=max_iter)
            n_nonconv += ~conv
            eta = Xa @ B.T
            loss[i] += (Wv * (np.logaddexp(0, eta) - Y * eta)).sum(axis=0)
    best = np.argmin(loss, axis=0)
    W = balanced_weights(Y, T)
    sd = masked_sd(X, T)
    B, conv = logit_batch(X, Y, W, sd**2 / Cs[best][:, None], max_iter=max_iter)
    if not conv.all():  # contingency: raise the iteration limit tenfold for those columns
        bad = np.flatnonzero(~conv)
        B2, conv2 = logit_batch(
            X,
            Y[:, bad],
            W[:, bad],
            (sd**2 / Cs[best][:, None])[bad],
            B0=B[bad],
            max_iter=10 * max_iter,
        )
        B[bad] = B2
        conv[bad] = conv2
    return B, conv, Cs[best]


def balanced_accuracy(Y, Yhat, M):
    Mf = M.astype(float)
    tp = (Y * Yhat * Mf).sum(axis=0)
    p1 = (Y * Mf).sum(axis=0)
    tn = ((1 - Y) * (1 - Yhat) * Mf).sum(axis=0)
    p0 = ((1 - Y) * Mf).sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return 0.5 * (tp / p1 + tn / p0)


def poisson_residuals(counts, Za, train, lam=1e-3, max_iter=50, tol=1e-6):
    """Per-unit Poisson regression (log link) of the counts on the design Za (with intercept), fitted on the
    rows in `train` with a small ridge penalty on the non-intercept coefficients; Pearson residuals
    (y - mu) / sqrt(mu) of every row. Side and choice that act as multiplicative gains on the firing rate
    are then removed completely, including the side x choice term that their product creates."""
    Y = np.asarray(counts, float)
    n, U = Y.shape
    q = Za.shape[1]
    Zt, Yt = Za[train], Y[train]
    ZZ = (Zt[:, :, None] * Zt[:, None, :]).reshape(len(Zt), q * q)
    pen = np.full(q, lam * len(Zt))
    pen[0] = 0.0
    B = np.zeros((U, q))
    B[:, 0] = np.log(Yt.mean(axis=0) + 0.1)

    def obj(Bc, cols):
        eta = np.clip(Zt @ Bc.T, -20, 10)
        return (np.exp(eta) - Yt[:, cols] * eta).sum(axis=0) + 0.5 * (pen * Bc**2).sum(axis=1)

    allc = np.arange(U)
    f = obj(B, allc)
    active = np.ones(U, bool)
    diag = np.arange(q)
    for _ in range(max_iter):
        a = np.flatnonzero(active)
        if a.size == 0:
            break
        mu = np.exp(np.clip(Zt @ B[a].T, -20, 10))
        G = (Zt.T @ (mu - Yt[:, a])).T + pen * B[a]
        H = (mu.T @ ZZ).reshape(a.size, q, q)
        H[:, diag, diag] += pen + 1e-8
        step = np.linalg.solve(H, G[:, :, None])[:, :, 0]
        t = np.ones(a.size)
        newB = B[a] - step
        fn = obj(newB, a)
        for _ in range(30):
            bad = fn > f[a] + 1e-10 * np.abs(f[a])
            if not bad.any():
                break
            t[bad] /= 2
            newB[bad] = B[a][bad] - t[bad, None] * step[bad]
            fn[bad] = obj(newB[bad], a[bad])
        B[a] = newB
        f[a] = fn
        active[a[np.abs(t[:, None] * step).max(axis=1) < tol]] = False
    mu = np.exp(np.clip(Za @ B.T, -20, 10))
    return (Y - mu) / np.sqrt(np.maximum(mu, 0.05))


def logit_cross(X0, Z, Y, Cond, outer, inner, Cs=CS):
    """Cross-condition decoding with cross-fitted covariate removal.

    The target of N2 (error) is the interaction of the stimulus side (the condition) and the choice, and
    the target of N3a (stay) the interaction of the previous choice (the condition) and the choice. X0 are
    the raw counts of the kept units; the covariates Z, which include those main effects, are removed with
    a Poisson regression per unit fitted on the training folds only (`poisson_residuals`): fitted on all
    trials, the removal would itself create a pattern that generalises across conditions, and a linear
    removal would leave the side x choice term that multiplicative coding of side and choice creates. For each outer fold, a decoder trained on the training
    trials of one condition predicts the held-out trials of the other condition, and the reverse.
    Balanced accuracy is computed separately for the two directions and averaged. Returns scores,
    out-of-condition log-odds (every trial predicted once) and convergence."""
    n, K = Y.shape
    Za = np.column_stack([np.ones(n), Z]) if Z.size else np.ones((n, 1))
    eta_oos = np.full((n, K), np.nan)
    conv_all = np.ones(K, bool)
    for f in np.unique(outer):
        tr, te = outer != f, outer == f
        X = poisson_residuals(X0, Za, tr)
        Xa = np.column_stack([np.ones(n), X])
        for a in (-1.0, 1.0):
            T = (Cond == a) & tr[:, None]
            Te = (Cond == -a) & te[:, None]
            B, conv, _ = logit_fit_select(X, Y, T, inner, Cs)
            eta = Xa @ B.T
            eta_oos[Te] = eta[Te]
            conv_all &= conv
    yhat = (np.nan_to_num(eta_oos) > 0).astype(float)
    scores = np.zeros(K)
    for a in (-1.0, 1.0):
        scores += balanced_accuracy(Y, yhat, Cond == a) / 2
    return scores, eta_oos, conv_all


def logit_within(X, Y, outer, inner, Cs=CS):
    """Within-condition decoding with fixed outer folds; balanced accuracy of the pooled out-of-fold
    predictions."""
    n, K = Y.shape
    Xa = np.column_stack([np.ones(n), X])
    eta_oof = np.zeros((n, K))
    conv_all = np.ones(K, bool)
    for f in np.unique(outer):
        T = np.repeat((outer != f)[:, None], K, axis=1)
        B, conv, _ = logit_fit_select(X, Y, T, inner, Cs)
        te = outer == f
        eta_oof[te] = Xa[te] @ B.T
        conv_all &= conv
    scores = balanced_accuracy(Y, (eta_oof > 0).astype(float), np.ones_like(Y, bool))
    return scores, eta_oof, conv_all


# --------------------------------------------------------------------------------------------
# L1 decoders (sensitivity analysis SN-c), one target at a time with scikit-learn
# --------------------------------------------------------------------------------------------
LASSO_ALPHAS = np.logspace(-4, 0, 7)


def sklearn_version():
    import sklearn

    return tuple(int(x) for x in sklearn.__version__.split(".")[:2])


def _l1_logistic(C):
    """L1 logistic regression with inverse penalty C, in the form each scikit-learn version expects:
    1.10 replaced C by alpha = 1 / C and liblinear by newton-cd; 1.8 replaced penalty='l1' by l1_ratio=1."""
    from sklearn.linear_model import LogisticRegression

    v = sklearn_version()
    if v >= (1, 10):
        return LogisticRegression(
            alpha=1.0 / C, l1_ratio=1.0, solver="newton-cd", class_weight="balanced", max_iter=5000
        )
    if v >= (1, 8):
        return LogisticRegression(l1_ratio=1.0, C=C, solver="liblinear", class_weight="balanced")
    return LogisticRegression(penalty="l1", C=C, solver="liblinear", class_weight="balanced")


def l1_scores(kind, X, Y, Cond, outer, inner, cross, Z=None):
    from sklearn.linear_model import Lasso
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    import warnings
    from sklearn.exceptions import ConvergenceWarning

    K = Y.shape[1]
    out = np.zeros(K)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        for k in range(K):
            y = Y[:, k]
            if kind == "reg":
                pred = np.zeros(len(y))
                for f in np.unique(outer):
                    tr, te = outer != f, outer == f
                    err = np.zeros(len(LASSO_ALPHAS))
                    for g in np.unique(inner):
                        itr, iva = tr & (inner != g), tr & (inner == g)
                        for i, a in enumerate(LASSO_ALPHAS):
                            m = make_pipeline(StandardScaler(), Lasso(alpha=a, max_iter=5000)).fit(
                                X[itr], y[itr]
                            )
                            err[i] += ((m.predict(X[iva]) - y[iva]) ** 2).sum()
                    a = LASSO_ALPHAS[len(err) - 1 - np.argmin(err[::-1])]
                    pred[te] = (
                        make_pipeline(StandardScaler(), Lasso(alpha=a, max_iter=5000))
                        .fit(X[tr], y[tr])
                        .predict(X[te])
                    )
                out[k] = 1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum()
            else:

                def fit_pred(tr_mask, te_mask):
                    loss = np.zeros(len(CS))
                    for g in np.unique(inner):
                        itr, iva = tr_mask & (inner != g), tr_mask & (inner == g)
                        if len(np.unique(y[itr])) < 2 or iva.sum() == 0:
                            continue
                        for i, C in enumerate(CS):
                            m = make_pipeline(StandardScaler(), _l1_logistic(C)).fit(X[itr], y[itr])
                            pr = np.clip(m.predict_proba(X[iva])[:, 1], 1e-9, 1 - 1e-9)
                            wv = balanced_weights(y[iva][:, None], np.ones((iva.sum(), 1), bool))[
                                :, 0
                            ]
                            loss[i] += -(
                                wv * (y[iva] * np.log(pr) + (1 - y[iva]) * np.log(1 - pr))
                            ).sum()
                    C = CS[np.argmin(loss)]
                    m = make_pipeline(StandardScaler(), _l1_logistic(C)).fit(X[tr_mask], y[tr_mask])
                    return m.predict(X[te_mask])

                if cross:
                    c = Cond[:, k]
                    yh = np.zeros(len(y))
                    Za = (
                        np.column_stack([np.ones(len(y)), Z])
                        if Z is not None and Z.size
                        else np.ones((len(y), 1))
                    )
                    X0 = X
                    for f in np.unique(outer):
                        trf, tef = outer != f, outer == f
                        X = poisson_residuals(X0, Za, trf)
                        for a in (-1.0, 1.0):
                            tr, te = (c == a) & trf, (c == -a) & tef
                            if te.sum():
                                yh[te] = fit_pred(tr, te)
                    X = X0
                    out[k] = (
                        sum(
                            balanced_accuracy(
                                y[c == a][:, None],
                                yh[c == a][:, None],
                                np.ones(((c == a).sum(), 1), bool),
                            )[0]
                            for a in (-1.0, 1.0)
                        )
                        / 2
                    )
                else:
                    yh = np.zeros(len(y))
                    for f in np.unique(outer):
                        tr, te = outer != f, outer == f
                        yh[te] = fit_pred(tr, te)
                    out[k] = balanced_accuracy(y[:, None], yh[:, None], np.ones((len(y), 1), bool))[
                        0
                    ]
    return out


# --------------------------------------------------------------------------------------------
# One test in one region of one session, with its imposter null
# --------------------------------------------------------------------------------------------
def decode(test, counts, real_df, imp_dfs, seed=1, l1=False, extra_Z=None):
    """Decode the real target and every imposter target from the same neural data.

    counts: (n trials x units) spike counts of the test window for the rows of real_df.
    Returns a dict with the real score, the null scores, p, the null-corrected score, and for N2 the
    N2b correlation and its null."""
    spec = TESTS[test]
    Zreal = np.column_stack([design_matrix(real_df, spec["covs"]), slow_basis(len(real_df))])
    if extra_Z is not None:  # SN-b: video movement covariates of the real session
        Zreal = np.column_stack([Zreal, extra_Z])
    cross = spec["kind"] == "clf" and spec["cond"] is not None
    X, keep = preprocess(counts, Zreal, resid=False)
    if X is not None:
        # covariates are removed by a Poisson regression per unit on the raw counts (multiplicative effects on
        # the firing rate); in cross-condition tests within each fold (logit_cross), otherwise on all trials
        X = np.asarray(counts, float)[:, keep]
        if not cross:
            Za = np.column_stack([np.ones(len(X)), Zreal]) if Zreal.size else np.ones((len(X), 1))
            X = poisson_residuals(X, Za, np.ones(len(X), bool))
    out = {"n": len(real_df), "units_in": int(counts.shape[1]), "units_used": int(keep.sum())}
    if X is None:
        out["status"] = "no active units"
        return out
    Y, C = stacked_targets(test, real_df, imp_dfs, Zreal)  # Zreal includes SN-b's video covariates
    n = len(real_df)
    inner = fold_ids(n, N_INNER, seed + 1)
    conv = np.ones(Y.shape[1], bool)
    eta = None
    if l1:
        if spec["kind"] == "reg":
            scores = l1_scores("reg", X, Y, None, fold_ids(n, N_OUTER, seed), inner, False)
        elif spec["cond"]:
            scores = l1_scores("clf", X, Y, C, fold_ids(n, N_OUTER, seed), inner, True, Z=Zreal)
        else:
            scores = l1_scores(
                "clf", X, Y, None, fold_ids(n, N_OUTER, seed, y=Y[:, 0]), inner, False
            )
    elif spec["kind"] == "reg":
        scores, _ = ridge_cv(X, Y, fold_ids(n, N_OUTER, seed), inner)
    elif spec["cond"]:
        scores, eta, conv = logit_cross(X, Zreal, Y, C, fold_ids(n, N_OUTER, seed), inner)
    else:
        scores, eta, conv = logit_within(X, Y, fold_ids(n, N_OUTER, seed, y=Y[:, 0]), inner)
    if not conv[0]:
        out["status"] = "decoder did not converge"
        return out
    null = scores[1:][conv[1:]]
    out.update(
        status="ok",
        score=float(scores[0]),
        null_median=float(np.median(null)),
        M=int(len(null)),
        null_nonconverged=int((~conv[1:]).sum()),
        corrected=float(scores[0] - np.median(null)),
        p=float((1 + (null >= scores[0]).sum()) / (len(null) + 1)),
    )
    if test == "N2" and eta is not None:
        out.update(n2b(eta[:, 0], real_df, imp_dfs))
    return out


def n2b(eta_real, real_df, imp_dfs):
    """N2b: Spearman correlation of the decoded log-odds of an error with the wheel-hesitation rank, both
    with the N2 covariates regressed out; null with the imposters' hesitation ranks. As in stacked_targets,
    an imposter's ranks have its own covariates removed and then the real session's (with its slow changes)."""
    Zr = np.column_stack([design_matrix(real_df, TESTS["N2"]["covs"]), slow_basis(len(real_df))])

    def resid_rank(v, d):
        r = residualize(v[:, None], design_matrix(d, TESTS["N2"]["covs"]))
        return stats.rankdata(residualize(r, Zr)[:, 0])

    e = resid_rank(eta_real, real_df)
    rho = [np.corrcoef(e, resid_rank(real_df["wheel_hes"].to_numpy(float), real_df))[0, 1]]
    for d in imp_dfs:
        rho.append(np.corrcoef(e, resid_rank(d["wheel_hes"].to_numpy(float), d))[0, 1])
    rho = np.array(rho)
    null = rho[1:]
    return {
        "n2b_rho": float(rho[0]),
        "n2b_null_median": float(np.median(null)),
        "n2b_corrected": float(rho[0] - np.median(null)),
        "n2b_p": float((1 + (null >= rho[0]).sum()) / (len(null) + 1)),
    }


# --------------------------------------------------------------------------------------------
# Encoding models
# --------------------------------------------------------------------------------------------
def encoding_design(df, terms):
    cols, names = [], []
    for t in terms:
        if t.startswith("C:"):
            c = t[2:]
            v = df[c].to_numpy()
            for lev in np.unique(v)[1:]:
                cols.append((v == lev).astype(float))
                names.append(f"{c}={lev}")
        elif ":" in t:
            a, b = t.split(":")
            cols.append(df[a].to_numpy(float) * df[b].to_numpy(float))
            names.append(t)
        else:
            cols.append(df[t].to_numpy(float))
            names.append(t)
    Xd = np.column_stack([np.ones(len(df))] + cols)
    return Xd, ["const"] + names


def ols_units(Xd, Y):
    """OLS of every column of Y on Xd: coefficients, standard errors and two-sided p-values."""
    XtX_inv = np.linalg.pinv(Xd.T @ Xd)
    B = XtX_inv @ Xd.T @ Y
    R = Y - Xd @ B
    rank = np.linalg.matrix_rank(Xd)
    df = max(len(Y) - rank, 1)
    s2 = (R**2).sum(axis=0) / df
    se = np.sqrt(np.outer(np.clip(np.diag(XtX_inv), 0, None), s2))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = B / se
    p = 2 * stats.t.sf(np.abs(t), df)
    return B, se, p


def encoding_fraction(test, Yproc, df):
    spec = ENCODING[test]
    Xd, names = encoding_design(df, spec["terms"])
    B, se, p = ols_units(Xd, Yproc)
    j = names.index(spec["tested"])
    sig = p[j] < 0.05
    if spec["rule"] == "confidence":
        jc = names.index("contrast_strength")
        slope_correct = B[jc]
        slope_error = B[jc] + B[j]
        sig = sig & (slope_correct * slope_error < 0)
    return float(np.nanmean(sig))


def encoding_meets_minimum(test, df):
    m = ENCODING[test]["minimum"]
    if len(df) < m.get("n", 0):
        return False
    if "ones" in m and (df[m["ones"][0]] == 1).sum() < m["ones"][1]:
        return False
    if "zeros" in m and (df[m["zeros"][0]] == 0).sum() < m["zeros"][1]:
        return False
    return True


def encoding_table(test, A, B):
    return A if ENCODING[test]["source"] == "A" else B


def encode(test, counts, real_df, imp_dfs):
    counts = np.asarray(counts, float)
    silent = (counts == 0).mean(axis=0) > SILENT_SHARE
    x = np.sqrt(counts)
    sd = x.std(axis=0)
    keep = ~silent & (sd > 0)
    out = {"n": len(real_df), "units_in": int(counts.shape[1]), "units_used": int(keep.sum())}
    if keep.sum() == 0:
        out["status"] = "no active units"
        return out
    Yp = (x[:, keep] - x[:, keep].mean(axis=0)) / sd[keep]
    real = encoding_fraction(test, Yp, real_df)
    null = np.array([encoding_fraction(test, Yp, d) for d in imp_dfs]) if imp_dfs else np.array([])
    out.update(status="ok", fraction=real)
    if null.size:
        out.update(
            null_median=float(np.median(null)),
            corrected=float(real - np.median(null)),
            M=int(null.size),
            p=float((1 + (null >= real).sum()) / (null.size + 1)),
        )
    return out


# --------------------------------------------------------------------------------------------
# Combining sessions, corrections
# --------------------------------------------------------------------------------------------
def fisher(p):
    p = np.asarray(p, float)
    p = p[np.isfinite(p)]
    if p.size == 0:
        return np.nan
    return float(stats.chi2.sf(-2 * np.log(p).sum(), 2 * p.size))


def holm(p):
    p = np.asarray(p, float)
    out = np.full_like(p, np.nan)
    ok = np.isfinite(p)
    if ok.sum() == 0:
        return out
    pv = p[ok]
    order = np.argsort(pv)
    m = len(pv)
    adj = np.maximum.accumulate((m - np.arange(m)) * pv[order])
    res = np.empty(m)
    res[order] = np.minimum(adj, 1)
    out[ok] = res
    return out


def bh(p):
    p = np.asarray(p, float)
    out = np.full_like(p, np.nan)
    ok = np.isfinite(p)
    if ok.sum() == 0:
        return out
    pv = p[ok]
    m = len(pv)
    order = np.argsort(pv)
    ranked = pv[order] * m / (np.arange(m) + 1)
    adj = np.minimum.accumulate(ranked[::-1])[::-1]
    res = np.empty(m)
    res[order] = np.minimum(adj, 1)
    out[ok] = res
    return out


REGION_COLUMNS = [
    "test",
    "region",
    "sessions",
    "units",
    "fisher_p",
    "median_corrected",
    "share_sessions_p05",
]


def region_summary(sess, score_col="corrected", p_col="p"):
    """Per test and region: sessions, units, Fisher p, median null-corrected score, share of sessions p<0.05."""
    if len(sess) == 0 or "region" not in sess or p_col not in sess:
        return pd.DataFrame(columns=REGION_COLUMNS)
    rows = []
    for (test, region), g in sess.groupby(["test", "region"]):
        g = g[g[p_col].notna()]
        rows.append(
            {
                "test": test,
                "region": region,
                "sessions": int(len(g)),
                "units": int(g["units_used"].sum()) if "units_used" in g else np.nan,
                "fisher_p": fisher(g[p_col]) if len(g) >= MIN_SESSIONS_REGION else np.nan,
                "median_corrected": float(g[score_col].median()) if len(g) else np.nan,
                "share_sessions_p05": float((g[p_col] < 0.05).mean()) if len(g) else np.nan,
            }
        )
    return pd.DataFrame(rows, columns=REGION_COLUMNS)


# --------------------------------------------------------------------------------------------
# Simulated behaviour (used only when the phase 1 tables are not on disk)
# --------------------------------------------------------------------------------------------
def simulate_behaviour(n_mice=40, seed=1):
    """Trials and features tables with the columns of notebooks 01 and 02, from a generative model of the
    task with history effects and hesitation that depends on contrast and errors."""
    rng = np.random.default_rng(seed)
    rows = []
    for m in range(n_mice):
        bias_m, speed_m, skill_m = rng.normal(0, 0.3), rng.normal(0, 0.2), rng.normal(0, 0.3)
        for s in range(int(rng.integers(2, 4))):
            n = int(rng.integers(500, 900))
            pl = np.full(n, 0.5)
            t, cur = 90, int(rng.integers(0, 2))
            while t < n:
                length = int(rng.integers(20, 100))
                pl[t : t + length] = (0.2, 0.8)[cur]
                t, cur = t + length, 1 - cur
            side = np.where(rng.random(n) < pl, -1, 1)
            c = rng.choice(CONTRASTS, n)
            choice = np.zeros(n, int)
            fb = np.zeros(n, int)
            hes = np.zeros(n)
            for i in range(n):
                drive = side[i] * c[i] * (6 + 2 * skill_m) + 1.2 * (0.5 - pl[i]) * 2 + bias_m
                if i > 0 and choice[i - 1] != 0:
                    rep = (0.5 - 0.6 * c[i - 1]) if fb[i - 1] == 1 else (-0.3 + 0.3 * c[i - 1])
                    drive += -choice[i - 1] * rep
                if rng.random() < 0.01:
                    choice[i], fb[i] = 0, -1
                else:
                    choice[i] = -1 if rng.random() < 1 / (1 + np.exp(-drive)) else 1
                    err = int(choice[i] != -side[i])
                    fb[i] = -1 if err else 1
                    incongruent = float(
                        side[i] * (0.5 - pl[i]) < 0
                    )  # stimulus against the block prior
                    hes[i] = (
                        -1.2 * c[i]
                        + 0.8 * err
                        + 0.8 * incongruent
                        - 1.5 * err * c[i]
                        + rng.normal(0, 1)
                    )
            rt = np.exp(np.log(0.28) + speed_m + 0.35 * hes + rng.normal(0, 0.7, n))
            rev = rng.poisson(0.6 * np.exp(0.3 * hes)).astype(float)
            exc = np.log1p(rng.gamma(1.0, 0.25 * np.exp(0.25 * hes)))
            nogo = choice == 0
            rt[nogo], rev[nogo], exc[nogo] = np.nan, np.nan, np.nan
            # event times: stimulus, movement, feedback 0.3 s after movement, next stimulus after the
            # stimulus is off (1 s after correct, 2 s after error feedback), a 0.5 s ITI and quiescence
            stim_on = np.zeros(n)
            fmove = np.full(n, np.nan)
            fbt = np.zeros(n)
            tcur = 5.0
            for i in range(n):
                stim_on[i] = tcur
                if not nogo[i]:
                    fmove[i] = tcur + rt[i]
                    fbt[i] = fmove[i] + 0.3
                else:
                    fbt[i] = tcur + 60
                off = fbt[i] + (1.0 if fb[i] == 1 else 2.0)
                tcur = off + 0.5 + rng.uniform(0.2, 0.5) + rng.exponential(0.3)
            rows.append(
                pd.DataFrame(
                    {
                        "eid": f"sim{m:03d}s{s}",
                        "subject": f"simmouse{m:03d}",
                        "trial": np.arange(n),
                        "choice": choice,
                        "feedbackType": fb,
                        "stim_side": side,
                        "contrast": c,
                        "signed_contrast": side * c,
                        "probabilityLeft": pl,
                        "RT": rt,
                        "stimOn_times": stim_on,
                        "firstMovement_times": fmove,
                        "feedback_times": fbt,
                        "wheel_reversals": rev,
                        "wheel_excess_path": exc,
                    }
                )
            )
    d = pd.concat(rows, ignore_index=True)
    trials = d.drop(columns=["wheel_reversals", "wheel_excess_path"])
    features = d[d["choice"] != 0].drop(
        columns=["stimOn_times", "firstMovement_times", "feedback_times"]
    )
    return trials, features


def approx_stim_off(trials):
    """Stimulus-off times approximated from feedback (1 s after correct, 2 s after error feedback), used
    only by the simulations; the real analysis reads stimOff_times from the IBL trials object."""
    fb = trials["feedback_times"].to_numpy(float)
    return fb + np.where(trials["feedbackType"].to_numpy() == 1, 1.0, 2.0)


# --------------------------------------------------------------------------------------------
# Simulated spike counts
# --------------------------------------------------------------------------------------------
def _ar1(rng, n, phi, sd, size):
    e = rng.normal(0, sd * np.sqrt(1 - phi**2), (size, n))
    x = np.empty((size, n))
    x[:, 0] = rng.normal(0, sd, size)
    for i in range(1, n):
        x[:, i] = phi * x[:, i - 1] + e[:, i]
    return x


def session_variables(t):
    """Per-trial variables of one session (all trials, in order) used by the simulator."""
    t = t.sort_values("trial").reset_index(drop=True)
    n = len(t)
    choice = t["choice"].to_numpy(float)
    side = t["stim_side"].to_numpy(float)
    c = t["contrast"].fillna(0).to_numpy(float)
    pl = t["probabilityLeft"].fillna(0.5).to_numpy(float)
    rt = (
        t["RT"].to_numpy(float)
        if "RT" in t
        else (t["firstMovement_times"] - t["stimOn_times"]).to_numpy(float)
    )
    fb = t["feedbackType"].to_numpy(float)
    prev_choice = np.r_[0, choice[:-1]]
    prev_fb = np.r_[0, fb[:-1]]
    subj = np.zeros(n)  # subjective prior: decaying average of past choices
    subj_slow = np.zeros(n)  # the same with a ten-trial time constant
    v = vs = 0.0
    for i in range(n):
        subj[i], subj_slow[i] = v, vs
        if choice[i] != 0:
            v = v + SUBJ_ALPHA * (-choice[i] - v)
            vs = vs + 0.1 * (-choice[i] - vs)
    logrt = np.log(np.clip(np.nan_to_num(rt, nan=np.nanmedian(rt)), 0.05, 10))
    return {
        "n": n,
        "trial": t["trial"].to_numpy(int),
        "choice": choice,
        "side": side,
        "contrast": c,
        "prior": (0.5 - pl) * 2,
        "subj": subj,
        "subj_slow": subj_slow,
        "logrt": logrt - logrt.mean(),
        "prev_choice": prev_choice,
        "prev_fb": prev_fb,
        "go": choice != 0,
    }


CODES = ("realistic", "choice_only", "prior_only", "prior_only_slow", "prevchoice_only")
SUBJ_ALPHA = 0.3  # learning rate of the simulated subjective prior
# SD of the encoding weights (log firing rate per unit of each variable) in the realistic code
SIM_SD = {
    "side": 0.25,
    "choice": 0.25,
    "prior": 0.3,
    "subj": 0.2,
    "rt": 0.2,
    "prev_choice": 0.2,
    "prev_fb": 0.2,
}


def simulate_region(rng, v, n_units, region="SIM", code="realistic", planted=None):
    """Simulated spike counts of one region in one session.

    v: session_variables(); planted: list of (component, target vector over trials, delta) with
    component 'mov' (pre-movement) or 'iti'. delta is the shift of the processed counts (SD) per unit of
    the target (per SD for continuous targets; targets are passed already scaled), in a random half of
    the units with random sign. Returns (mov bins, stim bins, realised shift per planted target)."""
    n = v["n"]
    U = n_units
    base = rng.normal(np.log(6.0), 0.8, U)  # log firing rate (Hz)
    L_iti = np.repeat(base[:, None], n, axis=1)
    if code == "realistic":
        s_side = 0.8 if region in ("VISp", "MIXED") else 0.25
        s_choice = {"GRN": 0.6, "MRN": 0.45, "MIXED": 0.6}.get(region, 0.25)
        sds = (
            dict(SIM_SD, side=s_side, choice=s_choice)
            if region in ("VISp", "GRN", "MRN", "MIXED")
            else dict(SIM_SD)
        )
        if region == "MIXED":  # strong mixed coding, also of the previous choice in the ITI
            sds["prev_choice"] = 0.6
        w = {k: rng.normal(0, s, U) for k, s in sds.items()}
        drift = _ar1(rng, n, 0.98, 0.25, U)
        shared = _ar1(rng, n, 0.98, 1.0, 2)
        load = rng.normal(0, 0.12, (U, 2))
        fast = rng.normal(0, 1.0, (2, n))
        load_f = rng.normal(0, 0.1, (U, 2))
        common = drift + load @ shared + load_f @ fast
        L_iti = (
            L_iti
            + common
            + np.outer(w["prior"], v["prior"])
            + np.outer(w["subj"], v["subj"])
            + np.outer(w["prev_choice"], v["prev_choice"])
            + np.outer(w["prev_fb"], v["prev_fb"])
        )
        stim_drive = v["side"] * np.sqrt(v["contrast"])
        L_stim = L_iti + np.outer(w["side"], stim_drive)
        L_mov = (
            L_iti
            + np.outer(w["side"], stim_drive)
            + np.outer(w["choice"], v["choice"])
            + np.outer(w["rt"], v["logrt"])
        )
    else:
        drift = _ar1(rng, n, 0.98, 0.1, U)
        L_iti = L_iti + drift
        if code == "choice_only":
            L_mov = L_iti + np.outer(rng.normal(0, 0.5, U), v["choice"])
            L_stim = L_iti.copy()
        elif code in ("prior_only", "prior_only_slow"):
            wp = rng.normal(0, 0.5, U)
            L_iti = L_iti + np.outer(
                wp, v["prior"] + v["subj" if code == "prior_only" else "subj_slow"]
            )
            L_stim, L_mov = L_iti.copy(), L_iti.copy()
        elif code == "prevchoice_only":
            L_iti = L_iti + np.outer(rng.normal(0, 0.5, U), v["prev_choice"])
            L_stim, L_mov = L_iti.copy(), L_iti.copy()
        else:
            raise ValueError(code)
    realised = []
    comps = {"mov": L_mov, "iti": L_iti}
    if planted:
        for comp, target, on, delta in planted:
            target = np.nan_to_num(np.asarray(target, float))
            on = np.asarray(on, bool)
            units = rng.permutation(U)[: U // 2]
            sign = rng.choice([-1.0, 1.0], units.size)
            dur = 0.10 if comp == "mov" else 0.50
            L = comps[comp]
            # pilot: SD of sqrt counts and mean count per unit, to scale the log-rate shift
            lam = np.exp(L[units]) * dur
            pilot = np.sqrt(rng.poisson(lam))
            s_u = pilot.std(axis=1) + 1e-6
            m_u = lam.mean(axis=1)
            shift = np.clip(2 * delta * s_u / np.sqrt(m_u + 0.25), 0, 3.0)
            for _ in range(2):  # one correction from the realised shift
                Lp = L.copy()
                Lp[units] += (sign * shift)[:, None] * target[None, :]
                cnt = rng.poisson(np.exp(Lp[units]) * dur)
                xs = np.sqrt(cnt)
                xs = (xs - xs.mean(axis=1, keepdims=True)) / (xs.std(axis=1, keepdims=True) + 1e-9)
                tc = target[on] - target[on].mean()
                slope = (xs[:, on] - xs[:, on].mean(axis=1, keepdims=True)) @ tc / (tc @ tc + 1e-12)
                r = float(np.mean(sign * slope))
                if r > 0:
                    shift = np.clip(shift * delta / r, 0, 3.0)
            cnt = rng.poisson(np.exp(L[units] + (sign * shift)[:, None] * target[None, :]) * dur)
            xs = np.sqrt(cnt)
            xs = (xs - xs.mean(axis=1, keepdims=True)) / (xs.std(axis=1, keepdims=True) + 1e-9)
            r = float(
                np.mean(
                    sign
                    * ((xs[:, on] - xs[:, on].mean(axis=1, keepdims=True)) @ tc / (tc @ tc + 1e-12))
                )
            )
            L[units] += (sign * shift)[:, None] * target[None, :]
            realised.append(r)
        L_mov, L_iti = comps["mov"], comps["iti"]
    # bins: stimulus-aligned bins before onset follow the ITI rate, from onset the stimulus rate;
    # movement-aligned bins follow the movement rate
    stim_t = STIM_EDGES[:-1]
    rate_stim = (
        np.where(stim_t[None, None, :] < 0, np.exp(L_iti)[:, :, None], np.exp(L_stim)[:, :, None])
        * BIN
    )
    stim = rng.poisson(rate_stim).clip(0, 255).astype(np.uint8)
    rate_mov = np.repeat((np.exp(L_mov) * BIN)[:, :, None], len(MOV_EDGES) - 1, axis=2)
    mov = rng.poisson(rate_mov).clip(0, 255).astype(np.uint8)
    mov[:, ~v["go"], :] = 0
    return mov, stim, realised


# --------------------------------------------------------------------------------------------
# Session files
# --------------------------------------------------------------------------------------------
def load_session(path):
    with np.load(path, allow_pickle=False) as z:
        d = {k: z[k] for k in z.files}
    d["unit_region"] = d["unit_region"].astype(str)
    d["region"] = region_of(d["unit_region"])
    return d


def included_regions(sess, min_units=MIN_UNITS_SESSION):
    regs, counts = np.unique(sess["region"], return_counts=True)
    return {
        r: int(c) for r, c in zip(regs, counts) if c >= min_units and r not in ("void", "root", "")
    }


# --------------------------------------------------------------------------------------------
# Pipeline: one test over the sessions of a dataset
# --------------------------------------------------------------------------------------------
def region_inclusion(paths, min_units=MIN_UNITS_SESSION):
    """Units per region and session, and the regions that meet the inclusion criteria
    (>= min_units units in a session; >= 2 such sessions and >= 20 units in total)."""
    rows = []
    for eid, path in paths.items():
        with np.load(path, allow_pickle=False) as z:
            reg = region_of(z["unit_region"].astype(str))
        for r, c in zip(*np.unique(reg, return_counts=True)):
            rows.append({"eid": eid, "region": r, "units": int(c)})
    u = pd.DataFrame(rows, columns=["eid", "region", "units"])
    u = u[~u["region"].isin(["void", "root", ""])]
    u["session_included"] = u["units"] >= min_units
    inc = (
        u[u["session_included"]]
        .groupby("region")
        .agg(sessions=("eid", "size"), units=("units", "sum"))
    )
    regions = sorted(
        inc[(inc["sessions"] >= MIN_SESSIONS_REGION) & (inc["units"] >= MIN_UNITS_REGION)].index
    )
    return u, regions


def align_rows(test, sess, d, window=None):
    """Rows of the session file for the eligible trials of a test; for N3, drop pairs whose ITI window
    starts before the previous stimulus was turned off."""
    spec = TESTS[test]
    rows = np.searchsorted(sess["trial"], d["trial"].to_numpy())
    rows = np.clip(rows, 0, len(sess["trial"]) - 1)
    ok = sess["trial"][rows] == d["trial"].to_numpy()
    n_excl = 0
    if spec["source"] in ("B", "C"):
        off = sess.get("stimOff_times")
        if off is None or not np.isfinite(off).any():
            return None, None, -1
        start = WINDOWS[window if isinstance(window, str) else spec["window"]][1]
        prow = np.clip(
            np.searchsorted(sess["trial"], d["trial"].to_numpy() - 1), 0, len(sess["trial"]) - 1
        )
        prev_off = np.where(sess["trial"][prow] == d["trial"].to_numpy() - 1, off[prow], np.nan)
        win_start = sess["stimOn_times"][rows] + start
        good = np.isfinite(prev_off) & np.isfinite(win_start) & (win_start > prev_off)
        n_excl = int((ok & ~good).sum())
        ok &= good
    return d[ok].reset_index(drop=True), rows[ok], n_excl


def run_session(
    test,
    eid,
    path,
    d,
    pool,
    M_big,
    M_small,
    big_regions,
    regions,
    seed=1,
    window=None,
    min_units=MIN_UNITS_SESSION,
    l1=False,
    fold_seed=1,
    video=False,
    test_index=0,
    session_index=0,
    encoding=False,
    M_enc=50,
):
    """All included regions of one session for one test. d: the session's eligible rows."""
    sess = load_session(path)
    base = {"test": test, "eid": eid, "subject": d["subject"].iloc[0] if len(d) else ""}
    spec = ENCODING[test] if encoding else TESTS[test]
    if encoding:
        rows = np.searchsorted(sess["trial"], d["trial"].to_numpy())
        rows = np.clip(rows, 0, len(sess["trial"]) - 1)
        okr = sess["trial"][rows] == d["trial"].to_numpy()
        d, rows, n_excl = d[okr].reset_index(drop=True), rows[okr], 0
        if spec["source"] == "B":
            d2, rows2, n_excl = align_rows("N3b_win", sess, d, None)
            if d2 is None:
                return [{**base, "status": "no stimOff_times"}]
            d, rows = d2, rows2
        if not encoding_meets_minimum(test, d):
            return [{**base, "status": "below minimum", "n": len(d)}]
    else:
        d, rows, n_excl = align_rows(test, sess, d, window)
        if d is None:
            return [{**base, "status": "no stimOff_times"}]
        y = d[spec["target"]].to_numpy(float)
        cond = d[spec["cond"]].to_numpy(float) if spec["cond"] else None
        if not meets_minimum(spec["minimum"], y, cond):
            return [{**base, "status": "below minimum", "n": len(d), "excluded_stimoff": n_excl}]
    rng = np.random.default_rng([seed, test_index, session_index])
    M_draw = M_enc if encoding else M_big
    imps = pool.draw(eid, base["subject"], len(d), M_draw, rng)
    if imps is None:
        return [{**base, "status": "too few imposters", "n": len(d)}]
    imp_dfs = [pool.payload(e, len(d)) for e in imps]
    extra = None
    if video:
        if not bool(sess.get("video_qc_pass", np.array(False))):
            return [{**base, "status": "video QC failed or missing"}]
        extra = np.column_stack([sess["video_motion_energy"][rows], sess["video_paw_speed"][rows]])
        if not np.isfinite(extra).all():
            return [{**base, "status": "video features missing on some trials"}]
    out = []
    for region, nu in included_regions(sess, min_units).items():
        if region not in regions:
            continue
        units = np.flatnonzero(sess["region"] == region)
        cnt = window_counts(sess, window or spec["window"], units, rows)
        if encoding:
            r = encode(test, cnt, d, imp_dfs if region in big_regions else [])
        else:
            M = M_big if region in big_regions else M_small
            r = decode(test, cnt, d, imp_dfs[:M], seed=fold_seed, l1=l1, extra_Z=extra)
        out.append({**base, "region": region, "excluded_stimoff": n_excl, **r})
    return out or [{**base, "status": "no included region"}]


def run_test(
    test,
    paths,
    table,
    pool,
    regions,
    big_regions,
    M_big=200,
    M_small=100,
    seed=1,
    n_jobs=1,
    encoding=False,
    **kw,
):
    from joblib import Parallel, delayed

    groups = {e: g.sort_values("trial").reset_index(drop=True) for e, g in table.groupby("eid")}
    eids = [e for e in paths if e in groups]
    names = list(ENCODING) if encoding else list(TESTS)
    ti = names.index(test)
    items = [(i, e) for i, e in enumerate(eids)]
    n_chunks = max(1, min(len(items), 4 * (os.cpu_count() or 1)))
    chunks = [items[c::n_chunks] for c in range(n_chunks)]
    jobs = (
        delayed(_run_chunk)(
            test,
            [(i, e, paths[e], groups[e]) for i, e in ch],
            pool,
            M_big,
            M_small,
            big_regions,
            regions,
            seed,
            ti,
            encoding,
            kw,
        )
        for ch in chunks
        if ch
    )
    res = Parallel(n_jobs=n_jobs)(jobs)
    missing = [
        {"test": test, "eid": e, "status": "not in the trial set"} for e in paths if e not in groups
    ]
    return pd.DataFrame([r for rr in res for r in rr] + missing)


def _run_chunk(test, items, pool, M_big, M_small, big_regions, regions, seed, ti, encoding, kw):
    from threadpoolctl import threadpool_limits

    out = []
    with threadpool_limits(limits=1):
        for i, e, path, d in items:
            out += run_session(
                test,
                e,
                path,
                d,
                pool,
                M_big,
                M_small,
                big_regions,
                regions,
                seed=seed,
                test_index=ti,
                session_index=i,
                encoding=encoding,
                **kw,
            )
    return out


# --------------------------------------------------------------------------------------------
# Simulated datasets
# --------------------------------------------------------------------------------------------
def planted_target(test, eid, A, B, v):
    """Target of a test on every trial of a session (zero outside the test's trials): binary targets as
    0/1, continuous targets in SD units."""
    spec = TESTS[test]
    tab = test_table(test, A, B)
    d = tab[tab["eid"] == eid]
    target = np.zeros(v["n"])
    on = np.zeros(v["n"], bool)
    if len(d) == 0:
        return target, on
    y = d[spec["target"]].to_numpy(float)
    if spec["kind"] == "reg":
        y = (y - y.mean()) / (y.std() + 1e-12)
    rows = np.searchsorted(v["trial"], d["trial"].to_numpy())
    target[rows] = y
    on[rows] = True
    return target, on


def component_of(test):
    return "mov" if TESTS[test]["window"] == "premove" else "iti"


def simulate_session_file(eid, t_session, layout, planted, A, B, seed):
    """Content of a simulated session file: layout {region: units}; planted {region: [(test, delta)]}."""
    rng = np.random.default_rng(seed)
    v = session_variables(t_session)
    ts = t_session.sort_values("trial")
    movs, stims, regs, real = [], [], [], {}
    for region, nu in layout.items():
        pl = [
            (component_of(tst), *planted_target(tst, eid, A, B, v), dl)
            for tst, dl in planted.get(region, [])
        ]
        mov, stim, r = simulate_region(
            rng, v, nu, region=region, code="realistic", planted=pl or None
        )
        movs.append(mov)
        stims.append(stim)
        regs += [region] * nu
        for (tst, _), rr in zip(planted.get(region, []), r):
            real[f"{region}:{tst}"] = rr
    return {
        "trial": v["trial"],
        "stimOn_times": ts["stimOn_times"].to_numpy(float),
        "firstMovement_times": ts["firstMovement_times"].to_numpy(float),
        "stimOff_times": approx_stim_off(ts),
        "mov": np.concatenate(movs),
        "stim": np.concatenate(stims),
        "unit_region": np.array(regs),
        "unit_id": np.arange(len(regs)),
        "meta_source": np.array("simulated"),
    }, real


def planted_from_rows(test, d, v):
    """planted_target() from the session's eligible rows."""
    spec = TESTS[test]
    target = np.zeros(v["n"])
    on = np.zeros(v["n"], bool)
    y = d[spec["target"]].to_numpy(float)
    if spec["kind"] == "reg":
        y = (y - y.mean()) / (y.std() + 1e-12)
    rows = np.searchsorted(v["trial"], d["trial"].to_numpy())
    target[rows] = y
    on[rows] = True
    return target, on


def simulated_check_session(
    test, eid, pool, t_session, n_units, delta, code, M, seed, region="SIM"
):
    if code.startswith("mixed:"):  # realistic code with strong mixed side and choice coding
        code, region = "realistic", "MIXED"
    elif "@" in code:  # realistic code of a named region, e.g. "realistic@VISp"
        code, region = code.split("@")
    """One simulated region in one real (or simulated) session: decode the test with its imposter null."""
    rng = np.random.default_rng(seed)
    s = pool.sessions[eid]
    d = s["df"]
    imps = pool.draw(eid, s["subject"], len(d), M, rng, min_imposters=min(50, M))
    if imps is None:
        return {"test": test, "eid": eid, "status": "too few imposters"}
    imp_dfs = [pool.payload(e, len(d)) for e in imps]
    v = session_variables(t_session)
    pl = [(component_of(test), *planted_from_rows(test, d, v), delta)] if delta > 0 else None
    mov, stim, real = simulate_region(rng, v, n_units, region=region, code=code, planted=pl)
    rows = np.searchsorted(v["trial"], d["trial"].to_numpy())
    cnt = window_counts({"mov": mov, "stim": stim}, TESTS[test]["window"], np.arange(n_units), rows)
    r = decode(test, cnt, d, imp_dfs, seed=1)
    return {
        "test": test,
        "eid": eid,
        "units": n_units,
        "delta": delta,
        "code": code,
        "seed": seed,
        "realised_delta": real[0] if real else 0.0,
        **r,
    }


def _check_chunk(test, items, pool, t_by):
    from threadpoolctl import threadpool_limits

    with threadpool_limits(limits=1):
        return [simulated_check_session(test, e, pool, t_by[e], *rest) for e, *rest in items]


def simulated_checks(test, items, pool, trials, n_jobs=-1):
    """items: list of (eid, n_units, delta, code, M, seed). Runs simulated_check_session in parallel chunks."""
    from joblib import Parallel, delayed

    eids = sorted({it[0] for it in items})
    t_by = {e: g for e, g in trials[trials["eid"].isin(eids)].groupby("eid")}
    n_chunks = max(1, min(len(items), 4 * (os.cpu_count() or 1)))
    chunks = [items[c::n_chunks] for c in range(n_chunks)]
    res = Parallel(n_jobs=n_jobs)(
        delayed(_check_chunk)(test, ch, pool, {e: t_by[e] for e in {i[0] for i in ch}})
        for ch in chunks
        if ch
    )
    return pd.DataFrame([r for rr in res for r in rr])


def eligible_sessions(test, pool, M_min=50):
    out = []
    for e, s in pool.sessions.items():
        if meets_minimum(TESTS[test]["minimum"], s["y"], s["cond"]):
            if len(pool.candidates(e, s["subject"], s["n"])) >= M_min:
                out.append(e)
    return out


def detection_rate(sess, k, R, alpha, rng):
    """Share of simulated regions of k sessions (drawn without replacement from sess) whose Fisher p is
    below alpha and whose median null-corrected score is above 0."""
    p = sess["p"].to_numpy(float)
    c = sess["corrected"].to_numpy(float)
    if len(p) < k:
        return np.nan
    hits = 0
    for _ in range(R):
        i = rng.choice(len(p), k, replace=False)
        hits += (fisher(p[i]) < alpha) and (np.median(c[i]) > 0)
    return hits / R


def holm_family_rate(sess, n_regions, k, R, rng):
    """Region-level rate of Holm-significant results (and median > 0) in families of n_regions null regions
    of k sessions each."""
    p = sess["p"].to_numpy(float)
    c = sess["corrected"].to_numpy(float)
    if len(p) < n_regions * k:
        return np.nan
    sig = 0
    for _ in range(R):
        i = rng.choice(len(p), n_regions * k, replace=False).reshape(n_regions, k)
        fp = np.array([fisher(p[r]) for r in i])
        med = np.array([np.median(c[r]) for r in i])
        sig += ((holm(fp) < 0.05) & (med > 0)).sum()
    return sig / (R * n_regions)
