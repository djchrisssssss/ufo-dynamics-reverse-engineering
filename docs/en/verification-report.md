# Data Provenance and Consistency Report

**DOI:** [10.5281/zenodo.19138270](https://doi.org/10.5281/zenodo.19138270)
**Report Date:** 2026-12-14
**Auditor:** Automated consistency checks and AI-assisted source review

---

## 1. Overview

[Appendix F](source-audit.md) reviews 75 numbered sources against draft 9ba7c35. [Appendix G](auxiliary-audit.md) reviews 49 auxiliary IDs against draft 7ad8f1c. [Appendix H](quantitative-audit.md) checks the quantitative records from draft bf93f40. The following counts refer to 45 statistical records after revision. One record can rely on several sources.

This report documents data provenance, source quality, reproducibility checks, and known limitations for quantitative claims in the UAP Physics Assessment. A source being located does not by itself validate the physical claim made from it.

### Summary Statistics

| Metric | Value |
|--------|-------|
| Total bibliography sources | 75 |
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
| Peer-reviewed articles | 44 | 58.7% | Strongest category for claims within the paper's tested scope |
| Government documents | 10 | 13.3% | Primary for institutional facts and official findings; not automatic validation of physics claims |
| Defense Intelligence Reference Documents | 12 | 16.0% | Commissioned technical analyses; not treated as peer review |
| Books / Monographs | 7 | 9.3% | Secondary or academic synthesis, assessed title by title |
| Preprints | 2 | 2.7% | Not peer-reviewed; used only with an explicit caveat |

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

*Last updated: 2026-12-14*
