"""Independent reproduction of F1s2/RESULTS.md numbers from the records (does not import analyse_F1s2.py)."""
import glob, json, os, sys, itertools
import numpy as np
ROOT = "/home/xavkal/xdev/SocrateAI-Scientific-QuantumFluids/exploration/exciton/three_d"
sys.path.insert(0, ROOT + "/C"); sys.path.insert(0, ROOT + "/F1")
import run_C as R
import run_F1 as F
LD = np.longdouble

# --- own 600-cell: binary icosahedral group closure under quaternion multiplication
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])
phi = (1 + 5 ** 0.5) / 2
gens = [np.array([0.5, 0.5, 0.5, 0.5]), np.array([0.5, 0.5 * phi, 0.5 / phi, 0.0]), np.array([0, 1, 0, 0.0])]
G = [np.array([1, 0, 0, 0.0])]
changed = True
while changed:
    changed = False
    for g in list(G):
        for h in gens:
            x = qmul(g, h)
            if not any(np.linalg.norm(x - y) < 1e-9 for y in G):
                G.append(x); changed = True
own600 = np.array(G); assert len(own600) == 120, len(own600)
C6 = R.cell600()
def energy_ld(X, a):
    Xl = X.astype(LD); Xl = Xl / np.sqrt((Xl * Xl).sum(1, keepdims=True)); Gm = Xl @ Xl.T; d2 = LD(2) - LD(2) * Gm
    np.fill_diagonal(d2, LD(1)); f = np.exp(-LD(a) * d2); np.fill_diagonal(f, LD(0)); return LD(0.5) * f.sum()
CH600 = 2 * np.sin(np.pi / 10)
print("own 600-cell min chord", F.min_chord(own600), "cell600 min chord", F.min_chord(C6), "2sin(pi/10)", CH600)
print("inner-product spectra identical:", np.allclose(np.sort((own600 @ own600.T).ravel()), np.sort((C6 @ C6.T).ravel()), atol=1e-12))
E600 = {}
for a in (0.5, 1.0, 2.0, 4.0):
    e_own = float(energy_ld(own600, a)); e_c = R.energy(C6, "g", a); E600[a] = e_c
    print(f"E_600({a}) own-ld {e_own:.12f}  run_C {e_c:.12f}  F1 {F.energy_grad(C6.ravel(),120,a)[0]:.12f}  rel diff {abs(e_own-e_c)/e_c:.1e}")

recs = {}
for p in glob.glob(ROOT + "/F1s2/records/N120_s*.json"):
    r = json.load(open(p)); recs[r["start"]] = r
print("records:", len(recs), "starts", sorted(recs))
# seeds
assert all(recs[s]["seed"] == 1000 * 120 + s + 300000 for s in recs), "seed formula"
# C's gauss4 seeds identical to F1 a=4 seeds? check F1 records
f1 = [json.loads(l) for l in open(ROOT + "/F1/records_N120.jsonl")]
f1a4 = {r["start"]: r for r in f1 if r["a_target"] == 4.0}
print("F1 a=4 seeds == F1s2 seeds:", all(f1a4[s]["seed"] == recs[s]["seed"] for s in recs))
f1a4hits = sorted(s for s, r in f1a4.items() if abs(r["homotopy"]["E"] - E600[4.0]) / E600[4.0] <= 1e-8 and abs(r["homotopy"]["min_chord"] - CH600) <= 1e-6)
print("F1 a=4 hits", f1a4hits)
# also check start point identity by regenerating y0 and comparing to C? (C stores nothing). skip.

hit = lambda E, ch, a: abs(E - E600[a]) / E600[a] <= 1e-8 and abs(ch - CH600) <= 1e-6
hitE = lambda E, a: abs(E - E600[a]) / E600[a] <= 1e-8

print("\n=== a0 stage ===")
rows = []
maxdE = 0; maxdch = 0
for s in sorted(recs):
    r = recs[s]; X = F.normalise(np.array(r["y_a0"]), 120)
    E = F.energy_grad(X.ravel(), 120, 0.5)[0]; Eld = float(energy_ld(X, 0.5)); ch = F.min_chord(X)
    g = F.energy_grad(X.ravel(), 120, 0.5)[1]
    a0 = r["a0"]
    maxdE = max(maxdE, abs(E - a0["E"]) / E); maxdch = max(maxdch, abs(ch - a0["min_chord"]))
    nit = sum(run["nit"] for run in a0["runs"])
    rows.append(dict(s=s, E=E, Eld=Eld, rel=(Eld - E600[0.5]) / E600[0.5], rel_stored=(a0["E"] - E600[0.5]) / E600[0.5], ch=ch, gmax=a0["gmax"],
                     gmax_re=float(np.abs(g).max()), nfev=a0["nfev"], nit=nit, nruns=len(a0["runs"]), msg=a0["runs"][-1]["msg"],
                     hit=hit(a0["E"], a0["min_chord"], 0.5), hitE=hitE(a0["E"], 0.5), hit_re=hit(E, ch, 0.5)))
