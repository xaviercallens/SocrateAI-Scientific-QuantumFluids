# External peer review of paper V (received 2026-10-17, written against version 3)

Provenance: supplied by the owner on 2026-10-17 ("record this peer review as docs"); author unknown to us; it reviews
**version 3** (DOI 10.5281/zenodo.23430070). Version 4 (DOI 10.5281/zenodo.23434109, same day) already adds the dual
certificates it asks for in recommendation 3. The text below is verbatim. The author response, with a fact-check of the
summary and a verdict on each item, follows it.

---

## Summary of the Paper

### 1. Core Premise and Problem Reframing

**Gated exciton fluids V** (Version 3) by Xavier Callens investigates three-dimensional point-configuration energy minimization for completely monotone interaction kernels, extending the 2D analyses of Papers I–IV. Specifically, the paper tests whether conceptual analogies from string theory—lifting to 8 or 24 dimensions, holography, projection, and T-duality—yield computational or analytical breakthroughs in 3D.

The paper opens by reframing the premise around known mathematical results:

* **Absence of Universal Optimality in 3D:** By Poisson summation, the face-centered cubic (FCC) and body-centered cubic (BCC) lattices are dual to one another, exchanging energy minimality at the self-dual Gaussian parameter $\alpha = \pi$ (where BCC wins for $\alpha < \pi$ and FCC wins for $\alpha > \pi$). Because Bernstein's theorem states that every completely monotone kernel is a positive mixture of Gaussians, no single 3D configuration can minimize all completely monotone potentials.
* **Actual Open Problems:** Rather than "solving the Cohn–Kumar conjecture in 3D" (which is false), the true open questions are: (Q1) the Gaussian-core conjecture (whether BCC and FCC are globally optimal among all periodic configurations away from $\alpha = \pi$, noting that a two-density Maxwell coexistence phase beats pure FCC/BCC by $\sim 4 \times 10^{-6}$ at $\alpha = \pi$), (Q2) crystallization for soft repulsions, and (Q3) ground states of mixed kernels whose Bernstein measure charges both sides of $\pi$.
* **Operationalizing the Analogies:** Borrowing from 8D/24D can therefore only mean adapting proof or algorithmic mechanisms (self-duality, radial Fourier interpolation, linear-programming bounds, or mode expansions), which the author tests via pre-registered computational experiments.

---

### 2. Theoretical Analogies Evaluated

* **T-Duality along the Bain Path (§3):** In 2D ($A_2$), 8D ($E_8$), and 24D ($\Lambda_{24}$), the universally optimal lattice is a self-dual fixed point of Poisson duality. In 3D, along the body-centered-tetragonal (Bain) deformation path $bct(t)$ connecting BCC ($t=1$) and FCC ($t=\sqrt{2}$), Poisson duality maps $t \leftrightarrow \sqrt{2}/t$ with an isodual fixed point at $t = 2^{1/4}$. Direct summation at $\alpha = \pi$ shows that this self-dual lattice is a local **maximum** ($E = 0.231925337063$) separating the two degenerate minima at BCC and FCC ($E = 0.231536266184$). Thus, T-duality symmetry breaks spontaneously in 3D, explaining *why* no universal optimum exists rather than pointing to one. Additionally, averaged holography over the Narain moduli space yields the Siegel mean energy $(\pi/\alpha)^{3/2} - 1$ rather than the ground state.
* **Holography and Fourier Interpolation (§4):** The Viazovska/Cohn–Kumar–Miller–Radchenko–Viazovska proofs in 8D and 24D reconstruct radial Schwartz functions from values and derivatives at $\sqrt{2n}$. The author poses an open question for specialists: whether a radial Fourier interpolation formula exists in $d=3$ using FCC norms as nodes for $f$ and BCC norms as nodes for $\hat{f}$, which could certify single-$\alpha$ linear-programming (LP) bounds even without universal optimality.

---

### 3. Pre-Registered Experimental Results

