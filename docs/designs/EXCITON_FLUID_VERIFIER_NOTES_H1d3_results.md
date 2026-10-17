# H1d2/H1d3 verifier notes: certificates, registered evaluation, timeline, claims (hostile referee, 2026-10-17)

Scope: `exploration/exciton/three_d/H1d2/` and `H1d3/` at 597351f (PREREG.md, evaluate.py, DEVIATIONS.md, RESULTS.md,
summary.json, evaluate_output.txt, H1d2/records/*.json, H1d2/logs/, H1d2/dev/), the frozen method `H1d/dual.py` (4e596f0),
LEDGER.md CLAIM-131 (line 960) and CLAIM-132 (line 961), `paper/exciton_fluid_gated_V_h1d3.tex`, the version-5 lines of
`paper/exciton_fluid_gated_V.tex` (33, 235, 315–319, 353–354), `exploration/exciton/python/companion5_h1d3.py` and
`paper/figs_companion5/fig_h1d3.png`, and the git history 94a036b..597351f. Nothing in the repository was edited except this
file; nothing under `F1s/` or `F1s2/` was touched. Scratch scripts are in the session scratchpad under `h1d3rev/`:
`reverify2.py` (independent certificate check, does not import dual.py; `results.jsonl`), `lattices2.py` (lattice energies,
gaps, gate arithmetic, ε-cost bounds; `lattices2_out.txt`), `eps0_lp.py` (own LP with and without the ε buffer;
`eps0_out.txt`), `evalrun2/`, `evalrun3/` (the two frozen evaluators rerun from scratch copies with only the record paths
changed).

**Verdict: no BLOCKING item on the certified result.** All 52 H1d2 certificates were reproduced independently at 256 bits
(the true UB lies inside every record's ball and below every upper end the evaluator used); min μ > 0 holds at every point of
every grid; E_FCC, E_BCC, E_Z, E_Siegel and all gaps in summary.json are reproduced; both frozen evaluators regenerate their
committed outputs byte for byte; the frozen code precedes the first record; the gate change in H1d3 is confined to d = 1 and
cannot have affected any d = 3 verdict. But two statements that the deposit rests on are wrong as written and must be fixed
before deposit: (SF-1) "registered before any D3 record was evaluated" / "no D3 row was evaluated before the freeze" is
contradicted by the filesystem (the full H1d3 evaluator, D3 loop included, ran at 12:00:44.155, half a second before the
freeze commit, with three α = 0.5 records present); (SF-2) the explanation that the small-α gaps are "limited by the ε buffer"
is contradicted by a direct check (the ε-free LP moves the bound by 1e-13 … 2e-9, not by the a-priori 1e-5 … 3e-5), and the
sentence "the two-point bound then captures ≥ 99.06% of the lattice's gain" has the inequality the wrong way round. Several
rounding and wording defects follow.

## 1. Independent re-verification of all 52 H1d2 certificates

Method (`reverify2.py`, same construction as the H1d review's `reverify.py`, extended to d = 1 and to rational α):
- α is taken as the exact rational of the record's `alpha` string (Fraction("0.7") = 7/10 etc.), as `run_h1d2.py:25,33`
  does (`Fraction(al)`; `arb(fa.numerator)/fa.denominator` is a rigorous ball around the rational). `pi` is `arb.pi()`.
- λ from `lambda_float_rounded` (Fractions, all ≥ 0), expanded to every y ∈ Z_m^d by y ↦ sorted(min(y_i, m − y_i)); orbit
  sizes recounted by brute force (match `orbit_sizes` in all 52 records); exact renormalisation to Σλ = 1 − s^{-d} asserted
  (|target/tot − 1| ≤ 2.0e-13).
- μ(x) = s^{-d} + Σ_y λ(y) Π_i cos(2π x_i y_i/m) at **every** x ∈ Z_m^d, 256-bit arb, three m×m cosine-matrix products on the
  full m^d tensor (no orbit kernel, no weights w_b).
- Γ(x) = Π θ(x_i) − [x = 0], θ(a) = Σ_{|n| ≤ 400, n ≡ a} e^{-α n²/s²} plus a tail ball (< 1e-100).
- UB = Γ(0) + Σ_{x≠0} μ(x) Γ(x), summed over the full grid.

Columns: my 256-bit upper end; the record's `UB_upper` (upper end of the 53-bit certify() ball); the value the evaluator
actually uses (`ball_upper`: the printed `UB_ball` mid plus printed radius); record upper − my upper (always ≥ 0: the
record's upper end is a valid, slightly conservative upper bound); agreement; min μ over all points; number of points with μ
not provably > 0 (always 0).

| record | my UB upper (256-bit) | record UB_upper | evaluator's upper | rec − mine | mine ≤ both | min μ (all x) | μ ≤ 0 points | sizes |
|---|---|---|---|---|---|---|---|---|
| V1_a0.5_s2_m8 | 1.50662828804548277 | 1.50662828804550464 | 1.506628288045541 | 2.2e-14 | yes | 1.0000000e-8 | 0 | ok |
| V1_a0.5_s4_m32 | 1.50662828804323944 | 1.50662828804326554 | 1.506628288043265 | 2.6e-14 | yes | 1.0000000e-8 | 0 | ok |
| V1_a0.5_s8_m128 | 1.50662828804306004 | 1.50662828804312121 | 1.506628288043122 | 6.1e-14 | yes | 9.9999888e-9 | 0 | ok |
| V1_a8_s2_m8 | 0.000670927939630970 | 0.000670927939640169 | 0.0006709279396402 | 9.2e-15 | yes | 1.0000000e-8 | 0 | ok |
| V1_a8_s4_m32 | 0.000670940204566862 | 0.000670940204576462 | 0.0006709402046425 | 9.6e-15 | yes | 1.0000000e-8 | 0 | ok |
| V1_a8_s8_m128 | 0.000670964984092635 | 0.000670964984105530 | 0.0006709649841194 | 1.3e-14 | yes | 9.9999985e-9 | 0 | ok |
| D3_a0.5_s4_m24 | 14.7496099485351537 | 14.7496099485369463 | 14.74960994853695 | 1.8e-12 | yes | 9.9999860e-9 | 0 | ok |
| D3_a0.5_s5_m30 | 14.7496099480786680 | 14.7496099480820622 | 14.74960994808592 | 3.4e-12 | yes | 9.9995857e-9 | 0 | ok |
| D3_a0.5_s6_m36 | 14.7496099479201299 | 14.7496099479259115 | 14.74960994792757 | 5.8e-12 | yes | 9.9979866e-9 | 0 | ok |
| D3_a0.5_s5_m40 | 14.7496099474490390 | 14.7496099474520932 | 14.74960994745684 | 3.1e-12 | yes | 9.9999813e-9 | 0 | ok |
| D3_a0.5_s6_m48 | 14.7496099473707081 | 14.7496099473784827 | 14.7496099474416 | 7.8e-12 | yes | 9.9998910e-9 | 0 | ok |
| D3_a0.7_s4_m24 | 8.50775189266520975 | 8.50775189266630250 | 8.50775189266631 | 1.1e-12 | yes | 9.9999936e-9 | 0 | ok |
| D3_a0.7_s5_m30 | 8.50775167567575636 | 8.50775167567781487 | 8.50775167568726 | 2.1e-12 | yes | 9.9999611e-9 | 0 | ok |
| D3_a0.7_s5_m40 | 8.50775139575888752 | 8.50775139576103889 | 8.50775139576548 | 2.2e-12 | yes | 9.9999917e-9 | 0 | ok |
| D3_a0.7_s6_m48 | 8.50775134710436150 | 8.50775134710939618 | 8.5077513471094 | 5.0e-12 | yes | 9.9998665e-9 | 0 | ok |
| D3_a1_s4_m24 | 4.56856926222900188 | 4.56856926222964166 | 4.568569262229937 | 6.4e-13 | yes | 9.9999893e-9 | 0 | ok |
| D3_a1_s5_m30 | 4.56855312609021023 | 4.56855312609135567 | 4.56855312609146 | 1.1e-12 | yes | 9.9999800e-9 | 0 | ok |
| D3_a1_s6_m36 | 4.56854579594610343 | 4.56854579594804200 | 4.5685457959567 | 1.9e-12 | yes | 9.9999379e-9 | 0 | ok |
| D3_a1_s5_m40 | 4.56853478793108312 | 4.56853478793233414 | 4.56853478793234 | 1.3e-12 | yes | 9.9999605e-9 | 0 | ok |
| D3_a1_s6_m48 | 4.56853042125794540 | 4.56853042126080400 | 4.56853042126676 | 2.9e-12 | yes | 9.9999107e-9 | 0 | ok |
| D3_a1.2_s4_m24 | 3.23744304658528731 | 3.23744304658575377 | 3.237443046585754 | 4.7e-13 | yes | 9.9999817e-9 | 0 | ok |
| D3_a1.2_s5_m30 | 3.23736779835868759 | 3.23736779835949839 | 3.23736779836243 | 8.1e-13 | yes | 9.9999860e-9 | 0 | ok |
| D3_a1.2_s6_m36 | 3.23733192667772832 | 3.23733192667909186 | 3.23733192668412 | 1.4e-12 | yes | 9.9998983e-9 | 0 | ok |
| D3_a1.2_s5_m40 | 3.23728956473071292 | 3.23728956473157448 | 3.23728956473158 | 8.6e-13 | yes | 9.9999791e-9 | 0 | ok |
| D3_a1.2_s6_m48 | 3.23726763898380846 | 3.23726763898573422 | 3.23726763898574 | 1.9e-12 | yes | 9.9999267e-9 | 0 | ok |
| D3_a1.5_s4_m24 | 2.03952079215896659 | 2.03952079215929460 | 2.039520792159487 | 3.3e-13 | yes | 9.9999947e-9 | 0 | ok |
| D3_a1.5_s5_m30 | 2.03921573824678615 | 2.03921573824738234 | 2.03921573825405 | 6.0e-13 | yes | 9.9999846e-9 | 0 | ok |
| D3_a1.5_s6_m36 | 2.03906433153853053 | 2.03906433153953692 | 2.03906433154285 | 1.0e-12 | yes | 9.9998986e-9 | 0 | ok |
| D3_a1.5_s5_m40 | 2.03893720653034216 | 2.03893720653106758 | 2.03893720653107 | 7.3e-13 | yes | 9.9996597e-9 | 0 | ok |
| D3_a1.5_s6_m48 | 2.03884132770586431 | 2.03884132770741955 | 2.03884132771633 | 1.6e-12 | yes | 9.9999247e-9 | 0 | ok |
| D3_a2.5_s4_m24 | 0.522362128410080667 | 0.522362128410227888 | 0.522362128410228 | 1.5e-13 | yes | 9.9999044e-9 | 0 | ok |
| D3_a2.5_s5_m30 | 0.520901376393913199 | 0.520901376394171001 | 0.520901376394386 | 2.6e-13 | yes | 9.9999868e-9 | 0 | ok |
| D3_a2.5_s6_m36 | 0.520092130091401675 | 0.520092130091832416 | 0.520092130091833 | 4.3e-13 | yes | 9.9999613e-9 | 0 | ok |
| D3_a2.5_s5_m40 | 0.519919574064582038 | 0.519919574064878764 | 0.519919574065766 | 3.0e-13 | yes | 9.9999801e-9 | 0 | ok |
| D3_a2.5_s6_m48 | 0.519376374233231571 | 0.519376374233841642 | 0.519376374233842 | 6.1e-13 | yes | 9.9997621e-9 | 0 | ok |
| D3_a3.5_s4_m24 | 0.143520434527226402 | 0.143520434527316693 | 0.143520434527317 | 9.0e-14 | yes | 9.9999930e-9 | 0 | ok |
| D3_a3.5_s5_m30 | 0.142110942845876904 | 0.142110942846026794 | 0.142110942846277 | 1.5e-13 | yes | 9.9999903e-9 | 0 | ok |
| D3_a3.5_s6_m36 | 0.141243470389938369 | 0.141243470390183118 | 0.141243470390319 | 2.4e-13 | yes | 9.9999277e-9 | 0 | ok |
| D3_a3.5_s5_m40 | 0.141320994065868928 | 0.141320994066019168 | 0.141320994066287 | 1.5e-13 | yes | 9.9999502e-9 | 0 | ok |
| D3_a3.5_s6_m48 | 0.140714870488857838 | 0.140714870489170141 | 0.140714870489466 | 3.1e-13 | yes | 9.9999431e-9 | 0 | ok |
| D3_a5_s4_m24 | 0.0212561213994838056 | 0.0212561213995436926 | 0.0212561213995758 | 6.0e-14 | yes | 9.9999753e-9 | 0 | ok |
| D3_a5_s5_m30 | 0.0207030717546660718 | 0.0207030717547586653 | 0.020703071755425 | 9.3e-14 | yes | 9.9999878e-9 | 0 | ok |
| D3_a5_s6_m36 | 0.0203157962558934874 | 0.0203157962560394402 | 0.020315796256253 | 1.5e-13 | yes | 9.9999128e-9 | 0 | ok |
| D3_a5_s5_m40 | 0.0204447365282419976 | 0.0204447365283287920 | 0.020444736528329 | 8.7e-14 | yes | 9.9998029e-9 | 0 | ok |
| D3_a5_s6_m48 | 0.0201567645252185957 | 0.0201567645253870505 | 0.020156764525388 | 1.7e-13 | yes | 9.9999773e-9 | 0 | ok |
| D3_a5_s8_m48 | 0.0200471156238748382 | 0.0200471156242132825 | 0.020047115624465 | 3.4e-13 | yes | 9.9997689e-9 | 0 | ok |
| D3_a6_s4_m24 | 0.00600283266223468614 | 0.00600283266228684824 | 0.0060028326622869 | 5.2e-14 | yes | 9.9999946e-9 | 0 | ok |
| D3_a6_s5_m30 | 0.00577464810196148846 | 0.00577464810203776567 | 0.005774648102114 | 7.6e-14 | yes | 9.9999823e-9 | 0 | ok |
| D3_a6_s6_m36 | 0.00560040842083359135 | 0.00560040842095100959 | 0.005600408421284 | 1.2e-13 | yes | 9.9999544e-9 | 0 | ok |
| D3_a6_s5_m40 | 0.00567572916721203765 | 0.00567572916728315609 | 0.0056757291672832 | 7.1e-14 | yes | 9.9999566e-9 | 0 | ok |
| D3_a6_s6_m48 | 0.00554127230302512126 | 0.00554127230315859531 | 0.005541272303159 | 1.3e-13 | yes | 9.9999254e-9 | 0 | ok |
| D3_a6_s8_m48 | 0.00547895558065175300 | 0.00547895558091636946 | 0.005478955581613 | 2.6e-13 | yes | 9.9998043e-9 | 0 | ok |

Summary: in all 52 records the true UB (my 256-bit ball, radius ≤ 1e-28) lies below the record's 53-bit upper end by
9e-15 … 7.8e-12 absolute (≤ 4.8e-11 relative, D3_a6_s8_m48) and inside the record's printed ball; every μ is provably
positive; the smallest min μ over all points is 9.9979866e-9 (D3_a0.5_s6_m36), i.e. ≈ ε as expected after rounding and
renormalisation. The α = π, 2, 4, 8 records of H1d that H1d3 also reads were re-verified in the H1d review (all 29). The
float values `UB_float` agree with the certified values to ≤ 2e-11 relative. No disagreement.

Two notes on the certificate strings (not errors): (i) `evaluate.py` takes the upper end from the *printed* `UB_ball`
(mid rounded to 12–13 digits plus printed radius), which is ≥ the arb upper end `UB_upper`; the difference is 6e-11 at
D3_a0.5_s6_m48 (printed radius 4.16e-11 vs an arb radius of ≈ 1e-11) and ≤ 1e-12 elsewhere. It only makes the quoted UB*
and gaps more conservative (the gap at α = 0.5 would be 1.33e-9 with `UB_upper`). RESULTS.md:39 "All UB* are the upper ends
of certified arb balls" should say "of the printed certified balls (≥ the arb upper ends)". (ii) The "certified ball radius
4.2e-11" of RESULTS.md:42 is the printed radius, not the arb radius.

Independent lattice energies (`lattices2.py`, Jacobi theta in mpmath at 50 digits, FCC = 2^{-1/3}D₃ via (θ₃³+θ₄³)/2 − 1,
BCC = 2^{1/3}(Z³ ∪ Z³+½) via θ₃³+θ₂³ − 1, both checked against a direct triple sum at α = 2 to 17 digits):

| α | E_FCC | E_BCC | min | summary E_min − mine | E_Siegel | gap_siegel (mine) | summary |
|---|---|---|---|---|---|---|---|
| 0.5 | 14.74960995356282 | 14.74960994871203 | BCC | 3e-14 | 15.7496099457 | 1.27043e-9 | 1.27043e-9 |
| 0.7 | 8.507753807926759 | 8.507752096864474 | BCC | 4e-15 | 9.5077498971 | 7.49757e-7 | 7.49757e-7 |
| 1 | 4.568684591755118 | 4.568593756310884 | BCC | 4e-15 | 5.56832799683 | 6.33519e-5 | 6.33519e-5 |
| 1.2 | 3.237919391576731 | 3.237576800996192 | BCC | 2e-15 | 4.23597062702 | 3.09659e-4 | 3.09659e-4 |
| 1.5 | 2.041151023666489 | 2.040145406862383 | BCC | 3e-15 | 3.03101384726 | 1.3161e-3 | 1.3161e-3 |
| 2 | 1.017616895908993 | 1.015862816034718 | BCC | 2e-15 | 1.96870124322 | 4.42284e-3 | 4.42284e-3 |
| 2.5 | 0.5272829047442743 | 0.526007233294881 | BCC | 4e-18 | 1.40868793831 | 7.51218e-3 | 7.51218e-3 |
| π | 0.2315362661841479 | 0.2315362661841479 | equal (diff 0 at 50 digits) | 1e-16 | 1 | 9.43389e-3 | 9.43389e-3 |
| 3.5 | 0.1468328373324747 | 0.1473711346350217 | FCC | 3e-16 | 0.850399003319 | 8.69565e-3 | 8.69565e-3 |
| 4 | 0.07796767103070266 | 0.07889601370735761 | FCC | 6e-17 | 0.696040999604 | 7.34268e-3 | 7.34268e-3 |
| 5 | 0.02206475462214276 | 0.02293458140639366 | FCC | 6e-17 | 0.498046396877 | 4.2389e-3 | 4.2389e-3 |
| 6 | 0.006255097301653374 | 0.006759439337985247 | FCC | 4e-18 | 0.378876730908 | 2.08292e-3 | 2.08292e-3 |
| 8 | 0.0005032413015592802 | 0.0006026980498848334 | FCC | 1e-18 | 0.246087655402 | 3.75998e-4 | 3.75998e-4 |

E_Z(0.5) = 1.5066282880429055, E_Z(8) = 6.7092525583035e-4 (theta and direct series agree to 20 digits; the evaluator's
`nsum` values match). E_FCC = E_BCC at α = π is exact: at unit covolume Σ_L e^{-π|x|²} = Σ_{L*} e^{-π|y|²} by Poisson
summation and the unit-density BCC is the dual of the unit-density FCC. All 13 verdicts "UB* < E_min(1 − 1e-12)" are
reproduced; the smallest relative margin is 8.613e-11 (α = 0.5), i.e. 86× the 1e-12 margin (RESULTS.md:42 says "70×").

## 2. The registered evaluation

- `H1d2/evaluate.py`, `run_h1d2.py`, `launch.sh`, `PREREG.md` have a single commit, 94a036b (11:51:43); `H1d3/evaluate.py`
  and `H1d3/PREREG.md` have a single commit, 8711cd1 (12:00:44); `H1d/dual.py` has a single commit, 4e596f0. `git status`
  is clean for all three directories. The working-tree evaluators are the frozen ones.
- `diff H1d2/evaluate.py H1d3/evaluate.py`: the only changes are the record path (`REC`), the d = 1 gate (`sum_gamma`,
  the per-grid excess `u − E_Z(1 + 1e-6) − 2·1e-8·ΣΓ`, pass iff the smallest excess ≤ 0, `eps_term_rel`, `best_grid`),
  and the docstring. The d = 3 block (E_min via `lp_bound.theta_sum`, E_Siegel = (π/α)^{3/2}, UB* = min over certified
  grids of `ball_upper`, the 1e-12 verdict margin, the Siegel-normalised gap, the argmax) is byte-identical. The gate
  outcome affects d = 3 rows only through the "gated" note.
- The gate arithmetic is as registered. Σ_{x≠0}Γ(x) in d = 1 is computed as Σ_{x=1}^{m−1} Σ_j e^{-α(x+mj)²/s²}, which is
  the folded theta sum excluding the class of 0 (so Γ(0) is correctly excluded). My independent values
  (θ₃(e^{-α/s²}) − 1 − Γ(0)): α = 0.5: 4.0125856, 9.0265131, 19.053026; α = 8: 0.27134152, 1.5066283, 4.0132565 for
  (2,8), (4,32), (8,128). `2εΣΓ/E_Z` = 5.33e-8, 1.20e-7, 2.53e-7 (α = 0.5) and 8.09e-6, 4.49e-5, 1.196e-4 (α = 8); the
  summary's `eps_term_rel` 2.5292e-7 and 1.1963e-4 match. Every grid passes the H1d3 gate at both α (excesses 1.75e-12,
  2.39e-13, 1.44e-13 and 4.0002e-6, 2.2281e-5, 5.9214e-5), none is VOID. Under the H1d2 gate all three α = 8 grids fail,
  the α = 0.5 grids pass; the H1d2 outcome "FAIL at α = 8 → all D3 rows gated" is correct.
- At α = 8 the excess is *below* εΣΓ/E_Z on every grid (by 4.4e-8, 1.8e-7, 6.0e-7), so even a factor-1 gate would have
  passed; the factor 2 was not needed to pass and is not tuned to the data.
- Both evaluators rerun from scratch copies (only the record paths changed, `evalrun2/`, `evalrun3/`) reproduce
  `evaluate_output.txt` and `summary.json` byte for byte. H1d3's evaluator takes 4.2 s.
- Pinned Siegel-normalised intervals with the H1''' B values as printed in H1d/RESULTS.md (B rounded down; the
  full-precision B changes nothing at this resolution): α = 2: [0.442284%, 0.508436%]; π: [0.943389%, 1.082481%];
  4: [0.734268%, 0.843139%]; 8: [0.0375998%, 0.0441726%]. Ratios lower/upper 0.870, 0.872, 0.871, 0.851, so "within
  15%" holds. The π interval lies above the 2 and 4 intervals.
- The certified Siegel-normalised sequence over the 13 α is 1.27e-9, 7.50e-7, 6.34e-5, 3.10e-4, 1.32e-3, 4.42e-3, 7.51e-3,
  **9.43e-3**, 8.70e-3, 7.34e-3, 4.24e-3, 2.08e-3, 3.76e-4: strictly increasing to π, strictly decreasing after. "Unimodal
  on the grid" is literally true of these 13 numbers.

## 3. Timeline

Sources: `git log` (author = committer dates, no amend in the reflog), loose-object mtimes in `.git/objects` (sub-second),
file birth/modify times (`stat`), `logs/done.txt`.

| event | time (2026-10-17, +0200) |
|---|---|
| H1d2 code written: run_h1d2.py, launch.sh, evaluate.py 11:51:05.5–06.0; PREREG.md 11:51:06.3 | |
| **H1d2/summary.json born (evaluate.py run; no H1d2 record existed)** | 11:51:22.3 |
| dev/D3_a1.2_s4_m24.json written (α = 1.2, grid (4,24)) | 11:51:30.0 |
| commit 94a036b (freeze; object written 11:51:43.136) | 11:51:43 |
| launch.out born (= `launch.sh` start) | 11:51:43.188 |
| first records V1_a0.5_s2_m8, _s4_m32 | 11:51:45.7, 11:51:45.8 |
| V1 complete (6 records) | 11:51:51.96 |
| D3_a0.5 (4,24), (5,30) | 11:52:00, 11:52:58 |
| commit e1c5b99 (H1d2 DEVIATIONS item 1) | 12:00:00 |
| D3_a0.5 (6,36) | 12:00:27 |
| H1d3/evaluate.py, PREREG.md written | 12:00:38.3, 12:00:38.4 |
| **H1d3/summary.json born (full evaluate.py run)** | 12:00:44.155 |
| commit 8711cd1 (H1d3 freeze; object written 12:00:44.654) | 12:00:44 |
| commit 48ce9ca (H1d3 DEVIATIONS: smoke test) | 12:01:03 |
| D3_a0.5 (5,40) — fourth α = 0.5 record | 12:06:30 |
| … last record D3_a0.5_s6_m48; done.txt ALLDONE | 14:43:29 |
| H1d2 evaluation (evaluate_output.txt born 14:47:13; summary.json modified) | 14:47:15 |
| H1d3 evaluation (summary.json, evaluate_output.txt modified) | 14:47:19 |
| commit 521add3 (records, results, CLAIM-131/132) | 14:50:05 |
| fig_h1d3.png | 14:51:42 |
| commit 597351f (paper v5 draft) | 14:54:23 |

(a) **Frozen code precedes the first record.** The commit object of 94a036b was written at 11:51:43.136, `launch.sh`
started at 11:51:43.188 (52 ms later), the first record is at 11:51:45.66. The code files were last modified at 11:51:05–06
and equal the committed content. RESULTS.md:3 "launch.sh 2026-10-17 11:51:45 (2 s after the freeze commit)" gives the
first-record time as the launch time; the launch was at 11:51:43, in the same second as the commit and after its object.
The only record produced before the freeze is dev/D3_a1.2_s4_m24.json (11:51:30, committed in 94a036b); the registered run
regenerated it bit-identically (same λ, same certificate) at 12:36:51.

(b) **Disclosures precede the evaluation.** e1c5b99 (12:00:00) and 8711cd1 (12:00:44) precede the registered evaluations
(14:47:15 and 14:47:19) by 2 h 46 min, and all records were complete (ALLDONE 14:43:29) before either evaluator ran. H1d3 was
evaluated 4 s after H1d2, as RESULTS.md:5 says. summary.json of H1d2 was overwritten at 14:47:15; whether it was also
overwritten between 11:51:45 and 14:47 cannot be told from the filesystem (json.dump truncates in place).

(c) **Was any D3 record evaluated before 8711cd1?** Yes, in the literal sense, and the registration statements say the
opposite. H1d3/summary.json was *born* at 12:00:44.155, 0.5 s before the freeze commit object. `evaluate.py` has no d = 1-only
mode: `main()` writes summary.json only after the d = 3 loop, which loads `../H1d2/records/D3_a*` and `../H1d/records/D3*`,
computes every row and prints it. At that moment three D3 records of H1d2 existed (α = 0.5 at (4,24), (5,30), (6,36); their
min UB 14.7496099479276 is 5.3e-11 relative below E_min, so the printed row would have read "UB < min(FCC,BCC)"), plus the 22
H1d records at π, 2, 4, 8 whose rows were already public in CLAIM-130. So the statements "registered before any D3 record of
H1d2 was evaluated" (PREREG.md:1, 8711cd1 commit message, CLAIM-132, paper h1d3.tex:29–31, main tex:318–319) and "no D3 row
was evaluated before the freeze" (H1d3/DEVIATIONS.md:4) are false as written. The accurate statement is: the full evaluator
was run once before the freeze; it printed the d = 3 rows for α = 0.5 (three grids) and for H1d's four α; no other D3 record
existed. The same applies to H1d2: its evaluator was run at 11:51:22, before its own freeze, on no H1d2 records (only H1d's
rows), which H1d2/DEVIATIONS.md:3 ("the evaluator had not been run") contradicts.

**Honest fix or post-hoc tuning?** The evidence says honest fix, with one caveat about what the registration could and could
not protect:
- The gate change is confined to d = 1 (diff above). The d = 3 verdict criterion (UB* < E_min(1 − 1e-12)), the gap
  definitions, the normalisation and the argmax rule were frozen at 94a036b before any H1d2 record existed; H1d3 copies them
  unchanged. No d = 3 number can change under the new gate; only the "gated" note can.
- The corrected tolerance is the a-priori buffer cost with a factor 2 (DEVIATIONS item 1 computes it before the evaluation);
  as noted in §2 a factor 1 would also have passed on every α = 8 grid, so the factor is not fitted to the margins.
- The gate retains power: a broken LP or certificate (UB far above E_Z) would still fail it.
- What the records establish: the 13 certified upper bounds, the 13 verdicts and the gate outcome are determined by frozen
  code on records produced after the freeze; the only decision taken after seeing data was whether to re-register at all, and
  at 12:00 the data in hand were H1d's four α (public since 10:43), the α = 0.5 rows at three grids, and the dev values at
  α = 0.7, 1.2 (PREREG:18–20). What the records cannot establish: that the author did not read the printed α = 0.5 rows at
  12:00:44 (DEVIATIONS says only the V1 lines were looked at; the filesystem can neither confirm nor refute that). Since the
  α = 0.5 rows could not have changed any registered parameter of H1d3, this does not touch the result; it touches the
  wording of the registration claim, which must be corrected (SF-1).
- A related wording defect: H1d2/PREREG.md:16 calls the development "non-registered α only: 0.7, 1.2, 12", but 0.7 and 1.2
  are registered α (PREREG:26) and two of the four dev grids, (4,24) and (5,30), are registered grids. The dev gaps quoted in
  PREREG:18 are exactly the registered-grid results at those α (verified: 2.4e-8 and 5.0e-8 at α = 0.7; 4.1e-5 at 1.2). The
  values were disclosed, the label is wrong (SF-5).

## 4. Claims audit

Checked against summary.json, the records and §1–2. "Rounded down" means the direction a lower bound on the gap requires.

**H1d3/RESULTS.md**
- :1 header, :3–6 run facts: correct (52 of 53, α = 0.7 (6,36) HiGHS status 15 in `logs/D3_a0.7.log`; last record 14:43:29).
- :14–15 gate table: UB, E_Z, excesses and ε terms correct (α = 0.5: 1.4367e-13 vs 2.5292e-7; α = 8: 5.9214e-5 vs
  1.1963e-4). :17–18 "the LP is tight on that grid up to the buffer": the excess is 0.99 × εΣΓ/E_Z on all three α = 8 grids;
  correct.
- :24–36 table. E_min and UB* columns correct (UB* = evaluator's upper end). The statement :38–39 "rounded to three digits
  (down for the gap columns)" is **false for 15 entries**, which are rounded to nearest, i.e. *up*: absolute gap 7.50e-7 (true
  7.49755e-7), 7.25e-3 (7.2496e-3), 6.12e-3 (6.11797e-3), 4.54e-3 (4.53831e-3), 2.02e-3 (2.01764e-3); relative 1.39e-5
  (1.38631e-5), 9.55e-5 (9.54918e-5), 4.15e-3 (4.14845e-3), 4.17e-2 (4.16662e-2); Siegel-normalised 7.50e-7 (7.49757e-7),
  6.34e-5 (6.33519e-5), 3.10e-4 (3.09659e-4), 8.70e-3 (8.69565e-3), 4.24e-3 (4.2389e-3). Fix the numbers or the sentence
  (MINOR-1). The same entries appear in h1d3.tex:39–51, columns 6–7.
- :41–44 verdict: "UB* < min(E_FCC, E_BCC) at all 13 α" correct; "70× the margin" should be "86×"; "30× the certified ball
  radius 4.2e-11" is 30× the *printed* radius (see §1). :44 "**it is nowhere sharp for FCC/BCC on [0.5, 8]**" — the
  certificates are at 13 points; nothing here gives a modulus of continuity in α, so "on [0.5, 8]" overclaims an interval.
  Write "at the 13 grid points in [0.5, 8]" (the paper's bullet :315 says "on a 13-point grid", which is right; h1d3.tex:58
  "on this grid in [0.5, 8]" is acceptable). The reduction to the full CdCI Prop. 2.2 class rests on H1d's post-registration
  lemma, which is α-independent and was checked in the H1d review; the scope paragraph :67–68 states this correctly.
- :46–48 "rises steeply from 1.3e-9 … (six decades …)": 1.32e-3/1.27e-9 = 1.0e6, correct for the certified lower bound.
  :48 "(0.94%: the two-point bound then captures **≥ 99.06%** of the lattice's gain over a random lattice)": **wrong
  direction**. The certified gap is a lower bound on the true gap, so the fraction captured is **at most** 99.06%; with the
  pinned interval [0.943%, 1.082%] it lies in [98.92%, 99.06%]. Same error in h1d3.tex:60–61 ("still captures more than
  99%": not established; could be 98.92%) (SF-2b).
- :49–51 "The maximum sits at the Gaussian's self-dual point α = π …; the grid (2.5, π, 3.5) does not locate the maximum more
  finely": the hedge is there, but the sentence still asserts where "the maximum" sits. What is established: (i) the
  certified lower-bound profile has its maximum at π among the 13 points; (ii) among the four pinned α the true maximum is
  at π (π's interval lies above 2's and 4's); (iii) at 2.5 and 3.5 there is **no** lower bound on LP(α), so the true gap
  there is only known to be ≥ 0.751% and ≥ 0.870%, and could exceed π's ≤ 1.082%. So "the true profile peaks at π" is not
  shown; "the certified profile peaks at π, and π beats 2 and 4 rigorously" is. The unhedged versions in the keybox (main
  tex:235 "gap peaks at α = π"), the bullet (:316–317 "peaks at the self-dual point α = π") and CLAIM-132 ("unimodal with
  maximum 0.94% at alpha = pi") need the qualifier (SF-3). A second caveat belongs with "unimodal": the ladders differ
  across α — (8,48) was run at 2, 4, 5, 6, 8 but not at 2.5, 3.5, and failed at π — so the lower-bound profile compares
  different grid depths. (With (6,48) only, α = 4 gives 0.715% and α = 5 0.401%; the ordering around π is unchanged, so
  this does not alter the conclusion, but it should be said.)
- :52 pinned intervals "[0.44%, 0.51%]; π: [0.94%, 1.08%]; 4: [0.73%, 0.84%]; 8: [0.038%, 0.044%]": the true intervals are
  [0.4423, 0.5084], [0.9434, 1.0825], [0.7343, 0.8431], [0.03760, 0.04417]. The upper ends at π and 4 are rounded *down*
  (1.0825 → 1.08, 0.8431 → 0.84) and the lower end at 8 is rounded *up* (0.0376 → 0.038); as printed they are not enclosures.
  Write [0.44, 0.51]%, [0.94, 1.09]%, [0.73, 0.85]%, [0.037, 0.045]% (or give three digits). Same in CLAIM-132 and
  h1d3.tex:64–65 (MINOR-2). :53 "within 15% of the truth": ratios 0.870, 0.872, 0.871, 0.851, correct.
- :56–58 "At α ≤ 0.7 the UB is converged in the grid to 1e-11 (α = 0.5; five grids agree to 1.1e-9) and 5e-8 (0.7)": spread
  of the five α = 0.5 grids 1.095e-9, best two differ by 1.5e-11; α = 0.7 last step 4.9e-8; correct. **"the certified gaps
  there (1.3e-9, 7.5e-7) are limited by the ε buffer of the LP (μ ≥ 1e-8) rather than by the grid, so the true gaps at
  small α are likely larger than certified"**: not supported, and contradicted by a direct check. The a-priori buffer cost
  εΣ_{x≠0}Γ(x) at the best grids is 3.40e-5 (α = 0.5), 2.05e-5 (0.7), 1.20e-5 (1) absolute, i.e. 2.7e4×, 27× and 0.19× the
  certified gaps — if the buffer actually cost that much, the sentence would be right. But the buffer only costs what the
  active constraints weigh. I solved the same discrete LP with my own kernel (`eps0_lp.py`, HiGHS IPM, no dual.py) with
  ε = 1e-8 and ε = 0: at (5,30) the optimum moves by 1e-13 (α = 0.5), 2.3e-11 (0.7), 2.0e-9 (1); at (4,24) by 1.4e-11 (0.7)
  and 1.2e-9 (1) (my ε = 1e-8 values reproduce the records' `UB_float` to 1e-14). (At α = 0.5, (4,24), HiGHS returned
  status 15 for me, as it did for the authors at other grids.) So the ε buffer accounts for at most ~1e-13 … 1e-9 of the
  small-α gaps, not for their smallness; what limits the certified gap at α ≤ 0.7 is the discrete bound itself (the grid
  converges to a value 1e-9 … 1e-6 below E_min). Whether the true LP gap at α = 0.5 is larger is simply unknown (no lower
  bound B there). Delete the ε explanation; keep "nothing beyond strictly positive is claimed". The paper's h1d3.tex:66–67
  "the certified gap is limited by the ε buffer, not the grid" carries the same unsupported claim (SF-2a). This is a
  reviewer-level check (unregistered float LP), offered as evidence that the sentence cannot stand, not as a certificate.
- :62–63 prediction accounting: all three parts hold as stated. But the third part ("largest Siegel-normalised certified
  gap at α ∈ [2, 4]") carried little risk: at registration the values at 2, π, 4 (0.44%, 0.94%, 0.73%) and 8 (0.04%) were
  known from H1d (PREREG:20 lists them), and 2.5 and 3.5 lie inside [2, 4]; the prediction could only fail if 1.5, 5 or 6
  (or the small-α cases) exceeded 0.94%. "Held in full" is true; "with little risk, since three of the thirteen values and
  the bracket were known" should be added (MINOR-3). Same for H1d2/PREREG:40 and h1d3.tex:68.

**H1d2/RESULTS.md and DEVIATIONS.md**
- RESULTS:3 "launch.sh 2026-10-17 11:51:45 (2 s after the freeze commit 94a036b at 11:51:43)": the launch was 11:51:43.19
  (launch.out birth), the first record 11:51:45.7. Write "launch 11:51:43 (0.05 s after the commit object), first record
  11:51:45" (MINOR-4).
- RESULTS:16 "fails by exactly the ε-buffer cost … = 4.04e-6" and DEVIATIONS:6–7 "equal to ε·ΣΓ/E_Z to three digits": the
  excesses are 4.0002e-6, 2.2281e-5, 5.9214e-5 against 4.0443e-6, 2.2456e-5, 5.9817e-5 — agreement to **two** digits (1%),
  and the excess is below the cost on every grid. Same "to three digits" in h1d3.tex:32 (MINOR-5).
- DEVIATIONS:3 "(2026-10-17 ~12:05; … the evaluator had not been run)": the disclosure commit is 12:00:00, so "~12:05" is
  after the fact; and the evaluator had been run at 11:51:22 (no H1d2 records). H1d3/PREREG:1 "~12:10" likewise postdates
  its own commit 12:00:44 (MINOR-6).
- DEVIATIONS:10–11 "in d = 3 the ε cost is ≤ 2e-5 relative, far below the gaps": as an a-priori bound εΣΓ/E_min it is
  2.3e-6 … 2.5e-3 (α = 8, s = 8: 1.25e-6/5.03e-4), so "≤ 2e-5" is wrong for α ≥ 5; and at α = 0.5, 0.7 the bound is 2.7e4×
  and 27× the certified gap, so "far below the gaps" is wrong there. As the *actual* cost it is ~1e-13 … 1e-9 (above), which
  is far below the gaps but is not what the sentence computes. This sentence and RESULTS(H1d3):57 ("limited by the ε
  buffer") contradict each other; neither is right as written (SF-2a).
- DEVIATIONS:14–16 run completeness: correct (log shows the traceback for α = 0.7 (6,36)).

**CLAIM-131**: all numbers correct (52/53, 4.0e-6 vs 4.04e-6, gate could not pass by construction). OK.

**CLAIM-132**: "registered before any D3 record of H1d2 was evaluated" (SF-1); "unimodal with maximum 0.94% at alpha=pi"
(SF-3); pinned intervals (MINOR-2); "30x the certified ball radius" (printed radius; fine); "Prediction held in full"
(MINOR-3). Numbers otherwise correct.

**paper/exciton_fluid_gated_V_h1d3.tex**
- :28–31 "(the d = 3 records were partly written, none evaluated)" and "before any d = 3 row was evaluated" (SF-1).
- :32 "equal to the a-priori cost to three digits" (MINOR-5).
- :39–51 table: UB* column rounded up correctly; E_min to 14 digits (reference values, rounding immaterial); columns 6–7 share
  the nearest-rounded entries listed above (MINOR-1).
- :57–58 "nowhere sharp for FCC/BCC on this grid in [0.5, 8]": acceptable.
- :60–61 "still captures more than 99% of the lattice's gain" (SF-2b).
- :61–63 "The maximum sits at the self-dual point" (SF-3).
- :64–65 intervals (MINOR-2). :66–67 "limited by the ε buffer, not the grid" (SF-2a). :68 "held in full" (MINOR-3).
- Figure caption :12–16 and `companion5_h1d3.py`: panel (a) correct (errorbars span the pinned intervals; legend "interval at
  most 15% wide" correct). Panel (b): `which == "FCC = BCC"` (line 42) never matches because summary.json records "FCC" at
  π, so the π point is drawn as an FCC triangle only, while the caption says "(at α = π both, exactly)". Harmless; fix the
  test or the caption (MINOR-7).
- Main tex :235 keybox "nowhere sharp, gap peaks at α = π" (SF-3: "at 13 α; certified gap largest at α = π"); :317
  "vanishes towards both ends": at the large-α end the pinned gap does fall to [0.038%, 0.044%]; at the small-α end only the
  certified lower bound falls (to 1.3e-9) and the true gap is unbounded above — "vanishes" claims a property of the true
  profile that is not shown (SF-4); :318–319 "registered before any d = 3 row was evaluated" (SF-1); :353–354 commit table
  correct.

## 5. Literature (read in this session via alphaXiv full-text extraction)

- Cohn & de Courcy-Ireland, arXiv:1603.09684 **v6**, pp. 1–6, 20, 22–26, 28–29 were read.
  - p. 2: "When f(t) = e^{−αt²}, the expected energy equals (π/α)^{n/2} … We call this bound the expectation bound." This is
    the E_Siegel used here (density 1).
  - p. 4–5, Table 1.1 (α = π, ρ = 1), n = 3: "0.21736068 . . . | 0.22321782 . . . | 0.23153532 . . ." (their bound, LP bound,
    current record). p. 4: "the most striking aspect of the table is the seemingly matching lower and upper bounds when
    n = 1, 2, 8, or 24. For n = 1, Proposition 9.6 from [13] proves a sharp bound … When n = 2, 8, or 24, the agreement
    between the bounds is a special case of Conjecture 9.4 from [13]". For n = 3 the table shows a numerical gap at α = π;
    the paper makes no statement about sharpness at n = 3, at any α.
  - p. 3: "For fixed n and ρ, the Gaussian core model degenerates to the sphere packing problem as α → ∞". The only
    α-dependence discussed is asymptotic in n (the transitions at 4π/e and πe, Theorems 1.2–1.3, Prop. 8.2, Conj. 10.1).
    p. 28, §10: "Many problems remain open, most notably determining the true asymptotics for minimal energy and for the
    linear programming bound. We expect that both the upper and the lower bounds can be improved when α is large".
  - **Nothing in the pages read states whether the n = 3 LP bound is sharp at some α or how its gap varies with α at fixed
    n.** The literature-gate sentence in H1d2/PREREG.md:9–12 is accurate.
- Cohn & Kumar, J. AMS 2007 (math/0607446 **v2**), pp. 1–3, 6, 10, 21–25, 39–40, 43–45 were read.
  - Prop. 9.3 (p. 137) as quoted in the H1d review. Conjecture 9.4 (p. 138): n ∈ {2, 8, 24}. Prop. 9.6 (p. 141): n = 1,
    "we view its sharpness as an argument in favor of Conjecture 9.4". p. 138: "One consequence of this conjecture is that
    these lattices are universally optimal configurations in Euclidean space. That appears to be a rare property, which
    provably fails for lattices in dimensions 3, 5, 6, and 7. The unique optimal lattices in those dimensions are the A₃,
    D₅, E₆, and E₇ root lattices (see [Mar])." This is the one published statement that bears on d = 3: no single lattice is
    universally optimal in R³, so no single lattice can be LP-sharp at every α; it says nothing about sharpness at a given α.
  - p. 120 (sphere setting): "Even though the bound is usually not sharp, it is often quite close." No α-dependence statement.
- Conclusion: no published statement on the α-dependence of the d = 3 Gaussian LP bound or on its (non-)sharpness at a
  specific α was found in these two sources; the α = π numerical gap of Table 1.1 and the CK "fails in dimension 3" remark are
  the only relevant prior statements, and the paper already cites the former. The hedged wording of the literature gate
  stands. Not read: journal versions; any paper after 2018 on this point (the H1d review's searches found none).

## BLOCKING

None on the certified result.

## SHOULD-FIX

1. **"Registered before any D3 record was evaluated" is false as written** (H1d3/PREREG.md:1 and :4; H1d3/DEVIATIONS.md:3–5;
   CLAIM-132; h1d3.tex:29–31; main tex:318–319; the 8711cd1 commit message cannot be changed and should be glossed in
   DEVIATIONS). H1d3/summary.json was born at 12:00:44.155, before the freeze object (12:00:44.654); `evaluate.py` has no
   V1-only path and writes summary.json after the D3 loop, so the α = 0.5 rows (three records, min UB 14.7496099479276,
   verdict would read "UB < min(FCC,BCC)") and the H1d rows were computed and printed. Replace with: "the full evaluator was
   smoke-tested once at 12:00:44 on the records then present (6 V1; D3 α = 0.5 at (4,24), (5,30), (6,36); H1d's π, 2, 4, 8);
   its d = 3 rows were printed; the d = 3 criteria are unchanged from H1d2's freeze (94a036b), so they could not be affected".
   Also H1d2/DEVIATIONS.md:3 "the evaluator had not been run": H1d2/summary.json was born 11:51:22, 21 s before the H1d2
   freeze, from a run with no H1d2 records.
2. **ε-buffer explanation and the direction of "captures ≥ 99.06%".** (a) H1d3/RESULTS.md:56–58 and h1d3.tex:66–67 claim
   the small-α certified gaps are "limited by the ε buffer … rather than by the grid"; my ε = 0 solve of the same LP moves the
   bound by 1e-13 (α = 0.5), 2.3e-11 (0.7), 2.0e-9 (1) at (5,30) — the buffer is irrelevant to the size of those gaps. Delete
   the explanation (or re-run the LP with ε = 0 at one small-α grid and report it as unregistered); keep "nothing beyond
   strictly positive". Fix H1d2/DEVIATIONS.md:10–11 ("≤ 2e-5 relative, far below the gaps": the a-priori bound is up to
   2.5e-3 relative at α = 8 and exceeds the certified gap 2.7e4-fold at α = 0.5; say what is meant and give the right number).
   (b) RESULTS.md:48 "captures ≥ 99.06%" → "captures at most 99.06% (between 98.92% and 99.06%, from the pinned interval)";
   h1d3.tex:60–61 "still captures more than 99%" → "captures between 98.9% and 99.1%".
3. **"Peaks at α = π" needs its qualifier everywhere it appears** (main tex:235, :316–317; CLAIM-132; h1d3.tex:62;
   RESULTS.md:49). Established: the certified lower-bound profile is maximal at π among the 13 points, and among the four
   pinned α the true maximum is at π (interval [0.943, 1.082]% above [0.734, 0.843]% and [0.442, 0.508]%). Not established:
   that the true gap at 2.5 or 3.5 (certified ≥ 0.751%, ≥ 0.870%; no lower bound on LP there) is below π's. Suggested:
   "the certified gap is largest at α = π; where the gap is pinned (2, π, 4, 8) the maximum at π is rigorous; at 2.5 and 3.5
   the true gap is bounded only from below". Add the ladder caveat ((8,48) absent at 2.5, 3.5 and π).
4. **"vanishes towards both ends"** (main tex:317): true of the pinned gap at α = 8 ([0.038, 0.044]%), not shown at the small
   end (only the certified lower bound falls to 1.3e-9). Write "falls to 0.04% at α = 8 and, in its certified lower bound, to
   1e-9 at α = 0.5".
5. **Development overlapped the registered design.** H1d2/PREREG.md:16 "non-registered α only: 0.7, 1.2, 12" is wrong:
   0.7 and 1.2 are registered α, and (4,24), (5,30) are registered grids; the dev numbers in PREREG:18 are those registered
   results (the dev record dev/D3_a1.2_s4_m24.json is bit-identical to records/D3_a1.2_s4_m24.json). Disclose in
   H1d2/DEVIATIONS.md and in the paper's "Runs" paragraph: "two of the nine new α were run during development on two of the
   five registered grids; those four values were known and quoted in PREREG before the freeze".

## MINOR

1. Rounding of the gap columns (H1d3/RESULTS.md:24–36, h1d3.tex:39–51): 15 entries are rounded to nearest, not down, contrary
   to RESULTS.md:38–39; list in §4. Either round down (7.49e-7, 7.24e-3, 6.11e-3, 4.53e-3, 2.01e-3; 1.38e-5, 9.54e-5,
   4.14e-3, 4.16e-2; 7.49e-7, 6.33e-5, 3.09e-4, 8.69e-3, 4.23e-3) or change the sentence to "rounded to three digits".
2. Pinned intervals (RESULTS.md:52, CLAIM-132, h1d3.tex:64–65): [0.94, 1.09]%, [0.73, 0.85]%, [0.037, 0.045]% (upper ends
   up, lower ends down); [0.44, 0.51]% is fine. "falls to 0.04% at α = 8" (RESULTS:48, tex:61) is 0.0376% rounded up for a
   lower bound; write 0.038% or "≈ 0.04%".
3. Prediction accounting (RESULTS.md:62–63, tex:68, CLAIM-132): add that the α ∈ [2, 4] prediction was made with the values
   at 2, π, 4, 8 in hand (PREREG:20) and could only fail through 1.5, 5, 6 or the small-α cases.
4. H1d2/RESULTS.md:3: launch 11:51:43 (launch.out birth, 52 ms after the commit object), first record 11:51:45; not "launch
   11:51:45".
5. "to three digits" (H1d2/RESULTS.md:16 "exactly"; DEVIATIONS.md:6–7; h1d3.tex:32): two digits / 1%, and the excess is
   slightly *below* the a-priori cost on every grid (4.0002e-6 vs 4.0443e-6).
6. Times that postdate their own commits: H1d2/DEVIATIONS.md:3 "~12:05" (commit 12:00:00); H1d3/PREREG.md:1 "~12:10" (commit
   12:00:44). Give the commit times.
7. `companion5_h1d3.py:42`: the "FCC = BCC" test never matches (summary.json says "FCC" at π); panel (b) shows π as FCC
   only while the caption says "both". Also RESULTS.md:42 "70×" → "86×"; :39 "upper ends of certified arb balls" → "upper
   ends of the printed certified balls (≥ the arb upper ends; 6e-11 above it at α = 0.5 (6,48))".
8. H1d3/RESULTS.md:5 "Evaluated 2026-10-17 after H1d2's registered evaluation": true by 4 s (14:47:15 → 14:47:19); say so.

## What was checked and found correct

- All 52 certificates (§1); the H1d records at π, 2, 4, 8 were verified in the H1d review.
- α is passed as an exact rational (`Fraction(al)`) to certify(); the float LP uses `float(fa)`, which only affects the
  (uncertified) choice of λ.
- Both evaluators are the frozen versions and regenerate their committed outputs byte for byte.
- The H1d3 gate arithmetic, including the d = 1 theta sums excluding the class of 0, is as registered and reproduced
  independently; all grids pass; none VOID; a factor-1 gate would also pass.
- E_FCC, E_BCC, E_Z, E_Siegel, all gaps, all verdicts and the argmax reproduce; E_FCC(π) = E_BCC(π) exactly (Poisson).
- Frozen code precedes the first record; disclosures and the H1d3 freeze precede the registered evaluations by 2 h 46 min;
  all 53 registered runs are accounted for (52 records + 1 logged solver failure; ALLDONE at 14:43:29); the dev record is
  bit-identical to its registered rerun.
- The gate change is confined to d = 1 and cannot alter any d = 3 number.
- The 13-point sequence is unimodal with its maximum at π; the pinned intervals are within 15%; π's interval lies above 2's
  and 4's.
- The literature gate (nothing on α-dependence or sharpness at fixed n = 3 in CdCI v6 or CK 2007) holds as far as read.