print(f"stored a0.E vs recomputed max rel diff {maxdE:.1e}; chord max abs diff {maxdch:.1e}")
rel = np.array([x["rel"] for x in rows]); rels = np.array([x["rel_stored"] for x in rows]); ch = np.array([x["ch"] for x in rows])
print(f"a0 hits (E and chord): {sum(x['hit'] for x in rows)}  recomputed: {sum(x['hit_re'] for x in rows)}   energy-only: {sum(x['hitE'] for x in rows)}")
print(f"rel excess (ld from coords): min {rel.min():.2e} median {np.median(rel):.2e} max {rel.max():.2e}")
print(f"rel excess (stored double E): min {rels.min():.2e} median {np.median(rels):.2e} max {rels.max():.2e}")
print(f"abs excess: min {(rel*E600[0.5]).min():.2e} median {np.median(rel*E600[0.5]):.2e} max {(rel*E600[0.5]).max():.2e}")
print(f"min chord: min {ch.min():.3f} median {np.median(ch):.3f} max {ch.max():.3f}")
gm = np.array([x["gmax"] for x in rows]); print(f"gmax: min {gm.min():.1e} median {np.median(gm):.1e} max {gm.max():.1e}; gtol reached {(gm<=1e-10).sum()}")
nfev = np.array([x["nfev"] for x in rows]); nit = np.array([x["nit"] for x in rows])
print(f"nfev: min {nfev.min()} median {np.median(nfev)} max {nfev.max()};  nit: min {nit.min()} median {np.median(nit)} max {nit.max()}")
import collections
print("a0 messages:", collections.Counter(x["msg"] for x in rows))
print("a0 runs per start:", collections.Counter(x["nruns"] for x in rows))
cap = [x for x in rows if "ITERATIONS REACHED LIMIT" in x["msg"]]; noncap = [x for x in rows if "ITERATIONS REACHED LIMIT" not in x["msg"]]
print(f"on cap: {len(cap)}; not on cap: {len(noncap)}  nit range of non-cap {min(x['nit'] for x in noncap) if noncap else None}-{max(x['nit'] for x in noncap) if noncap else None}; nfev range non-cap {min(x['nfev'] for x in noncap) if noncap else None}-{max(x['nfev'] for x in noncap) if noncap else None}")
print("non-cap starts:", [(x["s"], x["nit"], x["nfev"]) for x in noncap])
print("nit of cap starts:", sorted(set(x["nit"] for x in cap)))
print("runs detail for a start on cap:", recs[0]["a0"]["runs"])
print("E_sub stored (start 0):", recs[0]["a0"]["E_sub"])

print("\n=== ladders ===")
for a in ("1.0", "2.0", "4.0"):
    af = float(a); ends = []; ncap = 0; nrung = 0; nabn = 0; hits = []; endE = []; endch = []
    for s in sorted(recs):
        rungs = recs[s]["ladders"][a]
        nrung += len(rungs); ncap += sum("ITERATIONS REACHED LIMIT" in rg["msg"] for rg in rungs); nabn += sum("ABNORMAL" in rg["msg"] for rg in rungs)
        last = rungs[-1]; h = hit(last["E"], last["min_chord"], af); he = hitE(last["E"], af)
        endE.append((last["E"] - E600[af]) / E600[af]); endch.append(last["min_chord"]); ends.append((s, h, he))
        if h: hits.append(s)
    endE = np.array(endE); endch = np.array(endch)
    hs = [i for i, (s, h, he) in enumerate(ends) if h]; ms = [i for i, (s, h, he) in enumerate(ends) if not h]
    print(f"a={a}: rungs/ladder {len(recs[0]['ladders'][a])} ladder a-values {[round(x['a'],4) for x in recs[0]['ladders'][a]]}")
    print(f"   hits {len(hits)} {hits}; energy-only hits {sum(he for _,_,he in ends)}; rungs on cap {ncap}/{nrung}; abnormal-last-msg rungs {nabn}")
    print(f"   misses rel excess min {endE[ms].min():.2e} max {endE[ms].max():.2e}; miss chord min {endch[ms].min():.3f} max {endch[ms].max():.3f}")
    if hs: print(f"   hits rel excess {endE[hs]}; hit chords {endch[hs]}")
    print("   rung messages:", collections.Counter(rg["msg"][:40] for s in recs for rg in recs[s]["ladders"][a]))