| Round / Version | Experiment | Target / Hypothesis | Key Outcome & Gate Verdict |
| --- | --- | --- | --- |
| **Round 1** | **A: Bravais Lattices** | Verify FCC/BCC optimality among general 3D Bravais lattices. | **Pass ($29/29$):** Always FCC or BCC; crossovers at $\alpha^* = \pi$ (to $3 \times 10^{-14}$) and Yukawa $k^* = 1.7179$. |
| **Round 1** | **B: Non-Bravais Cells** | Search $N \in \{2,4,8,12,16\}$ cells (9,860 restarts) for lower-energy structures. | **B1 Partial Fail / B2 Pass:** Nothing beats $\min(\text{FCC, BCC, HCP, A15})$ by $>10^{-8}$, but hit rates drop near crossovers. |
| **Round 1** | **C: $S^3$ Proved Control** | Reach the proved 600-cell optimum ($N=120$ on $S^3$) via L-BFGS-B from 50 starts. | **Fail:** Succeeds for soft/long-range kernels ($46\text{--}50/50$), but fails for stiffer Gaussians ($0/50$ at $a=1,2$; $6/50$ at $a=4$). |
| **Round 1** | **D: CM + CVT Mesh** | Test completely-monotone pre-relaxation before Lloyd CVT iterations ($N=216$). | **Fail at Equal Cost:** Beats CVT-20/40, but loses to cost-matched CVT-80 ($10/30$ wins) and degrades worst element. |
| **Round 1** | **L3: Fenris Walls** | Test wall-spacing confinement (G1) and sliding walls for defect reduction (G2). | **Fail:** RSA starts confine particles at $w \le 1$, but sliding walls reduce defects by $\ge 2$ in $0/6$ shapes. |
| **Round 1** | **L1: KK Mode Sum** | Benchmark Kaluza–Klein mode expansion vs. tail-corrected image sum. | **Pass (G1) / Partial (G2):** Adaptive mode sum is $4.1\text{--}6.7\times$ faster and avoids image-sum cancellation. |
| **Round 2** | **F1: $\alpha$-Homotopy** | Warm-start L-BFGS along a stiffness ladder ($a_0=0.25 \to 4$) to reach the 600-cell. | **Fail (Triggers Stop Rule):** $0, 0, 6/50$ success at $a=1,2,4$ vs. $50/50$ for equal-compute plain restarts at $a=4$. |
| **Round 2** | **T2: Gaussian Mixtures** | Search 2-Gaussian mixtures straddling $\alpha=\pi$ (5,100 restarts, $N \le 16$). | **Negative (Unreliable):** 0 structures below FCC/BCC/HCP; declared unreliable by F1's stop rule. |
| **Round 2** | **T1: Formal Self-Duality** | Find formally self-dual structures at $\alpha=\pi$ via a 40-Gaussian surrogate. | **Uninformative Fail:** 0 accepted; surrogate is ill-conditioned and cannot resolve a $10^{-3}$ perturbation of diamond. |
| **Round 2** | **H1: Two-Point LP** | Compute Cohn–Kumar LP lower bounds in $d=3$ using double-precision HiGHS. | **Halted at Sanity Gate H0:** Missed an unregistered $5 \times 10^{-9}$ admissibility tolerance in $d=1$ at $\alpha=\pi$. |
| **Version 2** | **$H1'$: Numerical LP** | Uncertified numerical reproduction of [5] at degree $K=40$ and extension to $\alpha=2,4,8$. | **Pass:** Reproduces published $d=1,2,3$ bounds at $\alpha=\pi$; finds numerical $d=3$ gaps of $0.48\%, 6.7\%, 21.6\%$ at $\alpha=2,4,8$. |
| **Version 3** | **$H1'' / H1'''$: Certified LP** | Rigorous 256-bit interior-point + interval-certified bounds (`arb`) at $K=40,50,60$. | **Fail at $K=40$ ($H1''$) / Pass at $K=50$ ($H1'''$):** Certifies $B = 0.2232178194$ at $\alpha=\pi$ and rigorous lower bounds at $\alpha=2,4,8$. |

---

## Peer Review

### 1. Overall Assessment

