# Hostile referee notes: paper V, version 5 draft, whole document (2026-10-18)

Scope: `paper/exciton_fluid_gated_V.tex` + its five `\input` files (`_round2`, `_h1pp`, `_h1d`, `_h1d3`, `_f1s`; there is
no `_h1p.tex`, H1' is inline in the main file), the built `exciton_fluid_gated_V.pdf` (20 pages, working-tree build of
2026-10-18 00:00, newer than the committed binary 2747f9b), the H1d2/H1d3/F1s/F1s2 PREREG/RESULTS/DEVIATIONS/summary files,
`F1s3/dev/NOTES.md`, LEDGER rows CLAIM-131..134, the two prior reviews, `companion5_h1d3.py`, and the three cited papers
(CK07, CdCI16, Li22) read from arXiv for the literature items. F1s2's number reproduction is being reviewed separately
and was not redone; its paper text was checked for consistency only.

**Verdict: BLOCKING (2 items, both cheap: a typesetting cut in two tables and two round-1 sentences made false by F1s2
without a version-5 note), plus 7 should-fix and 9 minor.** Every headline number of version 5 reproduces from
`H1d3/summary.json`, `F1s/summary.json`, `F1s2/summary.json`, the RESULTS files and the records; the Gegenbauer identity
and the weight table are correct; the two CK07 quotations are verbatim; no undefined reference in the log.

## BLOCKING

- **B-1. Two tables are cut off in the PDF (overfull boxes of 465 pt and 356 pt).**
  - `exciton_fluid_gated_V.tex:242-250`, the "Reader's guide" keybox table (added in v5). Log:
    `Overfull \hbox (465.37006pt too wide) in paragraph at lines 238--251`. On p. 10 the third column is truncated
    mid-word in every row ("failed its d = 1 sanity gate (tolerance", "reproduces the published d = 1, 2, 3 v",
    "H1d2 gated by a mis-set d = 1 tolera") and the fourth column ("where", with the Sec. refs) is entirely outside the
    box. The tcolorbox clips it, so nothing hints to the reader that text is missing.
  - `exciton_fluid_gated_V.tex:366-380`, the data & code table. Log: `Overfull \hbox (356.12115pt too wide) in paragraph
    at lines 366--381`. On p. 19 the "results / review (commit)" column is missing altogether and the registration
    column is cut ("d668109; A1 83a3500, A2 968"). All v5 rows (H1d2, H1d3, F1s, F1s2) lose their results commit.
  - Correction: use `\begin{tabular}{@{}p{2.2cm}p{4.2cm}p{5.6cm}p{2.2cm}@{}}` (or `tabularx` with `X` columns) for both,
    `\footnotesize`, and shorten the "what it showed" cells; rebuild and check the log for `Overfull` before packing.
    (The 97 pt overfull at main lines 29-35 is the title's `\large` line; it is not clipped on p. 1 but should also be
    broken with an explicit `\\`.)

- **B-2. Round-1 sentences that F1s2 made false, with no version-5 note.** F1s2 (Sec. 10) finds that none of C's 50
  "hits" at a = 0.5 is the 600-cell. The paper says this in the abstract, in the C1 bracket at `V.tex:151-153`, and in the
  bullets, and `_f1s.tex:76-78` says "every earlier statement that C 'reached the 600-cell' for the soft Gaussian ... is an
  energy statement". But two kept sentences still assert the structural claim without a bracket:
  - `exciton_fluid_gated_V.tex:167-168` (failbox after Sec. C): "Where the optimum is proved and the kernel is long-ranged
    or soft, a plain local optimiser finds it; where the kernel is stiffer it is trapped." For "soft" (a = 0.5) this is
    now known to be false by chord; for "long-ranged" (Coulomb, log) it was never measured (the paper itself says so at
    `_f1s.tex:78-79`). Correction: "... a plain local optimiser reaches its energy to 1e-8 [version 5: at a = 0.5 not its
    geometry, F1s2, Sec. 10; Coulomb/log geometry not measured]; where the kernel is stiffer it is trapped."
  - `exciton_fluid_gated_V.tex:23-24` (front-figure caption (c)): "Fraction of 50 random starts that a local optimiser
    brings to the proved optimum on S^3 (600-cell, N = 120)". Correction: "brings to the energy of the proved optimum
    (energy criterion; version 5 shows the a = 0.5 energy-hits are not the 600-cell)". The figure panel's own title
    ("(c) local optimiser on S^3 (chordal gate 0.9)") can stay.

