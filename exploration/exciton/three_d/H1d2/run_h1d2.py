"""H1d2 driver (PREREG.md): certified upper bounds on the Gaussian-energy two-point bound as a function of alpha, with the
frozen H1d code (../H1d/dual.py, commit 4e596f0, unchanged).  Usage: python run_h1d2.py CASE ALPHA S M
CASE in {V1 (d=1), D3 (d=3)}; ALPHA a decimal string (e.g. 0.5, 1.2) -- pi, 2, 4, 8 in d=3 are taken from ../H1d/records.
Writes records/CASE_a{ALPHA}_s{S}_m{M}.json (resumable: existing records are skipped)."""
import json
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "H1d"))
from flint import arb  # noqa: E402
from dual import solve, certify  # noqa: E402

D = {"V1": 1, "D3": 3}


def main():
    case, al, s, m = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    os.makedirs(os.path.join(HERE, "records"), exist_ok=True)
    path = os.path.join(HERE, "records", f"{case}_a{al}_s{s}_m{m}.json")
    if os.path.exists(path):
        print("record exists, skipping", path); return
    fa = Fraction(al)                       # exact rational alpha, used both for the float LP and the arb certificate
    d = D[case]
    t0 = time.time()
    sol = solve(d, m, float(fa), s)
    t1 = time.time()
    rec = {"case": case, "d": d, "alpha": al, "s": s, "m": m, "n_orbits": sol["n_orbits"], "UB_float": float(sol["UB_float"]),
           "solve_s": t1 - t0}
    try:
        cert = certify(sol, arb(fa.numerator) / fa.denominator)
        rec["certified"] = True
    except Exception as e:
        cert = {"error": repr(e)[:2000]}
        rec["certified"] = False
    rec["certificate"] = cert
    rec["certify_s"] = time.time() - t1
    lam = [Fraction(max(0.0, float(x))).limit_denominator(2 ** 64) for x in sol["lam"]]
    rec["reps"] = [list(b) for b in sol["reps"]]
    rec["orbit_sizes"] = [int(z) for z in sol["size"]]
    rec["lambda_float_rounded"] = [str(x) for x in lam]
    tmp = path + ".tmp"
    json.dump(rec, open(tmp, "w"))
    os.replace(tmp, path)
    print(f"[{case} a={al} s={s} m={m}] UB_float={rec['UB_float']!r} certified={rec['certified']} "
          f"{json.dumps(cert)[:200]} ({t1 - t0:.0f}+{rec['certify_s']:.0f}s)", flush=True)


if __name__ == "__main__":
    main()