This manuscript is an unusual, refreshingly candid computational study that evaluates heuristic physics analogies against rigorous mathematical controls. Rather than overclaiming positive results from small-scale numerical exploration, the author uses pre-registration, explicit stop rules, and proved spherical baselines ($S^3$) to diagnose the failure modes of standard optimization and certification pipelines. While the paper does not advance the state of the art on the 3D Gaussian-core conjecture itself—and largely rediscovers known phenomenology from Cohn, Kumar, Schürmann, and de Courcy-Ireland [5, 6, 7]—its methodological transparency, detailed failure analysis (especially in F1, T1, and the $H1\text{--}H1'''$ progression), and rigorous interval certification in Version 3 make it a valuable technical report.

---

### 2. Major Strengths

* **Rigorous Positive Controls That Expose Optimization Illusions:** Testing the 3D search methodology against the proved 120-vertex 600-cell optimum on $S^3$ (Experiments C and F1) is the standout design choice of the paper. Demonstrating that $\alpha$-homotopy stalls at a high-index saddle point (74–83 negative Hessian eigenvalues) at $a_0 = 0.25$ due to floating-point exhaustion in a flat landscape—and subsequently gets trapped on a suboptimal branch while simple equal-compute restarts succeed $50/50$ at $a=4$—is an insightful, concrete warning for the structure-prediction community.
* **Exemplary Scientific Honesty and Self-Correction:** The enforcement of the pre-registered F1 stop rule to retroactively downgrade the negative findings of Experiments B, T1, and T2 to *"no counterexample found with an unreliable search"* is rare in computational physics. Similarly, the post-hoc diagnostic in T1 proving why the 40-Gaussian surrogate is mathematically ill-conditioned (failing to restore a $10^{-3}$ perturbation of diamond) and why the shell detector is discontinuous due to forbidden reflections is thorough and informative.
* **Progression to Rigorous Interval Certification (Version 3):** The evolution from double-precision LP failure (H1) to uncertified reproduction ($H1'$) to 256-bit arbitrary-precision interior-point optimization with dyadic-rational root isolation and `arb` interval enclosures ($H1'', H1'''$) is technically sound. Catching and disclosing the sub-ulp near-double root bug in the frozen certificate code (`rig2.py`/`rig3.py`) and verifying the bounds via an independent re-check (`recertify.py`) with a Gaussian lift ($\delta = 10^{-25}$) demonstrates high verification standards.
* **Clear Refutation of Naive String-Theory Analogies:** Computing the energy along the Bain path to show that the isodual bct lattice ($t = 2^{1/4}$) is a local *maximum* at $\alpha = \pi$ cleanly illustrates spontaneous T-duality breaking in 3D.

---

### 3. Weaknesses and Technical Critiques

#### A. Literature Integration Prior to Pre-Registration

* Several experiments were designed and executed before consulting foundational literature. Most notably, H1 was registered and run before discovering that Cohn and de Courcy-Ireland (2018) [5] had already computed and published the exact $d=3, \alpha=\pi$ two-point LP bound ($0.22321782...$).
* Similarly, the Bain path maximum at $t = 2^{1/4}$ and the role of formal duality in the 3D Gaussian core model closely mirror discussions already established in Cohn, Kumar, and Schürmann (2009) [7]. While the author acknowledges this candidly, a more thorough literature review upfront would have shifted compute effort toward genuinely unexplored regimes (such as three-point semidefinite bounds or coexistence cells).

#### B. Methodological Flaws in Specific Pre-Registered Designs

