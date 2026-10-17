"""rig4 regression: certify every stored H1''/H1''' coefficient vector with rig4 and compare with recertify_output.txt."""
import glob, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rig4
from flint import fmpq
H = os.path.dirname(os.path.abspath(__file__))
ref = {}
for l in open(os.path.join(H, "recertify_output.txt")):
    m = re.match(r"(\S+) recert B_lower \[([0-9.]+)", l)
    if m: ref[os.path.basename(m.group(1))] = m.group(2)
def parse(x): return fmpq(*map(int, x.split("/"))) if "/" in x else fmpq(int(x))
bad = 0
for p in sorted(glob.glob(os.path.join(H, "records", "*.json")) + glob.glob(os.path.join(H, "..", "H1pp", "records", "*.json"))):
    r = json.load(open(p)); t = time.time()
    lp = rig4.HPRig(r["d"], r["alpha"], r["b"], r["K"], lam=r["lam"], gcut=r["gcut"])
    lp.c = [parse(x) for x in r["solve"]["best_coeffs_exact"]]
    try:
        c = lp.certify(); B = c["B_lower"].strip("[").split(" ")[0]; status = "OK"
    except Exception as e:
        B, status, c = None, f"FAIL {e!r}"[:80], {}
    rb = ref.get(os.path.basename(p), "?")
    agree = B is not None and B[:19] == rb[:19]
    bad += not agree
    print(f"{os.path.basename(p):14s} rig4 B={B and B[:22]} recert={rb[:22]} agree19={agree} lam={c.get('lam_used')} delta={c.get('delta')} retries={len(c.get('fhat_retries', []))} {status} {time.time()-t:.1f}s", flush=True)
print("DISAGREEMENTS:", bad)
