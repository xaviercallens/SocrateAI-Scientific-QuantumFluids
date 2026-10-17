"""H1d3 evaluation (PREREG.md): H1d2's records (../H1d2/records, ../H1d/records) read with the eps-aware d = 1 gate
   UB* <= E_Z (1 + 1e-6) + 2 eps sum_{x != 0} Gamma(x), eps = 1e-8 (the LP's mu >= eps buffer, PREREG.md).  Otherwise identical to H1d2/evaluate.py.  Reads records/*.json and, for alpha = pi, 2, 4, 8 in d = 3, ../H1d/records (same frozen
code).  Per alpha: UB* = min over certified grids of the UPPER end of the UB ball; gap to min(E_FCC, E_BCC); the same gap
normalised by E_Siegel - E_min with E_Siegel = (pi/alpha)^{3/2} (expected energy of a random unit-density lattice, CdCI
Sec. 1).  Writes summary.json, prints the table."""
import glob
import json
import math
import os
import sys

import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
REC = os.path.join(HERE, "..", "H1d2", "records")
sys.path.insert(0, os.path.join(HERE, "..", "H1"))
from lp_bound import theta_sum, lattice  # noqa: E402

mp.mp.dps = 50
ALPHAS_D3 = ["0.5", "0.7", "1", "1.2", "1.5", "2", "2.5", "pi", "3.5", "4", "5", "6", "8"]
H1D = {"pi": "D3pi", "2": "D3a2", "4": "D3a4", "8": "D3a8"}


def ball_upper(s):
    body = s.strip("[]").split("+/-")
    return mp.mpf(body[0]) + (mp.mpf(body[1]) if len(body) > 1 else 0)


def fval(al):
    return mp.pi if al == "pi" else mp.mpf(al)


def load_case(case, al):
    if case == "D3" and al in H1D:
        paths = glob.glob(os.path.join(HERE, "..", "H1d", "records", f"{H1D[al]}_s*_m*.json"))
    else:
        paths = glob.glob(os.path.join(REC, f"{case}_a{al}_s*_m*.json"))
    return [json.load(open(p)) for p in sorted(paths)]


def main():
    out = {"V1": [], "D3": [], "gates_pass": True}
    for al in ("0.5", "8"):
        a = fval(al)
        E_Z = 2 * mp.nsum(lambda n: mp.exp(-a * n * n), [1, mp.inf])
        recs = load_case("V1", al)
        def sum_gamma(r):                       # sum_{x != 0} Gamma(x) in d = 1: theta sums of the folded classes
            a2 = a / r["s"] ** 2; m = r["m"]
            return sum(mp.nsum(lambda j: mp.exp(-a2 * (x + m * j) ** 2), [-mp.inf, mp.inf]) for x in range(1, m))
        cert = [(ball_upper(r["certificate"]["UB_ball"]), r["s"], r["m"], sum_gamma(r)) for r in recs if r.get("certified")]
        row = {"alpha": al, "n": len(recs), "n_cert": len(cert)}
        if cert:
            # the gate is per grid: the grid with the smallest excess over its own eps-aware tolerance decides
            exc = [(u - E_Z * (1 + mp.mpf("1e-6")) - 2 * mp.mpf("1e-8") * sg, u, s_, m_, sg) for u, s_, m_, sg in cert]
            e_best = min(exc); best = (e_best[1], e_best[2], e_best[3])
            row.update({"UB_star": mp.nstr(best[0], 15), "E_Z": mp.nstr(E_Z, 15), "rel": mp.nstr(best[0] / E_Z - 1, 5),
                        "eps_term_rel": mp.nstr(2 * mp.mpf("1e-8") * e_best[4] / E_Z, 5), "best_grid": f"s{best[1]}_m{best[2]}",
                        "void": bool(any(u < E_Z * (1 - mp.mpf("1e-12")) for u, _, _, _ in cert))})
            row["verdict"] = "VOID (bug)" if row["void"] else ("pass" if e_best[0] <= 0 else "FAIL")
        else:
            row["verdict"] = "no certified UB (FAIL)"
        if row["verdict"] != "pass":
            out["gates_pass"] = False
        out["V1"].append(row)
    for al in ALPHAS_D3:
        a = fval(al)
        Ef = theta_sum(lattice("FCC"), float(a))[0]; Eb = theta_sum(lattice("BCC"), float(a))[0]
        Emin = mp.mpf(min(Ef, Eb)); Esieg = (mp.pi / a) ** mp.mpf(1.5)
        recs = load_case("D3", al)
        cert = [(ball_upper(r["certificate"]["UB_ball"]), r["s"], r["m"]) for r in recs if r.get("certified")]
        row = {"alpha": al, "n": len(recs), "n_cert": len(cert), "E_min": mp.nstr(Emin, 15), "which": "FCC" if Ef <= Eb else "BCC",
               "E_Siegel": mp.nstr(Esieg, 12), "not_certified": [(r["s"], r["m"]) for r in recs if not r.get("certified")]}
        if cert:
            best = min(cert)
            gap = Emin - best[0]
            row.update({"UB_star": mp.nstr(best[0], 15), "best_grid": f"s{best[1]}_m{best[2]}", "gap_abs": mp.nstr(gap, 6),
                        "gap_rel": mp.nstr(gap / Emin, 6), "gap_siegel_norm": mp.nstr(gap / (Esieg - Emin), 6),
                        "UB_by_grid": {f"s{s}_m{m}": mp.nstr(u, 15) for u, s, m in cert}})
            row["verdict"] = "UB < min(FCC,BCC)" if best[0] < Emin * (1 - mp.mpf("1e-12")) else "not shown at this resolution"
        else:
            row["verdict"] = "no certified UB"
        out["D3"].append(row)
    if not out["gates_pass"]:
        for row in out["D3"]:
            row["note"] = "gated: a d = 1 validation gate failed (reported, not a registered result)"
    shown = [r for r in out["D3"] if r.get("verdict") == "UB < min(FCC,BCC)"]
    out["n_alpha_shown"] = [len(shown), len(ALPHAS_D3)]
    if shown:
        out["argmax_gap_siegel_norm"] = max(shown, key=lambda r: mp.mpf(r["gap_siegel_norm"]))["alpha"]
    json.dump(out, open(os.path.join(HERE, "summary.json"), "w"), indent=1)
    for r in out["V1"]:
        print("V1", json.dumps(r))
    for r in out["D3"]:
        print(json.dumps({k: v for k, v in r.items() if k != "UB_by_grid"}))
    print("gates pass:", out["gates_pass"], "| shown:", out["n_alpha_shown"], "| argmax Siegel-normalised gap:", out.get("argmax_gap_siegel_norm"))


if __name__ == "__main__":
    main()