## SHOULD-FIX

- **SF-1. The "What was pre-registered" keybox is silent on version 5 and now makes a false process claim.**
  `exciton_fluid_gated_V.tex:108-122` lists Round 1, Round 2, Versions 2-4 with commits, then: "All gates, restart counts
  and thresholds were fixed before the runs, except that H1d's evaluator was tightened during the runs". Version 5
  contradicts this three times: H1d3's d = 1 gate was re-registered (8711cd1, 12:00) after H1d2's V1 records existed and
  had been looked at (H1d2/DEVIATIONS.md item 1, H1d3/PREREG.md line 1), F1s2 was registered on 12 F1s log lines
  (`_f1s.tex:61`), and F1s's analyser was fixed twice after the run. Correction: add "Version 5: H1d2 (`H1d2/PREREG.md`,
  `94a036b`), H1d3 (`H1d3/PREREG.md`, `8711cd1`, a re-read of H1d2's records with a d = 1 gate registered after those
  records existed), F1s (`F1s/PREREG.md`, `d4740dd`; analyser fixed after the run, `bd21574`, `3a79638`), F1s2
  (`F1s2/PREREG.md`, `f28e6fd`, registered on F1s's first 12 log lines)" and change the sentence to "... except that H1d's
  evaluator was tightened during the runs and H1d3's d = 1 gate was registered after H1d2's d = 1 records had been seen".

- **SF-2. Process section and reviews list stop at version 4.** `exciton_fluid_gated_V.tex:353` lists the reviews "round 1,
  round 2, F1, in version 2 H1', in version 3 H1''' ..., in version 4 H1d before and after the runs"; the v5 reviews
  (`..._H1d3_results.md`, `..._F1s_results.md`) are missing, and line 119 promises deviations "summarised in
  Sec. 12", where no v5 deviation appears. Correction: append "in version 5 H1d3 and F1s (results)" to the list and one
  sentence of v5 deviations (H1d2 tolerance error disclosed before evaluation; H1d3 smoke test before freeze; F1s analyser
  fixes and log lines read during the run; F1s2 log lines of 8 starts read before the evaluator, premise corrected).

- **SF-3. Gegenbauer weights compared at different degrees.** `_f1s.tex:62`: "where the weights above degree 7 are
  10^{-6} rather than 4e-10". Computed (`(k+1) I_{k+1}(2a)` normalised by k = 0): at a = 0.25, c_7/c_0 = 1.2e-8, c_8/c_0 =
  3.7e-10; at a = 0.5, c_7/c_0 = 1.4e-6, c_8/c_0 = 8.8e-8. So "4e-10" is k = 8 at 0.25 and "1e-6" is k = 7 at 0.5. Same
  slip in `F1s/RESULTS.md` ("1e-6 rather than 4e-10"). Correction: "where the weight of degree 8 is 9e-8 rather than
  4e-10 (degree 7: 1.4e-6 against 1.2e-8)".

- **SF-4. Relative margin compared with an absolute radius.** `_h1d3.tex:60-61`: "the smallest certified margin,
  8.6e-11 at alpha = 0.5, is thirty times the radius of the certified ball there". 8.6e-11 is the relative gap; the printed
  ball is `[14.7496099474 +/- 4.16e-11]` (absolute, `H1d2/records/D3_a0.5_s6_m48.json`), and 30x holds for the absolute
  gap 1.27e-9 (1.27e-9/4.16e-11 = 30.5). As written the ratio reads as 2x. Correction: "the smallest certified margin,
  1.3e-9 absolute (8.6e-11 relative) at alpha = 0.5, is thirty times the radius 4.2e-11 of the printed certified ball".

- **SF-5. F1s2 disclosures not in the paper and the DEVIATIONS file not cited.** `F1s2/DEVIATIONS.md` items 2-3 (log
  lines of 8 starts printed and read before the registered evaluator ran; PREREG's "~1e-14 relative" is 1.5e-12) are
  absent from `_f1s.tex:61-79`, which cites only `f28e6fd` and `d54b550`. The directory is in the data table, so the
  files are reachable, but the F1s paragraph discloses the equivalent F1s item (log lines read during the run) and the
  control should be held to the same standard. Correction: in the F1s2 heading, "(registered `f28e6fd` on those 12 log
  lines; analyser fix `d54b550` before any count was read; log lines of 8 of its own starts read before the evaluator ran,
  `F1s2/DEVIATIONS.md`)".

- **SF-6. Per-iteration descent rate quoted is the early-crawl rate, not the run's.** `_f1s.tex:30-31`: "falls from
  6.1e-9 to 5.8e-10 ... in 300 000 iterations at ~5e-14 per iteration". (6.1e-9 - 5.8e-10)/3e5 = 1.8e-14 per iteration
  on average; the review's 4.8e-14 is the median over the first 3 000 crawl iterations and the last 10 000 give 5.8e-15.
  Correction: "at 5e-14 per iteration at first, 6e-15 per iteration at the end, still descending". Same paragraph:
  "gradient 1e-8-1e-7, 100-1000 times gtol" at `_f1s.tex:22-23` is 1.5e-8-1.4e-7, i.e. 150-1400 x gtol; write "150-1400".

- **SF-7. Data-table rows for v5 cite the evaluation commits, not the post-review text.** `exciton_fluid_gated_V.tex:376-379`:
  H1d3 "521add3" is the evaluation commit, but `H1d3/RESULTS.md` was rewritten after the results review (SF-1..5 of that
  review); F1s and F1s2 give no results commit at all ("Sec. 10"), although `F1s/RESULTS.md` was rewritten in `2628584` and
  F1s2 evaluated in `e2ae01e`. Every other row gives results + review commits. Correction: H1d3 "521add3; review applied
  <commit>"; F1s "d7b4b2e; review + rewrite 2628584"; F1s2 "e2ae01e".

## MINOR

- **M-1.** Abstract is 905 words (`sed -n '/begin{abstract}/,/end{abstract}/p' | wc -w`), about a full page; Zenodo
  accepts it, a referee will not read it. Consider moving the version-by-version paragraphs into the Reader's guide and
  keeping a 250-word abstract.
- **M-2.** Version line (`V.tex:33`) names H1d3 and F1s but not H1d2 or F1s2; the abstract and bullets do. Add "and its
  control F1s2".
- **M-3.** `_h1d3.tex:20-21` "on the version-4 grids (five per alpha, plus (8,48) at alpha = 5, 6)": version 4 used six
  grids per alpha; H1d2 registered five of them. Write "on five of the six version-4 grids".
- **M-4.** `_h1d3.tex:68-69` "captures between 98.9% and 99.1%": `H1d3/RESULTS.md` says 98.92%-99.06% (my recomputation:
  98.918%-99.057%). Outward rounding is fine; "98.9% and 99.06%" avoids the appearance of a 0.1% resolution claim.
- **M-5.** `H1d3/summary.json` lists `which: FCC` at alpha = pi (tie broken by the code); the paper's "both" is right, but
  a reader diffing the table against the JSON will stumble. One footnote.
- **M-6.** The committed PDF (`2747f9b`) is older than the committed tex (`670a3c6`); the working-tree PDF is the one with
  the F1s2 text. Commit the rebuilt PDF with the deposit, after B-1.
- **M-7.** `_f1s.tex:19`: "7-10 rungs per ladder hit the registered 8 000-iteration cap": the a = 1 ladder has only 8
  rungs, so "7-10" is per ladder across the three targets; "(1 292 of the 1 800 rung optimisations, 7-10 per ladder)" is
  clearer and is what RESULTS says.
- **M-8.** `_f1s.tex:1` (comment) and the F1s2 paragraph cite `F1s2/moments_output.txt` implicitly ("Post hoc, the a0 = 0.5
  states are 6-designs"); name the file once in the text as the H1d3 section does for its review.
- **M-9.** The front figure sits above the title on p. 1 (design choice carried from v1); a referee may read it as a
  layout error. Not a v5 matter.

## Checks that passed (so the owner need not redo them)

1. **Cross-version numbers.** Every number listed in the brief agrees everywhere it appears: H1d3 0.94% / [0.94,1.09]% /
   0.04% (0.038%) at 8 / 13 alpha / 52 of 53 certificates (abstract, keybox, table, reading, bullets, CLAIM-132); H1d3
   table columns against `summary.json` to the printed digits (13 rows, `gap_rel`, `gap_siegel_norm`, `UB_star`, `E_min`);
   pinned intervals recomputed from H1ppp lower bounds: 2: [0.442, 0.508]%, pi: [0.943, 1.082]%, 4: [0.734, 0.843]%,
   8: [0.0376, 0.0442]% (paper rounds outward, correct); lower/upper ratio 0.85-0.87, so "within 15%" holds; pi's interval
   lies above the other three, so "rigorous maximum among the pinned four" holds; the profile is unimodal on the 13-point
   grid. F1s 0/150, 0/0/8, 0.8-1.8e-12, 256x (ulp 3.55e-15 vs 9.09e-13), 25x (3.2e-11/1.3e-12), 22/40/23 (two step sizes;
   summary.json prints 27/40/26 at h = 1e-4, disclosed), 7-10 rungs, median 47 000 iterations (46 770), gtol 0/150: all in
   `F1s/summary.json` and RESULTS. F1s2 0/50, 0/0/7, 3.2-5.2e-11, 0.45-0.49, 41/50: `F1s2/summary.json` and RESULTS (not
   re-derived from records, per the brief). Round-1/2 numbers now qualified: C1 50/50 at a = 0.5 energy-only (C/RESULTS.md
   lines 14, 74, 78: "2.3e-10 ... also not fully converged"), 46/50, 48/50, 6/50, F1 0/0/6, plain restarts 50/50 at a = 4,
   1 916/5 790, 38/140 (F1/RESULTS.md lines 11, 22, 41, 55-59). F1s3 numbers (3-5e-10, 20x, chord 0.45-0.46, sigma <= 0.03)
   match `F1s3/dev/NOTES.md`.
2. **Registered vs actual.** H1d3: design, gate, prediction and "not claimed" match PREREG; DEVIATIONS items 1-2 and
   H1d2 items 1-3 are all in `_h1d3.tex:25-38`. F1s: gates, prediction, reading (iii) and its correction, DEVIATIONS 1-5
   all in `_f1s.tex`; the post-hoc paragraphs are labelled "post-hoc, not registered". F1s2: gate/prediction/premise
   correction in the paper; DEVIATIONS 2-3 not (SF-5). No unlabelled post-hoc reading found beyond those.
3. **Logical consistency with kept text.** The round-2 F1 paragraph carries the v5 bracket (`_round2.tex:43-47`); the
   "floating-point resolution" sentence is qualified; the failbox at `_round2.tex:50-52` ("the soft kernel does not select
   the 600-cell") is consistent with v5. The only unqualified sentences are the two in B-2.
4. **Figure.** `fig_h1d3.pdf` regenerates from `H1d3/summary.json` by `companion5_h1d3.py` (hard-coded H1''' lower bounds
   match H1ppp to the printed digits); panel (a) is the Siegel-normalised certified gap (blue) with orange pinned intervals
   at 2, pi, 4, 8; panel (b) the relative gap with BCC squares, FCC triangles and both markers at pi. Caption matches.
5. **Literature.** Read from arXiv in this session: CK07 (math/0607446v2) p. 107 contains verbatim "Spherical k-designs
   automatically minimize energy for f(r) = (4 - r)^k, and because the set of such designs is closed under rotation and
   taking unions they exist in positive-dimensional families once the number of points is large enough." Section 7
   (p. 126): "although the 600-cell is not a spherical 12-design, all spherical harmonics of degrees from 13 to 19 do
   indeed sum to 0 over the 600-cell." The quotation in `_f1s.tex:51` and the 13-19 statement are therefore correct as
   cited. The CK07 text is not stored in the repository; the only in-repo record is the F1s review's transcription
   (`..._F1s_results.md` section 6, read via alphaXiv). Under the owner's rule the paper may keep the quotation, since it
   has now been checked twice against the source; recommend recording that check in F1s/RESULTS.md. CdCI16 (1603.09684v6):
   Prop. 2.2 is the energy LP bound as the H1d sections state; section 1 gives the expectation bound (pi/alpha)^{n/2} via
   Siegel; Table 1.1 has 0.08643481, 0.15959526, 0.22321782, record 0.23153532. Li (2206.09876v3, 6 Nov 2022, Rupert Li)
   is the discrete-reduction dual bound; the bibliography entry is correct.
6. **Gegenbauer identity.** e^{z cos t} = (2/z) sum_k (k+1) I_{k+1}(z) U_k(cos t): checked at z in {0.5, 1, 2, 8}, five
   angles each, agreement to 1e-15 (1e-12 at z = 8, t = 0.1). Weights c_k/c_0 at a = 0.25: 0.247, 0.0308, 2.56e-3,
   1.59e-4, 7.96e-6, 3.31e-7, 1.18e-8, 3.69e-10, 1.02e-11 (paper's table correct).
7. **Build.** No `undefined` or `multiply defined` in the log; 19 warnings are hyperref Unicode tokens plus the overfull
   boxes above; the 25 pt and 7 pt overfulls (h1pp table, h1d3 table) are not clipped.
8. **Commits.** All cited commits exist and touch the stated files (`git show --stat` for d4740dd, f28e6fd, 8711cd1,
   48ce9ca, 94a036b, e1c5b99, 521add3, bd21574, 3a79638, d54b550, d7b4b2e, 4e596f0). `F1s3/dev/NOTES.md` and all F1s2
   files are tracked; `F1s/logs/` is untracked (the paper cites `logs/run.log` indirectly through DEVIATIONS item 3 ---
   commit or ignore deliberately).

## Commands used

```
grep -n "\\input" paper/exciton_fluid_gated_V.tex
pdfinfo paper/exciton_fluid_gated_V.pdf | grep Pages                      # 20
grep -a -n "Warning\|Overfull\|Underfull\|undefined" paper/exciton_fluid_gated_V.log
#  Overfull \hbox (97.9pt) lines 29--35 (title); (465.4pt) lines 238--251 (reader's guide keybox);
#  (25.4pt) h1pp.tex 38--47; (7.1pt) h1d3.tex 41--57; (356.1pt) lines 366--381 (data table); no undefined refs
pdftoppm -r 70 -f 10 -l 10 -png ... ; -f 19 -l 19 ; -f 14 -l 14 ; -f 1 -l 1   # visual check: p10 and p19 tables clipped
pdftotext -layout paper/exciton_fluid_gated_V.pdf v5.txt; sed -n '/begin{abstract}/,/end{abstract}/p' V.tex | wc -w  # 905
.venv/bin/python: scipy iv/eval_chebyu check of the Gegenbauer identity and c_k/c_0 at a = 0.25, 0.5 (output above)
.venv/bin/python: pinned intervals from H1d3/summary.json + H1ppp B values (output above)
.venv/bin/python -c "json.load(open('H1d2/records/D3_a0.5_s6_m48.json'))"   # UB_ball [14.7496099474 +/- 4.16e-11]
git show --stat --format= <each cited commit>; git ls-files three_d/F1s3 three_d/F1s2; git status --short
alphaXiv answer_pdf_queries on math/0607446, 1603.09684, 2206.09876 (quotations and propositions transcribed above)
grep -n "50/50\|46/50\|48/50\|6/50\|chord\|not fully converged" three_d/C/RESULTS.md
grep -n "0/0/6\|1 916\|38/140\|12/40\|26/100" three_d/F1/RESULTS.md
```
