# Data Provenance and Consistency Report

**Version:** v2.3.0 ([10.5281/zenodo.25642803](https://doi.org/10.5281/zenodo.25642803))
**Series DOI (all versions):** [10.5281/zenodo.19138270](https://doi.org/10.5281/zenodo.19138270)
**Report Date:** 2026-12-26
**Auditor:** Automated consistency checks and AI-assisted source review

---

## 1. Overview

[Appendix F](source-audit.md) reviews 83 numbered sources. It covers the draft at 9ba7c35, seven sources added on 2026-12-22 and one added on 2026-12-26. [Appendix G](auxiliary-audit.md) reviews 49 auxiliary IDs against draft 7ad8f1c. [Appendix H](quantitative-audit.md) checks the quantitative records from draft bf93f40. The following counts refer to 45 statistical records after revision. One record can rely on several sources.

This report documents data provenance, source quality, reproducibility checks, and known limitations for quantitative claims in the UAP Physics Assessment. A source being located does not by itself validate the physical claim made from it.

### Summary Statistics

| Metric | Value |
|--------|-------|
| Total bibliography sources | 83 |
| Statistical records | 45 |
| Active / withdrawn | 40 / 5 |
| Active records with a source check on file | 40/40 |
| Recomputed values or tables in this revision | 29 |
| Reported values checked against sources only | 11 |
| Historical audit flags (2026-11-07) | 42/45 |
| Tracked URLs in source registry | 34 |
| Reachable (HTTP 2xx/3xx with content) during 2026-11-07 automated spot check | 19/34 |
| Restricted or missing (HTTP 401/403/404/410 or empty 202) during 2026-11-07 automated spot check | 15/34 |

---

## 2. Source Quality Breakdown

| Source Type | Count | Percentage | Appropriate Evidentiary Use |
|-------------|-------|-----------|-----------------------------|
| Peer-reviewed articles | 48 | 57.8% | Strongest category for claims within the paper's tested scope |
| Government documents | 10 | 12.0% | Primary for institutional facts and official findings; not automatic validation of physics claims |
| Defense Intelligence Reference Documents | 12 | 14.5% | Commissioned technical analyses; not treated as peer review |
| Books / Monographs | 7 | 8.4% | Secondary or academic synthesis, assessed title by title |
| Preprints | 6 | 7.2% | Not peer-reviewed; used only with an explicit caveat |

---

## 3. Verification Methodology

### Layer 1 — Source Identification

Each record identifies a citable source. Provenance category and claim support are evaluated separately: an official document is authoritative for what an agency reported, while a peer-reviewed experiment supports only the system and regime it actually tested.

### Layer 2 — What each field establishes

- `source_cross_checked` records a documented source check. The 40 active records exclude withdrawn comparisons s02-004, s02-008 and s02-012, the s03-004 ratio and the s04-013 annual production estimate. The November flags are historical.
- `source_support` records how well the source supports the specific claim in this review. A historical check alone leaves the result `not_assessed`.
- Of 25 records without a prior calculation, 22 were marked `not_checked` and three `not_applicable`. We could recalculate 14 from public inputs. For the other 11 we could check only the reported value. The corresponding `calculation_status` values are `recomputed` and `source_checked`. Separate scale checks do not recreate the original analyses. Of 15 earlier calculations, 12 had partial support. Their derivations now identify the additional assumptions and retain that rating.
- `verification_status` records the authors' evidence classification, separate from confidence. `withdrawn` excludes a record from active totals and retains the reason in `verification_note`.

| Supported | Partial | Unsupported | Not assessed |
|-----------|---------|-------------|--------------|
| 28 | 12 | 0 | 0 |

[Knuth et al., Figure 3B](https://www.mdpi.com/1099-4300/21/10/939) supports the reported model mode in `s02-001`. It supplies the inputs for `s02-013`, whose alternative times are the authors’ sensitivity scenarios. Both entries refer to the same reported descent. Neither provides an independent radar measurement.

### Layer 3 — Schema and cross-file checks

The [statistics schema](../../data/schemas/statistics-schema.json) allows an ISO calendar date, a year, or null for undated entries. Structured source links and access dates are format checked. The validator checks unique identifiers, agreement with section and filename, source and withdrawal status, both languages’ note inventories, and the tables in this report. Offline checks cannot establish whether a source actually supports a claim.

---

## 4. Per-Section Verification Summary

The confidence table includes historical records. For a withdrawn entry, confidence concerns the withdrawal decision.

| Section | Records | High | Moderate | Low |
|---------|---------|------|----------|-----|
| s02 | 13 | 11 | 0 | 2 |
| s03 | 4 | 2 | 2 | 0 |
| s04 | 16 | 13 | 2 | 1 |
| s06 | 12 | 10 | 2 | 0 |

### Section 2: Observable Characteristics

- USS Nimitz modal 5,370 g figure retained as a low-confidence scenario estimate derived from witness-reported inputs and a symmetric acceleration/deceleration model, not an official DoD measurement
- MICROSCOPE EP precision (10⁻¹⁵) verified via PRL publication (Touboul et al. 2022)
- Shuttle reentry temperature from NASA thermal protection system data

### Section 3: Propulsion Mechanisms

- For dimensionless speed 1, sampling fraction 0.1 and radius 100 m, [Pfenning and Ford](https://arxiv.org/pdf/gr-qc/9702026v3#page=9) give a thickness limit near 1.2 × 10⁻³³ m in Eq. (22). Substitution into Eq. (28) before rounding gives a signed bound near −9.5 × 10⁶² kg. Using 100 Planck lengths from Eq. (23) gives −6.9 × 10⁶² kg. Their gram value in Eq. (29) converts to −6.2 × 10⁶² kg. The coefficients agree only in scale.
- The former 10⁶⁸ Casimir-to-warp ratio is withdrawn; s03-004 is retained as "not defined"

### Section 4: Energy Sources

- Weinberg (1989), Eqs. (3.5)–(3.6) and the following paragraph, supply the cutoff example in s04-015 and the cancellation precision in s04-016. They use a historical upper bound.
- [LLNL’s shot record](https://lmf.llnl.gov/science/achieving-fusion-ignition) gives 8.6 MJ from 2.08 MJ in April 2025. The 4.13 target gain excludes the laser system’s electrical input.
- D–T specific energy uses the IAEA reaction energy and NIST isotope masses in Section 4. An independent mass difference gives about 17.5893 MeV per event.
- The hydrogen–oxygen denominator includes both reactants. The DOE fission estimate is heat. The cell example is energy per cell mass. These comparisons cannot predict net electrical performance.

### Section 6: Advanced Materials

- The ideal strength estimate E/10 is a theoretical scale, with moderate confidence. It does not specify a measured breaking stress.
- Bai et al. report about 80 GPa on a tube-wall area basis and 43 GPa engineering strength for centimetre-long bundles. Supplementary Table S7 specifies the packing correction. [Taylor et al.](https://doi.org/10.1016/j.carbon.2020.07.058) report 4.2 GPa for a specific solution-spun fibre. In a separate data example (s06-004), [Yu et al., Table 1 and text](https://utw10193.utweb.utexas.edu/Archive/RuoffsPDFs/85.pdf#page=2) supply the upper outer-wall stress of 63 GPa. We assume a wall density of 2,200 kg/m³. The result describes the hypothetical wall only.
- Individual structure-defined SWCNTs: 25–66 GPa (Takakura et al. 2019); the former "up to 85%" defect-reduction figure does not appear in that paper and was removed
- Graphene 130 GPa from Lee et al. (2008) in Science
- The former comparison between the QCD coupling and macroscopic material strength was removed because dimensionless, scale-dependent couplings are not tensile-strength multipliers

### Section 9 and Appendix E

The baseline was [draft 4ff3217](https://github.com/djchrisssssss/ufo-dynamics-reverse-engineering/tree/4ff3217). The revised [manuscript](full-text.md) contains 38 displayed equations in Section 9 and a decision rule in Appendix E. Numbers below refer to the revised PDF. The entries distinguish definitions, conditional derivations and open requirements. Sections 9.4 and 9.6 have no display equations. Their transport test fixes the emitter, receiver and comparison path before using a single receiver clock. A coordinate shift by itself supplies no arrival advantage.

**Scope of the exclusion.** For the global profile of Section 9.8, the DEC would imply a Minkowski embedding of the initial data by [Huang and Lee, Corollary 4](https://arxiv.org/pdf/1706.03732v3#page=2). This external theorem and the [Gauss relation](https://arxiv.org/pdf/gr-qc/0703035#page=35) restrict the spatial metric at the centre. The subsequent flat-slice and pure-lapse tests leave only flat spacetime. The same steps apply at each centre of the product profile with several centres. This inference requires the full spacetime DEC throughout a time interval. It gives no exclusion of all matched exteriors or of unrelated UAP explanations.

| Section | PDF equation | Derivation, check or limitation |
|---|---|---|
| 9.1 | 15 | Timelike normalization. Differentiation forces orthogonality of velocity and acceleration. |
| 9.1 | 16 | The instantaneous rest frame gives a nonnegative acceleration norm. A geodesic reads zero. |
| 9.2 | 17 | Expanding the spatial square fixes the cross-term sign. Check the inverse, determinant and unit normal. |
| 9.2 | 18 | The shift is minus speed times profile divided by light speed. Central motion follows the normal. |
| 9.2 | 19 | The radial profile equals one at the centre with zero slope. Its second derivative need not vanish. |
| 9.3 | 20 | Use the Einstein equation in SI and set the cosmological constant to zero for the model. |
| 9.3 | 21 | Use the negative Lie derivative convention for extrinsic curvature. Time derivatives are with respect to ct. |
| 9.3 | 22 | Check the Hamiltonian and momentum projections. The flux variable has energy-density units. |
| 9.3 | 23 | For a shift along x the longitudinal square cancels. Direct four-dimensional differentiation checks all flux components. |
| 9.3 | 24 | Negative density needs a transverse gradient and nonzero speed. The axis and centre give zero. |
| 9.3 | 25 | A central flux produces negative density under a sufficiently small boost of the right sign, even when the normal reads zero. |
| 9.5 | 26 | Check the five dimensionless combinations. The curvature scalar alone cannot bound observer-dependent tides. |
| 9.5 | 27 | An accelerating origin changes the numerator in flat space. Do not divide by zero proper acceleration. |
| 9.7 | 28 | The core conditions are targets. Bound each deviation using the profile at the core edge. |
| 9.7 | 29 | Projection of the lapse gradient gives normal proper acceleration. A fixed coordinate observer may differ. |
| 9.7 | 30 | Conservation of the required tensor follows from Bianchi. The five sectors lack a closed matter model. |
| 9.8 | 31 | The shape uses displacements in the exterior chart. Require positive axes. Any positive axis ratio is allowed. |
| 9.8 | 32 | Reduce the even taper to a quotient of hyperbolic cosines. The even form has no cusp at the centre, unlike a one-sided taper. |
| 9.8 | 33 | The lapse stays positive. Spatial eigenvalues interpolate between one and the eigenvalues of the identity plus h. |
| 9.8 | 34 | Transform the shift to the moving chart. The normal stays at the centre only with the cancelling velocity. |
| 9.8 | 35 | Contract the level-set normal with the inverse metric. Its positive squared norm selects timelike boundaries. |
| 9.8 | 36 | Taylor expansion fixes the profile and spatial metric Hessians without dividing by the central radius. |
| 9.8 | 37 | At zero central extrinsic curvature, six spatial components determine all six entries of symmetric h. Check full rank. |
| 9.8 | 38 | Compute the central tidal matrix in the moving frame. Normalization contributes the inverse lapse. |
| 9.8 | 39 | With flat slices any nonparallel shift amplitude and gradient give negative normal density. |
| 9.8 | 40 | Exponential falloff defeats the area factor in both ADM integrals. The rigidity implication uses an external theorem. |
| 9.8 | 41 | In the lapse-only case the spatial stresses remain. At zero density and flux the spacetime DEC forces them to vanish. |
| 9.9 | 42 | Use a parallel orthonormal frame. The commutator convention fixes the sign of relative acceleration. |
| 9.9 | 43 | Bound the linear response in an eigenbasis. Test a saturating direction and a blind direction. |
| 9.9 | 44 | Division by standard gravity gives a dimensionless upper bound. A null is compatible with that bound. |
| 9.9 | 45 | The flux rule assumes a stationary single loop and local laboratory time. |
| 9.9 | 46 | Differentiate the sinusoidal flux. Static fields and perpendicular field-to-normal orientations give zero. |
| 9.9 | 47 | A peak ratio needs a fixed window and calibrated positive threshold. The geometry supplies no applied waveform. |
| 9.10 | 48 | Contract the path tangent with the four-metric. Null and spacelike paths cannot carry a clock. |
| 9.10 | 49 | Pair the endpoints. Integrate the reference rate minus the interior rate with a specified transfer protocol. |
| 9.10 | 50 | Eliminate coordinate duration. The finite outer clock needs its own lapse and support. |
| 9.10 | 51 | Eliminate the central lapse between the clock and polar tide. Check the resulting gradient against direct curvature. |
| 9.10 | 52 | Transferring a duration between the two residual terms leaves the observation unchanged. They remain unidentified. |
| E | E1 | Reject only disjoint bounded intervals. Equality at the boundary is inconclusive. Random errors need a separate joint test. |

[Foundations](../../scripts/section9_foundations.py), [shell identities](../../scripts/section9_shell.py) and [observables](../../scripts/section9_probes.py) run with the symbolic suite. The [tensor check](../../scripts/section9_tensor.py) compares second-order differences of the four-metric at 50-digit precision with analytic spatial derivatives in the moving frame. The [tests](../../tests/test_section9_tensor.py) include step halving, zero curvature and off-axis projections. The [edition check](../../scripts/validate_section9.py) compares displayed math in order, inline expressions within each subsection and derived benchmarks. CI does not prove the external rigidity theorem, solve a matter evolution problem or establish that any event occurred.

The two synthetic examples have different parameters. For the translating shell in Section 9.8, the central null contraction is negative while the sampled wall density is positive. For the static model in Section 9.10, a finite clock offset implies a polar relative-acceleration gradient. Neither example contributes an empirical record to Appendix H.

The [several-centre check](../../scripts/section9_multicentre.py) compares its static curvature with the single-bubble tensor code, checks the profile and its derivatives at each centre, and tests the traced disc image under step refinement. The DEC statement for several centres reuses the external rigidity theorem. The images are static and uncalibrated.

The [shape trade-off check](../../scripts/section9_tradeoffs.py) recovers the published thin-wall constant and the exact finite-wall value for a sphere, and evaluates the spheroid and splitting numbers from closed forms, one-dimensional integrals and, for a disc moving edge-on, a one-dimensional finite-volume solution. The [arrangement ranking](../../scripts/section9_arrangements.py) solves the surface problem on a mesh and needs optional packages. It is not part of the automatic checks. The thrust rule and the choice of criteria are assumptions.

---

## 5. Government Document Verification

| Document | Publisher | URL Status | HTTP check date |
|----------|----------|------------|----------------|
| ODNI Preliminary Assessment (2021) | ODNI | HTTP 403 (bot-restricted) | 2026-11-07 |
| ODNI 2022 Annual Report | ODNI | HTTP 403 (bot-restricted) | 2026-11-07 |
| AARO Historical Record Vol I (2024) | DoD | HTTP 403 (bot-restricted) | 2026-11-07 |
| AARO/ORNL Metallic Specimen (2024) | AARO | HTTP 403 (bot-restricted) | 2026-11-07 |
| ICD 203 Analytic Standards | ODNI | HTTP 403 (bot-restricted; also served from archive.dni.gov) | 2026-11-07 |

---

## 6. DIRD Collection Verification

- The March 25, 2022 FOIA response identifies **37 records** (1,473 pages) with portions withheld under exemptions (b)(3) and (b)(6).
- [DIA’s 2018 letter](https://documents.theblackvault.com/documents/dia/dia-aatip-reports.pdf) lists 38 entries. Appendix C uses the file order in the public archive and numbers the additional entry 38. The letter uses a different order. The [March 2022 response](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/FOIA%2000159-2018.pdf) covers only 37 records.
- Collection mirrors checked on November 7, 2026:
  - The Black Vault directory: HTTP 200
  - The Black Vault ZIP archive: HTTP 200
  - FAS master list: HTTP 202 with an empty body (bot challenge; recorded as access-restricted)

---

## 7. Confidence Assessment Methodology

ICD 203 §D.6.e(2) distinguishes likelihood from confidence. The authors define the three confidence levels below and the manuscript’s verification tags.

| Level | Definition |
|-------|-----------|
| **High** | Established physics, extensive experimental verification, broad consensus |
| **Moderate** | Theoretically sound, partial experimental support, novel application |
| **Low** | Mathematically consistent but unverified, limited data, speculative extrapolation |

Verification status markers:
- **[VERIFIED]** — Experimentally confirmed and peer-reviewed or, for observational and policy facts, documented in an authoritative primary government record
- **[THEORETICAL]** — Mathematically consistent, not experimentally verified
- **[SPECULATIVE]** — Hypothetical extrapolation beyond established theory; no mathematical proof or experimental basis
- **[ASSESSED]** — Analytic judgment by the author drawn from the cited sources; not itself an experimental or peer-reviewed result

---

## 8. Known Limitations

1. **Automated HTTP checks are observational** — Valid official or DOI endpoints may return HTTP 403, 429, or transient errors to scripts. Required CI validates persisted registry data offline; live checks run separately.
2. **DIRD content verification** — Individual DIRD technical claims are not independently validated; DIRDs are commissioned analyses rather than peer-reviewed evidence.
3. **Metadata status is not empirical replication** — The historical denominator includes the withdrawn ratio. Current source-check coverage also provides no empirical confirmation.
4. **NIF scope** — We compare four named shots. The LLNL record was revisited on 2026-12-14.
5. **USS Nimitz acceleration** — Detailed radar tracks are not public; the quoted acceleration is a model result from reported inputs, not a calibrated measurement.
6. **Subscription sources** — Some DOI-linked papers require journal subscriptions for full access.
7. **Registry coverage** — The URL registry is a spot-check artifact, not a guarantee that every cited source remains browser-accessible from every region or network.

---

*Last updated: 2026-12-22*
