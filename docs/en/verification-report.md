# Data Provenance and Consistency Report

**DOI:** [10.5281/zenodo.19138270](https://doi.org/10.5281/zenodo.19138270)
**Report Date:** 2026-12-14
**Auditor:** Automated consistency checks and AI-assisted source review

---

## 1. Overview

[Appendix F](source-audit.md) assesses the 75 numbered references as cited in the earlier draft. The tables here count 45 numerical records after correction. Some use auxiliary sources. The two sets have different units and denominators.

This report documents data provenance, source quality, reproducibility checks, and known limitations for quantitative claims in the UAP Physics Assessment. A source being located does not by itself validate the physical claim made from it.

### Summary Statistics

| Metric | Value |
|--------|-------|
| Total bibliography sources | 75 |
| Statistical records | 45 |
| Active / withdrawn | 44 / 1 |
| Active records with a source check on file | 44/44 |
| Recomputed values or tables in this revision | 5 |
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

- `source_cross_checked` records a documented source check. The prior audit flagged 42 records. Checking the Knuth et al. citation for the two Nimitz entries brings the active count to 44. The retired `verified` field preserves the November flags only.
- `source_support` records how well the source supports the specific claim in this review. A historical check alone leaves the result `not_assessed`.
- `calculation_status` covers the Nimitz time sweep, ideal Casimir density, D–T specific energy and the December 2022 and April 2025 target gains. Five records are marked as recomputed. The remaining active records have no recalculation flag.
- `verification_status` records the authors' evidence classification, separate from confidence. `withdrawn` excludes a record from active totals and retains the reason in `verification_note`.

| Supported | Partial | Unsupported | Not assessed |
|-----------|---------|-------------|--------------|
| 16 | 3 | 0 | 25 |

[Knuth et al., Figure 3B](https://www.mdpi.com/1099-4300/21/10/939) supports the reported model mode in `s02-001`. It supplies the inputs for `s02-013`, whose alternative times are the authors’ sensitivity scenarios. Both entries refer to the same reported descent. Neither provides an independent radar measurement.

### Layer 3 — Schema and cross-file checks

The [statistics schema](../../data/schemas/statistics-schema.json) allows an ISO calendar date, a year, or null for undated entries. Structured source links and access dates are format checked. The validator checks unique identifiers, agreement with section and filename, source and withdrawal status, both languages’ note inventories, and the tables in this report. Offline checks cannot establish whether a source actually supports a claim.

---

## 4. Per-Section Verification Summary

The confidence table includes historical records. The high confidence for `s03-004` applies to the decision to withdraw the ratio.

| Section | Records | High | Moderate | Low |
|---------|---------|------|----------|-----|
| s02 | 13 | 8 | 3 | 2 |
| s03 | 4 | 2 | 2 | 0 |
| s04 | 16 | 13 | 2 | 1 |
| s06 | 12 | 11 | 1 | 0 |

### Section 2: Observable Characteristics

- USS Nimitz modal 5,370 g figure retained as a low-confidence scenario estimate derived from witness-reported inputs and a symmetric acceleration/deceleration model, not an official DoD measurement
- MICROSCOPE EP precision (10⁻¹⁵) verified via PRL publication (Touboul et al. 2022)
- Shuttle reentry temperature from NASA thermal protection system data

### Section 3: Propulsion Mechanisms

- Pfenning & Ford (1997) wall bound (~1.6 × 10⁻³³ m for v_b ~ c) is model-dependent; their 100 m example scales linearly with v_b
- The former 10⁶⁸ Casimir-to-warp ratio is withdrawn; s03-004 is retained as "not defined"

### Section 4: Energy Sources

- The discrepancy factor in `s04-016` depends on the cutoff convention. Its classification is theoretical with moderate confidence.
- [LLNL’s shot record](https://lmf.llnl.gov/science/achieving-fusion-ignition) gives 8.6 MJ from 2.08 MJ in April 2025. The 4.13 target gain excludes the laser system’s electrical input.
- D–T specific energy uses the IAEA reaction energy and NIST isotope masses in Section 4.
- Vacuum energy density is theoretical (QFT calculation with Planck-scale cutoff)

### Section 6: Advanced Materials

- The ideal strength estimate E/10 is a theoretical scale, with moderate confidence. It does not specify a measured breaking stress.
- Bai et al. report about 80 GPa on a tube-wall area basis and 43 GPa engineering strength for centimetre-long bundles. Supplementary Table S7 specifies the packing correction. [Taylor et al.](https://doi.org/10.1016/j.carbon.2020.07.058) report 4.2 GPa for a specific solution-spun fibre.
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

- **37 DIRDs** (1,473 pages) released by DIA under FOIA on March 25, 2022 (FOIA-00159-2018); marked UNCLASSIFIED//FOR OFFICIAL USE ONLY and withheld in part (e.g., author names) under exemptions (b)(3) and (b)(6)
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
