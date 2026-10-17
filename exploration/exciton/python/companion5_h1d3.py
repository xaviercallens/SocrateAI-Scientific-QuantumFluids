#!/usr/bin/env python3
"""Version-5 figure of paper V: the certified two-point gap in d = 3 as a function of alpha (H1d3, CLAIM-132).
Reads only committed summaries: three_d/H1d3/summary.json (certified UB*, E_min, E_Siegel per alpha) and
three_d/H1ppp/RESULTS.md-derived lower bounds B at alpha = pi, 2, 4, 8 (hard-coded below, as printed in H1d/RESULTS.md).
Writes paper/figs_companion5/fig_h1d3.{pdf,png}. Same palette as companion5_round2.py."""
import json, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(R, "..", "..", "paper", "figs_companion5"); os.makedirs(OUT, exist_ok=True)
B, O, A = "#2a78d6", "#eb6834", "#1baf7a"
INK2, GRID = "#52514e", "#e4e3df"
plt.rcParams.update({"axes.edgecolor": INK2, "axes.labelcolor": "#0b0b0b", "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6})

S = json.load(open(f"{R}/three_d/H1d3/summary.json"))
BLOW = {"pi": 0.223217819358, "2": 1.01101824668, "4": 0.0727564554394, "8": 0.000394760289342}   # H1''' certified lower bounds
al = np.array([np.pi if r["alpha"] == "pi" else float(r["alpha"]) for r in S["D3"]])
Emin = np.array([float(r["E_min"]) for r in S["D3"]]); UB = np.array([float(r["UB_star"]) for r in S["D3"]])
Es = np.array([float(r["E_Siegel"]) for r in S["D3"]])
gap_norm = (Emin - UB) / (Es - Emin)
gap_rel = (Emin - UB) / Emin
which = [r["which"] for r in S["D3"]]

fig, ax = plt.subplots(1, 2, figsize=(11.0, 3.9))
# (a) Siegel-normalised certified gap (lower bound on the true gap) with the pinned intervals
ax[0].semilogy(al, gap_norm, "o-", color=B, ms=5, label="certified lower bound on the gap (H1d3)")
for r in S["D3"]:
    if r["alpha"] in BLOW:
        a = np.pi if r["alpha"] == "pi" else float(r["alpha"])
        lo = float(r["gap_siegel_norm"]); hi = (float(r["E_min"]) - BLOW[r["alpha"]]) / (float(r["E_Siegel"]) - float(r["E_min"]))
        ax[0].errorbar([a], [np.sqrt(lo * hi)], yerr=[[np.sqrt(lo * hi) - lo], [hi - np.sqrt(lo * hi)]], fmt="none", ecolor=O,
                       elinewidth=2.2, capsize=7, capthick=2.2, zorder=5,
                       label="true gap, pinned by H1$'''$ lower bounds (interval at most 15% wide)" if r["alpha"] == "2" else None)
ax[0].axvline(np.pi, color=INK2, lw=0.8, ls="--"); ax[0].text(np.pi + 0.1, 2e-2, r"$\alpha=\pi$ (self-dual, $E_{\rm FCC}=E_{\rm BCC}$)", fontsize=8, color=INK2)
ax[0].set_xlabel(r"$\alpha$"); ax[0].set_ylabel(r"$(E_{\min}-\mathrm{UB}^*)\,/\,(E_{\rm Siegel}-E_{\min})$")
ax[0].set_title("(a) two-point gap, normalised by the lattice's gain over a random lattice", fontsize=9, loc="left")
ax[0].set_ylim(5e-10, 4e-2); ax[0].legend(fontsize=8, loc="lower right")
# (b) relative gap and which lattice is the reference
for lat, col, mk in (("BCC", A, "s"), ("FCC", O, "^")):
    m = np.array([w.startswith(lat) or a == "pi" for w, a in zip(which, [r["alpha"] for r in S["D3"]])])   # pi: both lattices, exactly
    ax[1].semilogy(al[m], gap_rel[m], mk, color=col, ms=5, label=f"reference {lat}")
ax[1].semilogy(al, gap_rel, "-", color=INK2, lw=0.8, zorder=0)
ax[1].axvline(np.pi, color=INK2, lw=0.8, ls="--")
ax[1].set_xlabel(r"$\alpha$"); ax[1].set_ylabel(r"$1-\mathrm{UB}^*/E_{\min}$")
ax[1].set_title("(b) certified relative gap below $\\min(E_{\\rm FCC},E_{\\rm BCC})$", fontsize=9, loc="left")
ax[1].legend(fontsize=8, loc="lower right")
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(f"{OUT}/fig_h1d3.{ext}", dpi=170)
print("alpha, Siegel-normalised, relative:")
for a, g, gr in zip(al, gap_norm, gap_rel):
    print(f"{a:6.3f} {g:.3e} {gr:.3e}")