# per-rung cap pattern a=4
print("\nrung-on-cap counts per rung index (a=4):")
for k in range(12):
    print(f"  rung {k+1} a={recs[0]['ladders']['4.0'][k]['a']:.3f}: cap {sum('ITERATIONS REACHED LIMIT' in recs[s]['ladders']['4.0'][k]['msg'] for s in recs)}/50, nfev median {np.median([recs[s]['ladders']['4.0'][k]['nfev'] for s in recs]):.0f}")
print("\nrung-on-cap counts per rung index (a=1):")
for k in range(4):
    print(f"  rung {k+1} a={recs[0]['ladders']['1.0'][k]['a']:.3f}: cap {sum('ITERATIONS REACHED LIMIT' in recs[s]['ladders']['1.0'][k]['msg'] for s in recs)}/50")
print("\nrung-on-cap counts per rung index (a=2):")
for k in range(8):
    print(f"  rung {k+1} a={recs[0]['ladders']['2.0'][k]['a']:.3f}: cap {sum('ITERATIONS REACHED LIMIT' in recs[s]['ladders']['2.0'][k]['msg'] for s in recs)}/50")
print("\na=4 hits: chord and rel excess along the ladder")
for s in sorted(recs):
    rungs = recs[s]["ladders"]["4.0"]
    if hit(rungs[-1]["E"], rungs[-1]["min_chord"], 4.0):
        print(f"  s={s}: " + " ".join(f"{rg['a']:.2f}:{rg['min_chord']:.3f}/{(rg['E']-E600[round(rg['a'],6)] if round(rg['a'],6) in E600 else float('nan')):.1e}" for rg in rungs))
        # where does chord first exceed 0.6?
        first = next(i for i, rg in enumerate(rungs) if rg["min_chord"] > 0.6)
        print(f"     first rung with chord>0.6: rung {first+1} (a={rungs[first]['a']:.3f}); chord at a=2.83: {rungs[9]['min_chord']:.3f}, at 3.36: {rungs[10]['min_chord']:.3f}, at 4: {rungs[11]['min_chord']:.4f}")
# is the ladder shared across targets? (same a0 state, same first rungs) -> check a=1 ladder rung results equal a=4 ladder first 4 rungs
same = all(recs[s]["ladders"]["1.0"][k]["E"] == recs[s]["ladders"]["4.0"][k]["E"] for s in recs for k in range(4))
print("\nfirst 4 rungs of a=1 and a=4 ladders bitwise identical:", same)
same2 = all(recs[s]["ladders"]["2.0"][k]["E"] == recs[s]["ladders"]["4.0"][k]["E"] for s in recs for k in range(8))
print("first 8 rungs of a=2 and a=4 ladders bitwise identical:", same2)
print("t_s: min %.0f median %.0f max %.0f sum %.0f h" % (min(recs[s]["t_s"] for s in recs), np.median([recs[s]["t_s"] for s in recs]), max(recs[s]["t_s"] for s in recs), sum(recs[s]["t_s"] for s in recs)/3600))

print("\n=== C gauss0.5 N=120 ===")
crec = [json.loads(l) for l in open(ROOT + "/C/records.jsonl")]
c05 = [r for r in crec if r["N"] == 120 and r["kernel"] == "gauss0.5"]
cex = np.array([(r["E"] - E600[0.5]) / E600[0.5] for r in c05]); cg = np.array([r["gmax"] for r in c05])
print(f"n {len(c05)}; rel excess min {cex.min():.2e} median {np.median(cex):.2e} max {cex.max():.2e}; energy hits {(cex<=1e-8).sum()}")
print("msgs:", collections.Counter(r["msg"] for r in c05), "nit:", collections.Counter(r["nit"] for r in c05))
print(f"gmax min {cg.min():.1e} median {np.median(cg):.1e} max {cg.max():.1e}")
c4 = [r for r in crec if r["N"] == 120 and r["kernel"] == "gauss4"]
print("C gauss4 hits:", sorted(r["start"] for r in c4 if abs(r["E"] - E600[4.0]) / E600[4.0] <= 1e-8))
print("F1s2/C ratio of median excess:", np.median(cex) / np.median(rel))
