# H1d3 disclosures

1. `evaluate.py` was smoke-tested once, in full, at 12:00:44 (summary.json birth time), 0.5 s before the freeze commit
   8711cd1; the output showed the V1 gate passing at α = 0.5 (excess 1.4e-13) and α = 8 (excess 5.9e-5 against an ε term of
   1.2e-4). For V1 rows, `UB_star` is the UB of the gate-deciding grid (smallest excess over its own ε-aware tolerance),
   not the minimum UB over grids.
2. **Correction of the registration wording (hostile review of the results, SF-1,
   `docs/designs/EXCITON_FLUID_VERIFIER_NOTES_H1d3_results.md`).** PREREG.md (line 1 and the "Why" paragraph), the 8711cd1
   commit message, item 1 above as first written, and CLAIM-132 as first written say "registered before any D3 record of
   H1d2 was evaluated" / "no D3 row was evaluated before the freeze". That is false as written: `evaluate.py` has no
   d = 1-only mode, so the smoke test of item 1 computed and printed every d = 3 row for the records then present — H1d2's
   α = 0.5 at (4, 24), (5, 30), (6, 36) (which would have read "UB < min(FCC,BCC)") and H1d's α = π, 2, 4, 8 (public since
   CLAIM-130). No other D3 record existed. The accurate statement is: the full evaluator was run once before the freeze on
   those records; the d = 3 criteria (verdict margin, gap definitions, normalisation, argmax rule) are byte-identical to
   H1d2's freeze 94a036b, so no d = 3 number could be affected by anything seen; the H1d3 change is confined to the d = 1
   gate, whose corrected tolerance is the a-priori buffer cost with a factor 2 (a factor 1 would also pass on every grid,
   per the review). The author's recollection is that only the V1 lines were read at the time; the filesystem can neither
   confirm nor refute that, and the claim is therefore not made. PREREG.md is left as frozen; this item supersedes its
   wording. Also, "~12:10" in PREREG.md line 1 postdates its own commit (12:00:44).