* **F1 Homotopy Stopping Criterion:** In F1, warm-starting a stiffness ladder from $a_0 = 0.25$ using standard double-precision relative-energy stopping criteria in L-BFGS is guaranteed to stall early because $e^{-0.25 d^2}$ varies weakly across $S^3$ relative to the mean energy $E \approx 4445$. Subtracting the constant/mean background energy or optimizing with a tight gradient-norm threshold in extended precision at $a_0$ would test the true mathematical homotopy path rather than a floating-point stall artifact.
* **T1 Surrogate Formulation:** Attempting to discover formally self-dual periodic structures by minimizing a smooth sum of 40 Gaussian residuals over $[0.94, 10.5]$ is essentially numerical Laplace inversion, which is notoriously exponentially ill-conditioned. Moreover, matching discrete shells with a hard cutoff floor ($10^{-8}$) creates step-function discontinuities whenever symmetry-forbidden reflections (as in diamond) are perturbed. Using a smoothed Wasserstein / Earth Mover's Distance or algebraic enumeration of space-group wyckoff positions (as in [7]) would avoid both pitfalls.
* **L3 Confounding Variables:** In Experiment L3, the defect concentration metric $R(w)$ only passes the registered threshold of $1.5$ at wall spacing $w = 0.75$ ($R = 1.80$), which the author notes is confounded by a change in the triangulation-site rule (including all wall nodes at $w \neq 0.5$). In G2, the wall-coordinate L-BFGS hit its 40-iteration cap in $25\text{--}30/30$ runs for two shapes, leaving the sliding-wall test under-converged.

#### C. Presentation and StructuralReadability

* **Chronological vs. Logical Structure:** Because the paper is written as an immutable lab log across Round 1, Round 2, Version 2, and Version 3, the reader must read through failed and superseded experiments (e.g., H1 in §5.4 and $H1'$ in §6) before reaching the working, certified method ($H1''/H1'''$ in §7). While this preserves the historical pre-registration trail, it makes the manuscript dense and repetitive.
* **Dense Telegraphic Prose and Formatting Artifacts:** Many sections read like compressed commit logs (e.g., listing git hashes, script names, and raw seed indices inline). Additionally, Figure 1 and Figure 2 have overlapping axis labels in the PDF rendering, and several tables (e.g., in §6) have misaligned or merged columns that impede readability.

---

### 4. Specific Actionable Recommendations for Revision

1. **Restructure the LP Sections (§5.4, §6, §7):** Present the certified 256-bit interior-point formulation ($H1'''$) as the primary exposition of the two-point LP bound in the main text, and condense the chronological progression (H1 $\to$ $H1'$ $\to$ $H1''$) into a single subsection or appendix table summarizing the numerical lessons learned.
2. **Test Gradient-Norm Stopping or Mean-Subtracted Energies in F1:** Add a brief supplementary check on $S^3$ at $a_0 = 0.25$ where the constant $N(N-1)/2$ background is subtracted (or gradient norm $\Vert{}\nabla E\Vert{} < 10^{-12}$ is enforced without relative-energy termination) to determine whether an accurately converged soft-kernel state *does* lie at the 600-cell, separating floating-point cancellation from landscape pathology.
3. **Add Dual Certificates or $\beta$-Optimization for $\alpha \in \{2, 4, 8\}$:** As noted in §7, the certified lower bounds at $K=50$ prove valid lower bounds, but proving that two-point LP bounds *cannot* close the gap at degree 49 requires a dual upper certificate and re-optimizing the scale parameter $\beta$ at $K=50$. Computing the dual objective would make the gap statement rigorous from both sides.
4. **Clean Up Typesetting and Figures:** Fix the overlapping text in the multi-panel figures (Pages 1 and 6) and reformat the tables in §5.1 and §6 so that parameters ($d, \alpha$), LP values, reference energies, and verdicts occupy clearly separated columns. Move raw git commit hashes and file paths into a dedicated Data & Code Availability table at the end of the paper.

---

# Author response (2026-10-17, written against version 4)

## Fact-check of the summary

- Numbers quoted (isodual maximum 0.231925337063; FCC = BCC 0.231536266184; 74/83 negative Hessian eigenvalues; E ≈ 4445;
  gaps 0.48/6.7/21.6%; B = 0.2232178194 at K = 50) match the paper.
- "an unregistered 5e-9 admissibility tolerance" (H1 row): the paper gives the tolerance as "fixed in code, not registered"
  with violations 2–5e-8 at the failing solutions; "5e-9" does not appear in the paper.
- "Cohn–Kumar conjecture in 3D (which is false)": the paper says no configuration is universally optimal in R^3 (FCC/BCC
  exchange at α = π); it does not call a Cohn–Kumar conjecture false (Cohn–Kumar conjecture universal optimality of E8 and
  the Leech lattice, not of a 3D lattice).
- Otherwise the summary is accurate, including the gate verdicts.

## Verdict on each item

**Overall assessment / "largely rediscovers known phenomenology from [5, 6, 7]".** Partly accepted. The FCC/BCC duality,
the coexistence at ρ = 1 and the α = π LP value are in CKS 2009 and CdCI 2018 and the paper cites them for exactly those
facts. Not accepted for the Bain-path result: we re-read CKS 2009 (arXiv:0911.2169 v2, full text, 2026-10-17): it treats the
D_n^+(α) and P_6(α) families (n = 5, 6, 7), formal duality and the 3D coexistence, and contains no body-centred-tetragonal /
Bain-path computation and no statement that a 3D isodual lattice is an energy maximum. The paper's claim is modest ("a direct
computation", "explains why no universal optimum exists"), and we keep it; if a reader knows a prior source for the bct
maximum at α = π we will cite it.

**Weakness A (literature before registration).** Accepted for H1 (the paper says so). Since H1' every registration has had a
literature gate first (H1', H1'', H1''', H1d: `DESIGN.md` / `PREREG.md` "literature gate" sections); version 5 states this rule
in the Process section.

**Weakness B, F1 stopping criterion → recommendation 2.** Accepted; this is the one item that changes a scientific reading.
Our own supplementary Hessian check already showed the a0 = 0.25 stop point is a saddle (83 negative eigenvalues, tangent
gradient 1.2e-5 ≫ gtol = 1e-10) reached because L-BFGS-B's relative-reduction test fires at the floating-point floor of
E ≈ 4445; what was never tested is whether a properly converged a0 state is the 600-cell. C reached the 600-cell 50/50 at
a = 0.5 with the same optimiser, so this is plausible, and if true the registered F1a failure — and the stop rule it
triggered, which downgraded B, T1 and T2 — rests on a numerical artifact. Registered as **F1s** (`three_d/F1s/PREREG.md`):
mean-subtracted energy (constant c_a = e^{-2a} I_1(2a)/a removed, gradient unchanged), long-double accumulation, ftol = 0,
same starts, same ladder; gates and prediction in the pre-registration. Outcome: see `F1s/RESULTS.md` and version 5.

**Weakness B, T1 surrogate.** Accepted as a diagnosis (the paper reaches the same one: ill-conditioned surrogate, discontinuous
shell detector). The proposed remedies (smoothed Wasserstein distance on the distance spectrum; Wyckoff-position enumeration)
are recorded as the design for any future T1'; not run now.

**Weakness B, L3 confounding.** Accepted; already disclosed in the paper (§L3, "caveat"). No change.

**Weakness C, structure.** Partly accepted. The chronological structure is deliberate: the registrations are immutable and the
paper is their record. Version 5 adds, at the head of the LP sections, a one-paragraph reader's guide with a five-row table
(H1 → H1' → H1'' → H1''' → H1d: what each did, what it showed, where the certified method is), and a Data & Code
Availability table at the end collecting commit hashes and paths, so the running text can drop most inline hashes.

**Weakness C, figures and tables.** Not reproduced: in our rendering (pdftoppm, 100–110 dpi, pages 1, 3, 6, 10) no axis labels
overlap and the §6 tables have separated columns (booktabs). The round-2 legends in panels (a) and (d) cover a few data
points; left as is. We suspect a text-extraction artifact on the reviewer's side.

**Recommendation 1.** See Weakness C (reader's guide + table; no re-ordering of the registered record).
**Recommendation 2.** Accepted → F1s.
**Recommendation 3 (dual certificates / β re-optimisation).** Already done, independently of this review, in version 4
(H1d, DOI 10.5281/zenodo.23434109): certified upper bounds on the LP optimum over *all* admissible functions (so β
re-optimisation is subsumed), 0.414/5.82/18.3% below min(FCC, BCC) at α = 2, 4, 8.
**Recommendation 4.** Data & Code Availability table: accepted (version 5). Figures/tables: not reproduced, see above.
