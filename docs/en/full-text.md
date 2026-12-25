# Reverse Engineering the Dynamics of UFO

*— A Physics-Based Assessment of Unidentified Aerial Phenomena*

---

## Authors

**Kris Lai**
- Email: k@aomilabs.com
- ORCID: [0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826)
- Affiliation: [Aomi Labs](https://aomilabs.com/)

**Andrei Tihoc**
- Email: a@aomilabs.com
- Affiliation: [Aomi Labs](https://aomilabs.com/)

**Version:** v2.3.1 · released 2026-12-26 · preprint, not peer reviewed \
**Version DOI:** [10.5281/zenodo.25643069](https://doi.org/10.5281/zenodo.25643069) \
**Series DOI (all versions):** [10.5281/zenodo.19138270](https://doi.org/10.5281/zenodo.19138270) \
**Original manuscript:** March 2026 \
**Classification:** UNCLASSIFIED — OPEN SOURCE ANALYSIS

---

## Abstract

What can public records establish about the reported motion of unidentified aerial phenomena (UAP)? We examine the Nimitz, Gimbal and GoFast cases, separating sensor records from estimates that depend on timing, geometry or weather. The data do not identify a propulsion mechanism. We then ask whether Alcubierre warp metrics, nuclear fusion, the dynamical Casimir effect or metamaterials could account for the reported flight characteristics known as the "Five Observables".

**Principal finding:** In our assessment, no reported UAP behavior examined here is directly excluded by a known conservation law or no-go theorem, and general relativity admits spacetime geometries with the unusual coordinate motion the reports describe. This is a statement of physical admissibility, not of occurrence or feasibility: public UAP data are generally too poorly calibrated to establish the extreme kinematics and absent signatures used as inputs, and no physically realizable, conserved, stable, and controllable source for the required stress-energy has been demonstrated. The remaining gap is of two kinds. Compact power, materials, and thermal management are engineering problems; realizing and controlling the source of a target metric is an open physics problem with no known route, not an engineering shortfall. GR already couples stress-energy to curvature, so the unresolved issue is how to realize and control the required source. None of the studies checked in Section 3.3 shows that a warp metric would isolate a craft from air or water, emit a characteristic terahertz or dynamical-Casimir signal, or make a craft's apparent shape change with speed in a fixed sequence. A missing signal constrains a model only if its predicted strength and the calibrated detection limits make the signal observable (Appendix E).

Section 9.8 compares what each reported shape would be good at, using thin-walled bubbles. At equal volume and wall thickness, a moderately flat disc moving edge-on and a cigar moving lengthwise cost less to move than a sphere, and the disc can also start to turn faster. Three bubbles favour a triangle unless they overlap strongly. Of the two thrust rules tried, a wide boomerang gains only when the thrust acts at the bubble centres. The control results and the ranking of arrangements rest on an assumed thrust rule. Every such shape needs an unusual source. The thin-walled class violates the weak energy condition, and in our separate smooth, asymptotically flat global families any geometry that is not flat violates the dominant energy condition somewhere. The comparison does not derive the reported shapes or determine what caused any report.

> This document is an independent scientific assessment. No classified information was used. Source access varies. [Appendix F](source-audit.md) covers the numbered bibliography. [Appendix G](auxiliary-audit.md) covers the auxiliary evidence. Sections 9.7–9.10 also draw on the authors’ own unpublished compilation of narrative accounts. Readers cannot check it, so it only suggests modelling questions and supports no factual claim.

<a id="cases"></a>

## Case comparison

Each row tests a separate interpretation. The three reports may have different causes.

| Case and public record | Inference and assumptions | Alternative to test | Evidence that could change the assessment |
|---|---|---|---|
| USS Nimitz (2004) · operator-reported descent, visual accounts and a later infrared clip | A rapid descent requires both reported endpoints to belong to one continuous track. [ref-018a] | Timing or track association error | Time-stamped track samples with uncertainties and an independent view of the same descent |
| Gimbal (2015) · short infrared clip | Inferring physical rotation requires a calibrated relation between image orientation and object attitude. The flight path also depends on an assumed range. [ref-018d] | Apparent rotation from the imaging system; a distant jet | Synchronized camera orientation, optical calibration, an independent range and another viewing angle |
| GoFast (2015) · infrared clip with range and viewing geometry | Reconstructing speed depends on observer motion and wind. [ref-045c] [ref-045e] | Parallax and wind drift | Local winds at the altitudes of the aircraft and the object, and independently measured positions over time |

---

## Methodology & Scope

This assessment examines the reported flight characteristics of unidentified aerial phenomena (UAP) through the lens of established physics. It evaluates whether known or theoretically plausible physical mechanisms could account for the observed behaviors documented in official reports.

Each claim is evaluated against the hierarchy of scientific evidence, annotated with the following verification markers:

- **[VERIFIED]** — Experimentally confirmed and peer-reviewed or, for observational and policy facts, documented in an authoritative primary government record
- **[THEORETICAL]** — Mathematically consistent within established frameworks, not yet experimentally verified
- **[SPECULATIVE]** — Hypothetical extrapolation beyond established theory; no mathematical proof or experimental basis
- **[ASSESSED]** — Analytic judgment by the authors drawn from the cited sources; not itself an experimental or peer-reviewed result

**Scope includes:**
- Systematic analysis of the "Five Observables" taxonomy and additional reported UAP characteristics
- Evaluation of candidate propulsion mechanisms grounded in general relativity (Alcubierre metric, traversable wormholes)
- Assessment of potential energy sources (nuclear fusion, vacuum energy)
- Analysis of electromagnetic signatures proposed for spacetime manipulation, and of what an explicit calculation would need to specify to predict them
- Review of advanced materials relevant to extreme-environment aerospace applications
- Identification of intelligence gaps and recommended research directions

**Scope excludes:**
- Origin hypotheses (extraterrestrial, interdimensional, adversarial technology, etc.)
- Witness credibility assessment or sociological analysis
- Classified sensor data or unreleased government analyses

**Evidence and scope.** We use agency records for what the agencies reported, and experiments for what was measured under their stated conditions. AARO describes the Defense Intelligence Reference Documents (DIRDs) as exploratory papers without thorough peer review. We use them to identify proposals and check their physical claims separately. Preprints are provisional. See the [verification report](verification-report.md).

**Case evidence cutoff.** March 2026. This limit applies to the case survey. Some scientific and documentary references are more recent.

**How to read the assessment.** Section 2.2 tests how timing affects the Nimitz estimate. Section 2.8 examines alternative explanations. Sections 3–7 test candidate mechanisms against physical constraints. Appendix E defines model-specific rejection criteria. Sections 9.7–9.10 form a separate exploratory extension. The literature selection is targeted and makes no claim to exhaustive systematic coverage.

> Citation Note: Labels in square brackets, such as `ref-058` and `KJ-3`, identify notes. They are not bibliography item numbers. The sources behind each label are listed in `references/per-section/` and `references/note-map.json` in the project repository.

---

## Confidence Level Definitions

Intelligence Community Directive (ICD) 203 §D.6.e(2) distinguishes confidence in the evidence from the likelihood of an event. We define our own three levels of confidence for this assessment.

| Level | Definition |
|-------|-----------|
| **High Confidence** | Based on well-established physics with extensive experimental verification, multiple independent confirmations, and broad scientific consensus. |
| **Moderate Confidence** | Based on theoretically sound frameworks with partial experimental support, or well-established physics applied in novel contexts where direct verification is pending. |
| **Low Confidence** | Based on mathematically consistent but experimentally unverified theories, limited observational data, or extrapolations from established physics into untested regimes. |

**Note:** High confidence is not a statement of certainty. Even high-confidence judgments carry inherent uncertainty. Confidence reflects the strength of the underlying evidence, not the probability of the phenomenon occurring.

**Estimative language.** The probability intervals follow ICD 203 §D.6.e(2)(a). Terms in the same row are equivalent here. The verification markers are our own. [ref-009]

| Term | Approximate Probability |
|------|------------------------|
| Almost certain | 95–99% |
| Very likely / Highly probable | 80–95% |
| Likely / Probable | 55–80% |
| Roughly even chance | 45–55% |
| Unlikely / Improbable | 20–45% |
| Very unlikely | 5–20% |
| Remote | 1–5% |

---

# KEY JUDGMENTS

**1.** We assess with **high confidence** that no reported UAP behavior examined here — extreme acceleration, hypersonic speed, transmedium travel, or the absence of expected signatures — is directly excluded by a known conservation law or no-go theorem, and that general relativity admits spacetime geometries with the unusual coordinate motion the reports describe. [KJ-1] We assess the reports as descriptions of apparent motion and missing signals, without assuming a cause. The judgment covers only the behaviors listed and does not extend to every conceivable maneuver. This judgment concerns physical admissibility, not occurrence or feasibility. The public UAP record is not sufficiently calibrated to establish that any object performed as reported; admissibility does not show that the required stress-energy is physically realizable (see Key Judgment 9); and none of the studies checked in Section 3.3 derives the reported absence of sonic, thermal or electromagnetic signatures. [ref-057c] All mechanism comparisons in this assessment are therefore conditional and model-dependent.

**2.** We assess with **high confidence** that the Alcubierre metric permits apparent superluminal motion while preserving local special relativity. [KJ-2] In standard GR, the nontrivial Natário-class configurations covered by the cited theorem violate the weak energy condition. Olum obtains this violation for superluminal travel as he defines it, assuming the generic condition. Some timelike observers then measure negative energy density. These conclusions depend on the respective hypotheses. [KJ-3]

**3.** We assess with **high confidence** that a chosen geodesic worldline has zero proper acceleration. This does **not** imply zero tidal loading across a finite vehicle, nor does it validate the Nimitz acceleration estimate, which rests on witness accounts. Habitability requires a specified dynamical metric and explicit bounds on geodesic deviation throughout the occupied volume. [KJ-4]

**4.** We assess with **high confidence** that deuterium–tritium fusion releases approximately 3.37 × 10¹⁴ J/kg of combined reactants and that selected NIF shots achieved target gain above one. Neither result establishes a viable power source for metric engineering. [KJ-5] The studies reviewed here do not demonstrate a compact mobile power system.

**5.** We assess with **high confidence** that the cited dynamical Casimir experiment demonstrates microwave photon production in a deliberately time-modulated superconducting boundary. We also assess with **high confidence** that this result does not, by itself, predict any electromagnetic spectrum for a hypothetical warp metric: none of the four quantum-field studies cited for this judgment establishes broadband, terahertz, or soft-X-ray emission from a subluminal warp configuration. [KJ-6]

**6.** We have **high confidence** that sufficiently strong radiofrequency fields can heat tissue and that low-frequency fields can induce electrical stimulation of nerves. We have **low confidence** in attributing specific reports to these mechanisms. The cited accounts do not establish individual exposure, dose or causation. [KJ-7]

**7.** We assess with **high confidence** that the layered magnesium–bismuth specimen tested for AARO by Oak Ridge National Laboratory (ORNL, Section 6.3) was manufactured on Earth. ORNL found its proposed use as a bismuth terahertz waveguide highly unlikely. AARO suggested historical uses in alloy research. The chain of custody and exact purpose remain unresolved. [KJ-8]

**8.** We assess with **high confidence** that the reviewed mechanisms provide no validated common explanation for the full set of reported traits. Cases can have different causes. A joint explanation requires evidence that the traits occurred together for the same object in the same time window. [KJ-9]

**9.** We assess with **high confidence** that scaling demonstrated devices and finding a physical source for a proposed metric are distinct problems. Power, materials and thermal management constrain any proposed vehicle. The feasibility of a specific design depends on its requirements. A metric also needs a consistent source and an account of formation, stability, coupling to matter and control. Advances in materials alone cannot establish that these conditions can be met. [KJ-10a]

**10.** We assess with **moderate confidence** that the most productive UAP research priority is calibrated, synchronized, multi-sensor collection with complete metadata and quantified uncertainties. Fusion, materials, quantum-field experiments, and analog gravity remain valuable independent research programs, but none is presently a validated proxy for UAP propulsion and no universal terahertz signature has been derived. [KJ-10c]

**11.** We assess with **high confidence** that general relativity already couples every form of stress-energy to curvature through the Einstein field equations, and that the unresolved problem is realizing, dynamically forming, and controlling the particular stress-energy tensor required by a target metric — including its magnitude, sign, anisotropy, gradients, conservation, and stability. This is a problem of source, configuration and control. [KJ-10b]

---

> **Footnotes to Key Judgments** (the labels are note IDs and do not follow the judgment numbers):
>
> [KJ-1] General relativity relates geometry to a locally conserved stress-energy tensor. A chosen geometry still needs a physical source. NASA's study (PDF pp. 15 and 31, printed pp. 13 and 29) documents calibration and metadata gaps. Video from a single camera cannot fix a speed without range and platform data. If known matter did move through ordinary air at about 10 km/s it should shine brightly, so a missing signal first calls the distance and speed estimates into question (Section 2.4). The assessment of the reported maneuvers is our synthesis. These sources do not establish that every maneuver is physically realizable. [ASSESSED]
>
> [KJ-2] Alcubierre, M. "The warp drive: hyper-fast travel within general relativity." *Class. Quantum Grav.* 11, L73 (1994). [THEORETICAL — valid GR solution, physical realizability unverified]
>
> [KJ-3] Santiago, J., Schuster, S. & Visser, M. "Generic warp drives violate the null energy condition." *Phys. Rev. D* 105, 064038 (2022). This is a proof for Natário-class warp drives (unit lapse, flat spatial slices), which include the Alcubierre, Natário, Lentz, and Fell–Heisenberg constructions. Olum, K.D. "Superluminal travel requires negative energies." *Phys. Rev. Lett.* 81, 3567 (1998) proves weak-energy-condition violation for superluminal travel under a generic condition. [THEORETICAL — mathematical proofs within GR under stated assumptions]
>
> [KJ-4] MICROSCOPE tested the weak equivalence principle at the 10⁻¹⁵ level, but zero proper acceleration applies to a specified geodesic worldline. Alcubierre shows it for the path at the centre of his bubble. Pfenning and Ford note that a ship of finite size would feel internal stresses. Finite-body tidal loading must be calculated from geodesic deviation. [VERIFIED principle; model-dependent application]
>
> [KJ-5] The D–T value of ~3.37 × 10¹⁴ J/kg follows from the energy per reaction and combined reactant mass (§4). LLNL reports target gain 4.13 for April 7, 2025. This ratio excludes the electrical input to the laser system. [Derived specific energy, measured target gain]
>
> [KJ-6] Wilson et al. demonstrated microwave DCE radiation in a deliberately modulated superconducting circuit. The experiment did not test a warp metric or derive a UAP, THz, or X-ray signature. Lähteenmäki et al. study a Josephson metamaterial and Schützhold studies refractive-index perturbations. Finazzi et al. treat a warp drive that becomes superluminal and state that no Hawking radiation forms if the bubble stays subluminal. None gives a spectrum for a subluminal warp metric. [VERIFIED experiment; no warp-metric spectrum follows from it]
>
> [KJ-7] Biological effects of sufficiently intense EM exposure are established, but DIRD #26 does not establish exposure or causation in individual UAP reports. ODNI's 2022 Annual Report on UAP reported no encounter confirmed to contribute directly to adverse health-related effects. [VERIFIED general effects; case attribution unverified]
>
> [KJ-8] AARO/ORNL Synopsis: "Analysis of a Metallic Specimen." ORNL assessed terrestrial manufacture with high confidence and a bismuth THz-waveguide function as highly unlikely; chain of custody and original purpose remain unresolved. [VERIFIED laboratory analysis]
>
> [KJ-9] Assessment of the cases in Section 2.2 through March 2026, subject to the assumptions of the cited works. [ASSESSED]
>
> [KJ-10a] ITER sets fusion performance targets. [Shalaev (2007)](https://doi.org/10.1038/nphoton.2006.49) reviews negative-index optical experiments and their losses. Neither establishes vehicle performance. Pfenning and Ford bound the wall thickness for a particular Alcubierre profile and sampling time. Santiago, Schuster and Visser establish null-energy-condition violation for nontrivial Natário-class flows under their hypotheses. These constraints depend on the model. The physical task is to realize and control the required source. [THEORETICAL and model-dependent]
>
> [KJ-10b] The Einstein field equations, G<sub>μν</sub> + Λg<sub>μν</sub> = (8πG/c⁴)T<sub>μν</sub>, already couple the full stress-energy tensor to spacetime curvature (Misner, Thorne & Wheeler 1973; Wald 1984). Whether a conserved, stable source matching a chosen target metric can be physically realized, dynamically formed, and controlled is not established (see Sections 3 and 9). [THEORETICAL — standard GR relation; source realizability unverified]
>
> [KJ-10c] AARO (2024, p. 38) describes incomplete or poor-quality observations. NASA’s 2023 study highlights calibration and metadata. Prioritizing synchronized observations is our assessment. [ASSESSED]

---

# DISCUSSION

---
## Section 1: Introduction and Historical Context

### 1.1 Background and Motivation

This work was inspired by ***Imminent: Inside the Pentagon's Hunt for UFOs*** (William Morrow, 2024) by **Luis Elizondo**. [ref-009a] We use this participant account to frame questions. The memoir is a personal narrative and does not verify physical observations. The five categories of reported behavior known as the "Five Observables" come from an earlier public presentation (Section 2.1). AARO distinguishes the official 2009–2012 AAWSAP contract from a later informal use of the AATIP label and reports that the exploratory DIRDs were not thoroughly peer reviewed.

Claims such as instantaneous acceleration, transmedium travel, and absence of sonic booms can be translated into testable physical quantities, but the public evidence does not establish that every claimed observable occurred as described. This assessment therefore treats the Five Observables and the DIRDs as prompts for conditional analysis, separates estimates based on witness accounts from measurements, and asks what additional calibrated data would be required before any propulsion inference is justified.

### 1.2 Terminology: UFO, UAP, and the Scope of This Document

Before proceeding, a note on terminology is necessary. Two terms recur throughout this document and the broader literature:

- **UFO (Unidentified Flying Object)** — The original term, coined in 1953 by USAF Captain Edward J. Ruppelt to replace the colloquial "flying saucer." A UFO refers specifically to an **observed airborne object** whose identity cannot be determined by the observer. The term implies a discrete physical object in flight.

- **UAP (Unidentified Anomalous Phenomena; formerly Unidentified Aerial Phenomena)** — The broader category used by the US Department of Defense and the intelligence community. The "aerial" form was in DoD use by 2020 (UAP Task Force); the FY2023 National Defense Authorization Act (Public Law 117-263, December 2022) redefined UAP as unidentified *anomalous* phenomena, explicitly covering airborne, submerged, and transmedium objects. UAP encompasses not only flying objects (UFOs) but also **airborne sensor anomalies, transmedium phenomena, underwater detections, and events that may not correspond to a physical object at all** (e.g., atmospheric plasma, electronic spoofing, optical illusions).

In set-theoretic terms: **UFO ⊂ UAP**. Every UFO is a UAP, but not every UAP is a UFO. A radar return with no visual confirmation, an unexplained underwater sonar contact, or a satellite infrared anomaly would be classified as UAP but not necessarily as a UFO.

**Convention in this document:** This report primarily uses **"UAP"** as the default term, consistent with current official nomenclature (ODNI, AARO, DoD). However, **"UFO"** is used where the context specifically refers to a discrete physical flying object — particularly in discussing propulsion mechanisms, vehicle geometry, warp bubble morphology, and materials analysis, where the physics presupposes a tangible craft. The title retains "UFO" for its universal recognizability and because this assessment focuses primarily on the physics of **physical flying objects**, not the full breadth of anomalous phenomena.

### 1.3 The UAP Question: From Project Blue Book to AARO

AARO dates Project Sign to January 1948, Project Grudge to February 1949 and Project Blue Book to March 1952–December 1969. The Blue Book holdings included 12,618 sightings covering 1947–1969, of which 701 remained unidentified. The University of Colorado study led by Edward Condon questioned the scientific value of further extensive studies. [ref-010]

In December 2017 the [*New York Times*](https://cdn.lesliekean.com/wp-content/uploads/2018/03/The_New_York_Times_December_17_2017-extract.pdf#page=2) traced the initiative it called AATIP to 2007. Pentagon officials said it ended in 2012. Elizondo said only its funding ended then. [ref-011] AARO dates the official DIA-managed AAWSAP program to 2009–2012, citing $22 million appropriated in fiscal years 2008 and 2010. The two names appeared interchangeably on some documents. AARO distinguishes the contract from later informal work under the AATIP name. [ref-014]

ODNI’s 2021 preliminary assessment covered 144 reports, primarily of events from November 2004 to March 2021. [ref-012] Its 2022 annual report counted 510 reports by August 30, 2022. The 366 additions comprised 247 new reports and 119 about earlier events. Analysts provisionally grouped 163 with balloons, 26 with uncrewed aircraft and 6 with clutter. Those labels were preliminary. Of the remaining 171 uncharacterized reports, some appeared to involve unusual performance and needed further analysis. [ref-013]

The Department of Defense established AARO in July 2022. AARO’s historical review (Vol. I, February 2024, released in March) found no confirmation of extraterrestrial technology in the investigations it examined and no empirical support for claims of US government or industry reverse engineering of such technology. [ref-014]

This report does not take a position on the origin of UAP. Instead, it asks a narrower question: **what does established physics tell us about the feasibility of the reported flight characteristics?**

### 1.4 The AAWSAP/AATIP Program and the 38 DIRDs

DIA’s January 2018 letter to Congress lists 38 entries. The examples below show the scope of the commissioned studies. Their technical proposals carry no independent observational weight. [ref-015]

The DIRDs covered a remarkable breadth of topics:

- **Spacetime physics:** Warp drives, traversable wormholes, negative energy, dark energy manipulation, high-frequency gravitational waves
- **Propulsion:** Vacuum engineering, positron propulsion, laser lightcraft, MHD air-breathing propulsion, negative mass propulsion
- **Energy:** Inertial electrostatic confinement fusion, advanced nuclear propulsion, aneutronic fusion, quantum vacuum energy extraction, ultracapacitors
- **Materials:** Metallic glasses, metamaterials, programmable matter, biomaterials, metallic spintronics
- **Detection and effects:** Hypersonic vehicle tracking, invisibility cloaking, biological field effects
- **Other:** Brain-machine interfaces, quantum computing, quantum entanglement communications, the Drake equation

DIA’s March 25, 2022 response to FOIA-00159-2018 identified 37 records (1,473 pages) and withheld portions under exemptions (b)(3) and (b)(6). The archive file numbers differ from those in the 2018 list (Appendix C). [ref-016]

These documents are used here as a survey of frontier and speculative aerospace topics commissioned under AAWSAP. AARO reports that UAP investigation was not specifically part of the contract's statement of work and that these exploratory papers were never thoroughly peer reviewed; they are therefore not treated as an official mapping of UAP observables onto physics. [ref-015]

### 1.5 Scope and Methodology of This Assessment

This report adopts the following methodology:

1. **Identify reported observables** from official government sources (ODNI and AARO reports) and from participant accounts (e.g., the Five Observables as popularized by Elizondo), keeping the two categories distinct
2. **Map each observable** onto the relevant domain of physics
3. **Evaluate feasibility** using the verified → theoretical → speculative hierarchy
4. **Quantify constraints** using key equations and order-of-magnitude estimates
5. **Identify gaps** where current physics provides no satisfactory explanation
6. **Recommend research directions** that could resolve key unknowns

The goal is not to prove or disprove any specific claim about UAP, but to provide a rigorous scientific framework for evaluating them.

---

## Section 2: Observable Characteristics — A Physics Framework

### 2.1 The Five Observables Taxonomy

We use five categories popularized by Luis Elizondo to organize reported behavior. His [public presentation](https://www.youtube.com/watch?v=sstBSuXIW0I) (HISTORY, June 2019) predates his memoir. HISTORY’s [companion article](https://www.history.com/articles/ufo-sightings-speed-appearance-movement?sf103068032=1) lists the five names. We adapt the definitions for this analysis. The categories are not an official classification. The evidence varies by case. [ref-017]

1. **Instantaneous acceleration** — Sudden changes in velocity without apparent transitional acceleration
2. **Hypersonic velocity without signatures** — Speeds exceeding Mach 5 with no sonic boom, exhaust plume, or thermal signature
3. **Low observability** — Reduced radar cross-section and/or visual detectability despite confirmed presence
4. **Anti-gravity lift** — Sustained flight without visible wings, rotors, exhaust, or other conventional lift mechanisms
5. **Transmedium travel** — Seamless transition between air, water, and potentially space without performance degradation

We also examine two types of reported effects.

6. **Biological effects** — Physiological symptoms reported by individuals in proximity to UAP
7. **Electromagnetic interference** — Disruption of electronic systems and communications near UAP

This section examines each observable through the lens of established physics.

### 2.2 Observational Data Quality Assessment

A report may leave an object's identity open while placing useful limits on its motion. For each claim we ask which data constrain it, which assumptions supply missing information and what observation could change the conclusion. See the [case comparison](#cases) for the evidence required to test each interpretation.

**Nimitz sensitivity analysis.** Knuth, Powell & Reali (2019) modeled a descent reported by Kevin Day. The detailed radar track was unavailable for independent reconstruction. [ref-018a] For a distance of 8,530 ± 90 m and a time of 0.78 ± 0.08 s, their Monte Carlo model gave a modal acceleration of 5,370 (+1,430/−820) g. The −820 g term describes uncertainty below the mode. It supplies no measured lower bound.

The same paper reports about 150 (+140/−80) g for the departure described by Commander Fravor and 75.9 ± 0.2 g for a fit to about 0.53 s of infrared video, which assumes a 40 ft object. [ref-018c] These figures come from different moments and assumptions, so they do not confirm one another. The authors call their estimates lower bounds because an uneven acceleration would have to peak higher. That reasoning holds only if the reported distance and time are correct and, for the video, if the assumed length is not too large. The authors chose the ±0.08 s themselves, as 10% of the reported duration.

Assume the object starts and ends at rest, with equal periods of constant acceleration and braking. The two halves of the trip each cover $d/2$. The first leg gives $d/2=a(t/2)^2/2$, so the magnitude is $a=4d/t^2$ on each leg and the signed mean acceleration is zero over the trip. The table fixes $d$ at 8,530 m and uses $g=9.80665$ m/s². Rounding to whole g facilitates arithmetic checks and does not express measurement precision.

| Assumed descent time | Acceleration magnitude per leg |
|---|---|
| 0.78 s (central input) | ~5,719 g |
| 1.0 s (hypothetical) | ~3,479 g |
| 1.5 s (hypothetical) | ~1,546 g |
| 2.0 s (hypothetical) | ~870 g |

The hypothetical times illustrate sensitivity outside the quoted timing uncertainty. In a separate calculation, we assumed independent Gaussian distance and time inputs. Conditioning on distance, transforming the time density to acceleration and integrating numerically over distance gave a mode of about 5,380 g. This checks the scale of the published mode without replaying the original random draws. Neither calculation verifies the reported motion. [ref-018b]

**Gimbal and the assumed range.** No measured range is public. Peings and von Rennenkampff (2023, conference paper) reconstructed possible flight paths from the video. At the range recalled by the aircrew, within 10 nautical miles, the reconstructed path slows and then reverses direction. The paper also discusses a conventional jet seen nearly tail-on at about 30 nautical miles, with the rotation produced by the targeting pod. The authors favour the nearer solution and state that it depends on a range they could not check. An independent range would help decide between them. [ref-018d]

**Speed from a single camera.** Haqq-Misra and Kopparapu (2026, accepted manuscript) list four quantities needed to turn motion across the image into velocity: the camera's angular scale, the range, the aspect angle or range rate, and the aircraft's velocity. None of the 112 military videos they reviewed supplies all four. We use the paper only as a check on method. It analyzes none of our three cases, and our case survey closed in March 2026. [ref-018e]

**A different reading.** Knuth et al. (2025), a peer-reviewed review, state that hard data already show speeds above Mach 40–60 and accelerations of hundreds to thousands of g. They also call for more data to rule out observational error. We do not adopt the first statement. One of the sources they cite for it is the 2019 estimate above, whose detailed radar track is not public. We did not evaluate the others. [ref-018f]

![Two hypothetical descent curves and acceleration versus assumed duration](../../latex/figures/kinematics.png)

Both curves assume 8,530 m of descent from rest to rest. (A) Distance fallen versus elapsed time. (B) Acceleration magnitude per leg versus total duration. The circle uses the reported central time. Squares are sensitivity examples. These curves are model outputs.

### 2.3 Instantaneous Acceleration

The most dramatic claimed observable is extreme acceleration. For the 2004 USS *Nimitz* encounter, Knuth, Powell & Reali used witness-reported parameters for a descent from approximately 28,000 feet to 50 feet in 0.78 ± 0.08 seconds and obtained a model-dependent modal estimate of 5,370 (+1,430/−820) g. Detailed radar tracks are not public, so the value is a scenario estimate based on witness accounts rather than a measurement (see Section 2.2). [ref-018]

**Biological constraints.** Human tolerance depends on acceleration direction, duration, onset rate and support. [NASA](https://www.nasa.gov/wp-content/uploads/2023/07/acceleration-technical-brief-ochmo.pdf#page=11) describes inability to lift the head during sustained acceleration of +9 g along the x axis. [ref-019] In separate [restrained impact tests](https://ntrs.nasa.gov/api/citations/20080018587/downloads/20080018587.pdf#page=9), 20 g was one of four peak settings. [ref-020] Neither value defines a general human tolerance limit. Deguchi et al. observed microbial growth under centrifugation at up to 403,627 g. [ref-020a] Those experiments cannot establish human tolerance to a transient maneuver. Assessing occupants in the Nimitz scenario would require the actual load history across their bodies.

**Structural constraints.** A trajectory estimate alone cannot determine the stress in a vehicle. Such a calculation requires its mass distribution, the points where forces act and the duration of the loads.

**Proper acceleration and tidal loading.** MICROSCOPE tested the weak equivalence principle at the 10⁻¹⁵ level by comparing free fall of titanium and platinum alloys. The reported dimensionless ratio is $\eta(\mathrm{Ti},\mathrm{Pt})=[-1.5\pm2.3\ (\mathrm{stat.})\pm1.5\ (\mathrm{syst.})]\times10^{-15}$. We keep the statistical uncertainty (one standard deviation) and the systematic upper bound separate. [ref-022] A freely falling point particle follows a geodesic and its accelerometer reads zero proper acceleration. Extending this statement to a finite craft requires a separate tidal calculation. [ref-023]

If a specified metric placed a chosen reference worldline on a geodesic, that worldline could have zero proper acceleration while displaying coordinate acceleration. Occupants separated across a finite cabin can nevertheless experience relative acceleration from curvature. The reference-worldline equation is:

$$\frac{d^2 x^\mu}{d\tau^2} + \Gamma^\mu_{\alpha\beta} \frac{dx^\alpha}{d\tau} \frac{dx^\beta}{d\tau} = 0$$

where $x^\mu$ are spacetime coordinates, $\tau$ is proper time, and $\Gamma^\mu_{\alpha\beta}$ are the Christoffel symbols of the metric (coordinate-dependent connection coefficients; curvature itself is encoded in the Riemann tensor). [ref-024] For a finite craft, survivability additionally requires bounding geodesic deviation, $D^2\xi^{\hat{i}}/d\tau^2=-c^2R^{\hat{i}}{}_{\hat{0}\hat{j}\hat{0}}\xi^{\hat{j}}$, throughout the occupied volume.

An ideal freely orbiting test body follows a geodesic. Its accelerometer reads zero even when the direction of its coordinate velocity changes. Drag, thrust and tidal differences across an extended body require separate treatment. [ref-025]

**Assessment:** Zero proper acceleration on a selected geodesic is an established local statement, but its application to UAP is conditional on unverified kinematics and a fully specified metric. It does not eliminate tidal loading, matter interaction, bubble formation, or source constraints. General relativity therefore supplies a modeling possibility, not an explanation of the Nimitz claim. [ref-026]

### 2.4 Hypersonic Velocity Without Signatures

Conventional flight through air at hypersonic speeds (Mach 5+) raises several distinct observational questions.

- **Sonic boom.** Motion faster than the local speed of sound produces shocks. For small adiabatic disturbances in dry ideal air at 20 °C (293.15 K), [OpenStax §17.2](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound) gives $v_s=\sqrt{\gamma RT/M}$. With $\gamma=1.40$, $R=8.31$ J/(mol K) and $M=0.02897$ kg/mol, this gives about 343 m/s. Whether an observer hears a boom also depends on propagation and location. [ref-027]
- **Thermal signature.** Heating depends on speed, air density, geometry and exposure time. [NASA](https://www3.nasa.gov/centers/kennedy/pdf/91372main_tps.pdf) reports external surface temperatures up to 3,000 °F (about 1,650 °C) during Space Shuttle reentry. [ref-028]
- **Exhaust plume.** An operating combustion engine can produce a visible or infrared plume. A coasting object need not have active exhaust.

A missing signal constrains a model only if its predicted signal would have exceeded the instrument's threshold under the actual observing conditions (Appendix E).

**Expected signal strength.** Loeb and Kirkpatrick (2023, unpublished draft) estimate the signals for known matter in ordinary air. An object with a frontal area of 10 m², moving at 10 km/s through air of density 0.3 kg/m³, would dissipate about 1.5 TW. If a tenth of that emerges as visible light, a share they infer from meteors, the object would shine at about 150 GW. The brightness inferred this way grows as the fifth power of the assumed distance. A missing fireball can therefore mean that distance and speed were overestimated. The draft analyzes no named case and no warp metric. [ref-028a]

**Communications during reentry.** [NASA](https://www.nasa.gov/history/5-years-ago-orion-flies-its-first-mission/) attributes a communications blackout during Orion’s first reentry to ionized gases caused by heating. [ref-029] The observation does not predict the strength of a sonic boom or the visibility of other signals.

**Matter coupling in a warp metric.** Being locally at rest in a coordinate construction does not make a vehicle impermeable to surrounding matter. The Alcubierre metric alone supplies no material boundary and does not establish that air is excluded from the bubble. For Alcubierre’s smooth profile, Pfenning and Ford (1997) trace an outside observer whom the bubble wall sweeps up, carries forward and leaves at rest behind it. We infer that the metric does not keep matter out. Particle trajectories and interactions must be solved for the chosen metric and quantum/classical state. [ref-030]

- Published test-particle calculations allow external matter to enter or accumulate near parts of a warp geometry
- Particle energies and directions can be shifted by the geometry
- Shock formation, heating, drag, and wake therefore require an explicit matter-coupling calculation

**Assessment:** A confirmed material object moving hypersonically through air without shock or heating would require explanation, but the public reports do not yet establish all of those conditions simultaneously. A generic warp metric does not, by itself, predict isolation from air and therefore cannot currently explain the claimed absence of signatures. [ref-031]

### 2.5 Low Observability

The term describes a reported difficulty in observing an object. A missing signal alone cannot distinguish an observational limitation from a property of the object.

**Metamaterial cloaking.** Pendry, Schurig and Smith proposed guiding waves around a region using transformation optics. [ref-033] Schurig et al. measured reduced scattering from a cylinder in a two-dimensional microwave experiment. [ref-034] This geometry and frequency band give no evidence for broadband optical concealment of a vehicle.

**Lensing and visibility.** Gravity can change the apparent position of a light source. Predicting reduced visibility requires tracing rays for a specified geometry, source and observer. The eclipse evidence in Section 2.6 establishes light deflection alone. [ref-035]

**Assessment.** The experiments establish changes in scattering under specified conditions. They cannot establish why a particular object was difficult to observe.

### 2.6 Gravitational Lensing Effect

Several UAP reports describe visual distortions around the object — a "shimmer" or "haze" suggestive of light refraction or bending. Some analysts have attributed this to localized gravitational lensing.

**Established physics of gravitational lensing.** General relativity predicts that mass-energy curves spacetime, and light follows geodesics through this curved geometry. For a static spherical mass $M$ and impact parameter $b$, the leading weak-field deflection in radians is [ref-036]

$$\theta = \frac{4GM}{c^2 b}$$

At the solar limb we set $b=6.957\times10^8$ m and $GM=1.3271244\times10^{20}$ m³/s² using [IAU nominal values](https://arxiv.org/pdf/1510.07674#page=3). With $c=299{,}792{,}458$ m/s, multiplying the angle by $648{,}000/\pi$ gives 1.751″, or about 1.75″.

For the eclipse of 29 May 1919, Dyson, Eddington and Davidson reported solar-limb estimates of 1.98″ from the Sobral 4-inch lens and 1.61″ from Príncipe, with probable errors of 0.12″ and 0.30″ respectively. They favoured the 1.75″ prediction over the 0.87″ alternative. [ref-037] The separate Sobral astrograph gave 0.93″ in one reduction. The team gave this result little weight because of uncertainty in the plate scale. [ref-038]

**Energy scale problem.** We apply the weak-field point-mass formula as a scale estimate. For a 1-arcsecond deflection, θ = 4GM/(c²b) gives $M\approx1.6\times10^{22}$ kg at $b=10$ m and $M\approx1.6\times10^{24}$ kg at $b=1$ km, corresponding to $1.5\times10^{39}$–$1.5\times10^{41}$ J. These values are our calculation. They do not set a general energy requirement for an extended metric. [ref-039]

**Alternative explanations.** The UK Ministry of Defence's Project Condign study (Section 2.8) proposed buoyant plasmas for some sightings. AARO explains how viewing geometry can bias apparent speed. These are separate hypotheses. Neither document identifies a cause for a particular image distortion. Testing an optical explanation requires the viewing geometry, instrument response and atmospheric conditions for that event. [ref-040]

### 2.7 Transmedium Travel

Perhaps the most challenging observable from a conventional physics perspective is the reported ability to transition seamlessly between air and water without performance degradation.

**Dynamic pressure.** At 20 °C and 1 atm (101,325 Pa), the dry ideal gas law with the constants in §2.4 gives $\rho=pM/(RT)\approx1.20496$ kg/m³, rounded here to 1.20 kg/m³. [NIST Table 9.8](https://www.nist.gov/system/files/documents/2019/05/29/section-9-reference-tables-20190506.pdf#page=10) gives 0.998202 g/cm³ for air-free water at 20 °C, or 998.202 kg/m³, rounded here to 998 kg/m³.

For separate uniform flows at an assumed 100 m/s, [NASA’s definition](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/density-effects/) $q = \frac{1}{2}\rho v^2$ gives 6 kPa in air and 4.99 MPa (about 5 MPa) in water. At equal speed the pressure ratio equals the density ratio, $998/1.20\approx832$, or about 830. [ref-041] Predicting impact loads or structural failure during water entry would require a transient model and the geometry of the object.

**Supercavitation.** In [NASA towing-tank tests](https://ntrs.nasa.gov/api/citations/19980228054/downloads/19980228054.pdf#page=11), drag coefficients for two supercavitating hydrofoils varied with flow conditions. [ref-042] These measurements establish neither a fixed drag reduction nor a seamless transition between media.

**Matter coupling across media.** A warp coordinate construction does not decouple a vehicle from air or water and supplies no impermeable interface. Whether matter enters, accumulates, shocks, or transfers momentum depends on a specified metric, vehicle boundary, and interaction model. [ref-044] Consequently, it does not by itself predict:

- zero deceleration at the air-water boundary
- absence of cavitation or wake
- absence of hydrodynamic noise or heating

**Assessment:** If seamless transmedium travel without performance degradation were established by calibrated above- and below-surface sensors, it would strongly constrain conventional vehicles. Current public data do not establish that trajectory, and the idea that a warp bubble would isolate a craft from air and water is an additional unsupported assumption rather than a result of the Alcubierre metric. [ref-045]

### 2.8 Alternative and Competing Explanatory Frameworks

The five reported traits define a list of questions. A common mechanism becomes a testable requirement only if the data place those traits on the same object during the same interval. Until then, different events may have different causes.

**1. Atmospheric plasma.** The UK Ministry of Defence's Project Condign study proposed buoyant charged plasmas for some events. Its executive summary (para. 12) acknowledges uncertainty about their formation and persistence. A test for a particular event needs predictions of brightness, duration and apparent motion under the recorded atmospheric conditions. [ref-045a]

**2. Sensor effects and interpretation.** Parallax can make a slowly moving object appear fast against a distant background. [ref-045b] For GoFast, NASA's 2023 study team estimated an altitude near 13,000 ft and a speed near 40 mph, neglecting wind effects on the aircraft. [ref-045c] AARO's 2025 case analysis estimated 72–161 mph relative to the ground, depending on the assumed heading, and 5–92 mph after removing the wind's contribution. [ref-045e] The NASA value and the two AARO ranges are different quantities and should not be compared directly. AARO found no anomalous speed and left the object's identity open. A similar test of the reported Nimitz descent would require independent, synchronized observations of that interval. The later video cannot supply them.

**3. Human technology.** A human-built aircraft remains a candidate when its predicted motion and appearance fit the observations within their uncertainties. Establishing its origin would require additional evidence independent of flight performance.

**4. Perception and memory.** A witness may misjudge distance or duration. Compare the account with contemporaneous records, checking whether nominally independent reports draw on the same source.

**Comparison with earlier work.** The table covers studies found in a targeted search. We make no claim to be the first to combine these questions. [ref-045f]

| Study | What it does | What it leaves open | Role here |
|---|---|---|---|
| Knuth et al. 2019 [peer-reviewed] | Estimates accelerations from witness, radar-operator and video information | No detailed radar track for Nimitz; everyday explanations not tested case by case | Nimitz scenario (Section 2.2) |
| Loeb & Kirkpatrick 2023 [draft] | Predicts light, ionization and radar signals for known matter in air | No named case; no warp metric | Expected signals (Section 2.4) |
| Peings & von Rennenkampff 2023 [conference] | Reconstructs Gimbal flight paths for assumed ranges | The range itself | Dependence on range (Section 2.2) |
| Knuth et al. 2025 [peer-reviewed] | Reviews the history, evidence and instruments of UAP study | Observational error, by its own account | Contrasting judgment (Section 2.2) |
| Haqq-Misra & Kopparapu 2026 [peer-reviewed, accepted] | States what a video must contain to yield a velocity; reviews 112 videos | What the objects are | Check on method (Section 2.2) |
| This assessment | Tests motion, energy sources, materials and signals under one evidence grading | Whether the reported motion occurred; no new observations | — |

**Why examine a warp metric?** A specified geometry lets us calculate its required stress-energy. Quantum contributions require a prescription for the renormalized stress tensor. To test a transport model, we also require predictions of tidal loads, matter interactions, radiation and observed images. Our comparison of the public cases gives no basis for preferring this mechanism to conventional explanations. [ref-045d]

---

## Section 3: Propulsion Mechanisms — Spacetime Engineering

### 3.1 General Relativity Foundations

The mathematical language of UAP propulsion analysis is general relativity (GR). Einstein's field equations relate the geometry of spacetime (left side) to the distribution of matter and energy (right side): [ref-046]

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$$

where $G_{\mu\nu}$ is the Einstein tensor (encoding spacetime curvature), $\Lambda$ is the cosmological constant, $g_{\mu\nu}$ is the metric tensor, $G$ is Newton's gravitational constant, $c$ is the speed of light, and $T_{\mu\nu}$ is the stress-energy tensor (encoding matter and energy distribution).

A key feature of GR is that it can be solved "in reverse": one can specify a desired spacetime geometry and then determine what matter-energy distribution would be required to produce it. This approach — sometimes called "metric engineering" or "spacetime engineering" — underlies Alcubierre's 1994 construction and Puthoff's DIRD #15. Calculating the required tensor does not show that any matter can supply it. [ref-047]

### 3.2 The Alcubierre Warp Drive

In 1994, Mexican physicist Miguel Alcubierre published a landmark paper demonstrating that general relativity admits a spacetime metric permitting apparent faster-than-light travel. [ref-048] The Alcubierre metric takes the form:

$$ds^2 = -c^2 dt^2 + (dx - v_s(t) f(r_s) dt)^2 + dy^2 + dz^2$$

where $v_s(t)$ is the velocity of the warp bubble's center, $r_s$ is the distance from the bubble center, and $f(r_s)$ is a "top-hat" shaping function satisfying $f(0) = 1$ and $f(r \to \infty) = 0$.

**Physical interpretation.** For forward motion, the volume elements of the Eulerian observers contract ahead of the centre and expand behind it. The shift encodes a prescribed trajectory. [ref-048]

- At the centre $f=1$. The worldline $x=x_s(t)$, $y=z=0$ follows the local normal and has coordinate speed $v_s$.
- The centre remains timelike even for $v_s>c$. Its proper time equals the coordinate time.
- This speed is an input to the metric. No local observer measures the centre passing at superluminal speed.
- The unit lapse makes the normal observers geodesic. A finite vehicle still requires a tidal analysis (Sections 2.3 and 9.9).
- For $v_s>c$, forward light signals from the centre cannot reach the outer front wall. Everett and Roman discuss the need for advance preparation. Clark, Hiscock and Larson find horizon-like angular regions in four-dimensional ray tracing. Semiclassical calculations in **one spatial dimension** distinguish a horizon divergence for Hiscock’s stationary vacuum choice from exponential growth near the white horizon in the dynamical model of Finazzi, Liberati and Barceló. Their results leave the full four-dimensional backreaction open. [ref-048a]

**The exotic matter problem.** Alcubierre's original analysis already noted that the required energy density violates the weak energy condition (WEC) — meaning it requires "exotic matter" with negative energy density. Subsequent analyses have quantified this constraint:

- **Pfenning and Ford (1997)** approximate the wall by a piecewise linear profile. For their massless scalar inequality, use a short sampling fraction $\alpha=0.1$ and express speed $v_b$ in units of $c$. Equation (22) gives $\Delta\lesssim(3/4)\sqrt{3/\pi}\,v_b L_\mathrm{P}/\alpha^2$. At $v_b=1$ the upper scale is 73.29 Planck lengths, about $1.2\times10^{-33}$ m. Equation (23) rounds this to 100 Planck lengths, about $1.6\times10^{-33}$ m. This choice affects the mass comparison in Section 7.2. [ref-049]
- **Van Den Broeck (1999)** reduced the integrated negative energy in his illustrative construction to a few solar masses by modifying the internal geometry, while retaining extreme wall/source constraints. [ref-050]
- **Lentz (2021)** proposed a superluminal soliton, calculated the Eulerian energy density and discussed constraints on a possible plasma and electromagnetic source. [ref-051] **Santiago, Schuster and Visser (2022)** explain why this projection cannot establish the WEC for all timelike observers. They derive violations for the nontrivial Natário-class flows covered by their analysis. [ref-052]
- **Bobrick and Martire (2021)** describe an inertially moving shell, propose a spherical subluminal example with positive energy density and require a separate means of acceleration. [ref-053] Santiago and colleagues argue that the example’s isotropic fluid and pressure boundary conditions yield only the vacuum solution. They also dispute the claim that a prescribed time-dependent shift necessarily violates momentum conservation. [ref-052]
- **Fell and Heisenberg (2021)** report a nonnegative Eulerian density and estimate $9.25\times10^{43}$ J for their Figure 2 configuration. In §3.2 of the revised manuscript they also test the principal stresses and explicitly find WEC violations in compact regions. [ref-054] This finding agrees with the broader energy-condition objection. [ref-052]
- **Fuchs et al. (2024)** model a shell of positive ADM mass with radii of 10 and 20 m, a mass parameter of 2.365 Jupiter masses and interior shift parameter $\beta_{\mathrm{warp}}=0.02$. A non-unit lapse and curved spatial slices place it outside that Natário class. They report no violation of the null, weak, strong or dominant energy condition in numerical tests with sampled directions and speeds. No finite sample proves the inequalities for every observer. Acceleration remains open. [ref-055a]

**Scope of the results.** The superluminal constructions reviewed here lack a demonstrated source satisfying the energy conditions. Accelerating a subluminal shell still requires a momentum budget and a dynamical source. [ref-055] Barzegar, Buchert and Vigneron (2026, preprint) challenge the inference of transport speed from the coordinate shift. A useful comparison specifies external clocks, emitter and receiver worldlines, a reference path and the arrival times read on the receiver’s clock. The preprint also disputes the source. It argues that the first step of the Fuchs construction, a shell of constant density, does not solve Einstein’s equations: the matching conditions would force negative pressure at the inner edge, contradicting the positive pressure assumed. The preprint has not been peer reviewed. We report the dispute without settling it. [ref-055b]

### 3.3 Warp Bubble Mechanics

The warp-bubble label does not by itself provide a model of UAP observables. A testable proposal must specify the metric, supporting stress-energy, formation history, vehicle boundary, external matter, quantum state, and observer. Only then can geodesics, fields, loads, spectra, and images be calculated. [ref-056]

| Observable | Warp Bubble Explanation |
|-----------|------------------------|
| Instantaneous acceleration | Conditional: a selected worldline may be geodesic; public kinematics and tidal loads remain unresolved |
| No sonic boom | Not predicted without an atmosphere–metric interaction calculation |
| No thermal signature | Not predicted without matter, boundary, and radiation calculations |
| Transmedium travel | Not predicted; a metric is not an impermeable interface |
| Low observability | Requires observer-specific null-geodesic ray tracing |
| Gravitational lensing | Curvature affects null geodesics, but magnitude and image require a specified metric |
| EM emissions | No generic DCE, THz, or X-ray spectrum is derived in the studies checked |
| Biological effects | Requires measured exposure and dose; no UAP attribution is established |

The table lists tests a candidate mechanism would have to pass. The same uncalibrated reports motivated the hypothesis and the suggested signatures, so using their agreement as confirmation would be circular. Puthoff (DIRD #15) relates assumed metric changes to frequency shifts, abrupt motion seen from outside, loss of outside sounds, high-speed water impact, changes in apparent size or shape, and sudden disappearance. Its Table 1 gives scaling relations, but the effects on a craft are described qualitatively and assume that the metric can be controlled. The report gives no source for an engineered craft metric and no matter coupling or image calculation. Neither that analysis nor the Alcubierre metric quantitatively derives all Five Observables. [ref-057]

Our negative statements about warp signatures cover only the warp-metric, ray-tracing, dynamical Casimir and semiclassical studies cited in Sections 3.2, 3.3 and 5.1. None calculates an atmospheric interaction, a terahertz or X-ray spectrum for a subluminal warp metric, or the outline of a craft seen from outside. Other literature may do so. [ref-057c]

#### 3.3.1 Apparent Morphology Requires Ray Tracing

Apparent shape cannot be inferred from bubble speed or a scalar “intensity” alone. It requires integrating null geodesics through a fully specified metric for a defined emitter, spectrum, vehicle surface, observer position, and observation time. Published Alcubierre ray-tracing studies (Clark, Hiscock, and Larson 1999; Müller and Weiskopf 2012) find observer- and direction-dependent aberration, redshift/blueshift, and horizon features for particular metrics; they do not derive a fixed sequence of apparent shapes with increasing speed. [ref-056a]

A scalar factor built from the bubble speed, such as a Lorentz-type factor, cannot replace this calculation. Nor can the point-mass lens equation, because the warp stress tensor is anisotropic. In general relativity, light that couples only to the metric follows null geodesics that are achromatic in the geometric-optics limit. This holds inside the bubble wall's stress-energy as well as in vacuum. Wavelength-dependent fringing would instead indicate a dispersive medium such as plasma, a material optical element, or wave-optics effects.

**Assessment:** No relation between apparent shape and speed, and no chromatic signature, is established. A defensible prediction requires numerical ray tracing from an explicit metric and uncertainty-aware comparison with calibrated, multi-angle imagery. Section 9.8 traces rays through several static examples, none calibrated to any report. Reported shape diversity neither supports nor falsifies a warp hypothesis. [ref-056] [ref-057]

#### 3.3.2 Reported Shapes and What the Models Can Represent

Chapter 16 of Elizondo's memoir proposes that the number of spacetime bubbles sets the shape of a craft. This is a participant's account, not a measurement or a calculated solution. [ref-057a] The models in Section 9.8 take the axis ratio $\varepsilon=R_z/R_\perp$ or the positions of several centres as free inputs. They can represent similar outlines but predict none of them.

| Shape | Account in the book | Models in Section 9.8 |
|---|---|---|
| Sphere | Starting point, the only shape protected evenly in every direction | Representable, $\varepsilon=1$ |
| Disc | One bubble around a flattened sphere | Representable, $0<\varepsilon<1$ |
| Cigar | Two bubbles, one at each end | Representable as one elongated profile, $\varepsilon>1$, or as a two-lobed region with two centres |
| Triangle | Three merged bubbles. The book's own table lists four for a large triangle, while its text only raises this as a question | Representable as a three-lobed region with three centres, or with a fourth in the middle |
| Boomerang | Five bubbles in the book's table, a row of them in its text | Representable with five or seven centres, and also with three |

**Limits of the model.** All five outlines share one restriction. If the dominant energy condition holds everywhere in these smooth global families, only flat geometry remains. This constrains the models and does not support any shape. The number of centres does not fix the outline. Three centres give a three-lobed region or a boomerang, depending on their arrangement. In one static example with a strong lapse change, $N_0=1.5$, a round craft inside three bubbles looks like a rounded triangle to a distant observer. That example violates the dominant energy condition. Within these models, outline alone therefore identifies neither the craft nor the number of bubbles. Section 9.8 also ranks similar shapes in a separate class of thin-walled bubbles by the negative energy needed to move them, by how fast they can turn and by the volume they enclose. That class violates the weak energy condition, and its ranking rests on an assumed rule for how thrust acts, so it does not predict the reported shapes either.

**Limits of the reports.** Powell et al. (2023, self-published) filtered more than 100,000 reports down to 301. Discs made up 36.5%, triangles 11.0%, spheres 6.0% and cigars 3.3%. [ref-057b] These shares describe selected witness reports. They are not measured shapes or a representative sample. Viewing angle can make a disc look round, oval or elongated, and separate lights can be read as one triangular craft. The book draws on reported shapes when it assigns bubble numbers, so agreement with similar reports would not be an independent test.

### 3.4 Negative Energy and the Quantum Vacuum

The central obstacle to practical spacetime engineering is the exotic matter requirement. What does physics say about negative energy?

**The Casimir effect.** Casimir (1948) calculated the change in electromagnetic zero-point energy as two ideal conducting plates approach each other, predicting an attractive force. [ref-058] Lamoreaux (1997) used a torsion pendulum to measure a force between a spherical surface and a plane at separations of 0.6–6 μm. [ref-059] The experiment did not measure a local energy density.

At zero temperature, neglecting edges, divide the ideal parallel-plate interaction energy per area $E/A=-\pi^2\hbar c/(720a^3)$ by the gap $a$. This gives the mean energy density relative to infinite separation, $u=-\pi^2\hbar c/(720a^4)$. At $a=100$ nm this gives approximately **−4.33 J/m³**. Real materials require finite-conductivity, temperature, and geometry corrections. No universal warp target density can be quoted without a matched metric and wall profile. [ref-060]

**Quantum vacuum energy extraction.** Davis (DIRD #24, §II) reviews a proposal to extract work as conducting plates approach. [ref-061] Restoring the original separation costs work. A complete cycle must account for this input and any energy supplied by changing the boundaries. The proposed field measurements in DIRD #36 do not establish a net energy yield. [ref-062]

**Assessment:** Casimir-force measurements support boundary-dependent quantum vacuum stress, and the idealized calculation contains negative renormalized energy density relative to the exterior vacuum. They do not demonstrate a stockpileable exotic material or a scalable route to an arbitrarily specified negative stress-energy tensor. Because proposed warp requirements depend strongly on metric, profile, speed, and quantum-inequality assumptions, no single ratio can compare Casimir energy densities with the needs of a warp metric. [ref-063]

### 3.5 Traversable Wormholes

An alternative to the warp drive is the traversable wormhole — a topological shortcut through spacetime connecting distant regions.

**Morris and Thorne (1988)** analyze static, spherically symmetric traversable wormholes using the metric [ref-064]

$$ds^2 = -e^{2\Phi(r)} c^2 dt^2 + \frac{dr^2}{1 - b(r)/r} + r^2 (d\theta^2 + \sin^2\theta \, d\phi^2)$$

Here $\Phi(r)$ is the redshift function and $b(r)$ the shape function. At a regular, horizon-free throat with strict flaring out, radial tension exceeds the energy density. This violates the radial null energy condition in classical GR. See also Visser, chapter 11, for background. [ref-065]

**The ER=EPR conjecture.** Maldacena and Susskind (2013) propose a relation between Einstein–Rosen bridges and quantum entanglement. The bridges in their discussion are nontraversable. [ref-066]

**Assessment.** These constructions address different questions. The conjecture supplies no material source for a traversable throat, and neither paper demonstrates macroscopic transport. [ref-067]

---

## Section 4: Energy Sources — Nuclear Fusion and Beyond

### 4.1 Energy Density Comparison

For a stoichiometric hydrogen–oxygen mixture forming water vapour, [NIST](https://webbook.nist.gov/cgi/cbook.cgi?Name=water&cTC=on&cTG=on) gives a formation enthalpy of −241.826 kJ/mol. Dividing its magnitude by 0.0180153 kg/mol gives 13.4 MJ per kilogram of both reactants. Ratios use unrounded estimates. The [battery example](https://www.nasa.gov/wp-content/uploads/2024/01/performance-of-commercial-high-energy-and-high-power-li-ion-cells-in-jovian-missions-encountering-high-radiation-environments.pdf#page=11) assumes 200 Wh/kg of cell mass. DIRDs #11 and #30 discuss selected reactions and propulsion concepts. [ref-068]

For the nuclear entries, let $Q$ be the energy released or heat deposited per event in MeV and $M$ the fuel mass counted in u. The [CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49) conversion gives the specific energy $e=\frac{Q}{M}\,\frac{1.602176634\times10^{-13}}{1.66053906892\times10^{-27}}$ J/kg.

We use [200 MeV of reactor heat per fission](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf#page=85), including capture photons and subtracting escaping neutrinos ($187+23-10$ MeV). We count only the uranium mass, approximated by 235 u. For D–D we weight the two primary channels equally, giving $(3.27+4.03)/2=3.65$ MeV per pair, and exclude subsequent burning. For proton–boron-11 we use 12 u per pair. Complete conversion of the combined matter and antimatter rest mass would give $c^2$ per kilogram.

| Energy Source | Specific Energy (J/kg) | Ratio to Chemical |
|--------------|----------------------|-------------------|
| Chemical combustion (hydrogen-oxygen) | ~1.34 × 10⁷ | 1× |
| Lithium-ion battery | ~7.2 × 10⁵ | 0.054× |
| Uranium-235 fission | ~8.2 × 10¹³ | ~6.1 × 10⁶× |
| Deuterium-tritium fusion | ~3.37 × 10¹⁴ | ~2.5 × 10⁷× |
| Deuterium-deuterium fusion | ~8.7 × 10¹³ | ~6.5 × 10⁶× |
| Proton-boron-11 (aneutronic) | ~7.0 × 10¹³ | ~5.2 × 10⁶× |
| Matter-antimatter annihilation (per kg of total annihilated mass) | ~9 × 10¹⁶ | ~6.7 × 10⁹× |

Using the [IAEA reaction energy](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59) of 17.589 MeV and the [NIST isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1) (together about 5.030 u), we estimate that the D–T reaction yields approximately $3.37\times10^{14}$ J/kg of combined reactants, about $2.5\times10^7$ times the table’s hydrogen–oxygen value. Matter–antimatter annihilation gives a higher ideal yield per unit total mass. The table omits production and storage costs, reactor mass, breeding, shielding, heat rejection and thrust coupling. [ref-069]

### 4.2 Deuterium-Tritium Fusion

DIRD #30 (Eq. 2.1) gives the deuterium–tritium (D–T) reaction and energy split. [ref-070]

$${}^2_1\text{D} + {}^3_1\text{T} \rightarrow {}^4_2\text{He} \,(3.5 \text{ MeV}) + n \,(14.1 \text{ MeV})$$

Subtracting the masses of a [helium-4](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=2) atom and a [neutron](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47) from the combined D and T atomic masses gives about 0.01888289 u. Electron rest masses cancel and electronic binding corrections are negligible at this precision. At 931.4941 MeV per u, the release is about 17.5893 MeV per event, or 17.6 MeV (2.82 × 10⁻¹² J) to three significant figures. The split above gives the neutron about 14.1/17.6, or 80%, of the total.

**Lawson criterion.** Assume a uniform equimolar D–T plasma with common ion and electron temperature $T$ and full alpha deposition. Let $n$ be the total ion density, $\tau_E$ the transport energy confinement time, $E_{ch}$ the alpha energy and $\langle\sigma v\rangle$ the thermal reactivity. For steady ignition neglecting radiation losses, [Wurzel and Hsu](https://arxiv.org/pdf/2105.10954#page=8), Eq. (16), reduces to the following condition. [ref-071]

$$n \tau_E \ge \frac{12 k_B T}{E_{ch} \langle\sigma v\rangle}$$

With bremsstrahlung included, their Tables II and III give different ignition minima for $n\tau_E$ and $n(k_B T)\tau_E$. The first is $1.6\times10^{20}$ s/m³ at 26 keV and the second is $2.9\times10^{21}$ keV·s/m³ at 14 keV.

**Target gain.** At the National Ignition Facility (NIF), 2.05 MJ delivered to the target yielded 3.15 MJ of fusion energy on [December 5, 2022](https://www.llnl.gov/article/49306/national-ignition-facility-achieves-fusion-ignition). LLNL reports 8.6 MJ (uncertainty 0.45 MJ) from 2.08 MJ on April 7, 2025. The table shows selected shots. Its last column divides fusion yield by laser energy at the target. Holding the April 2025 laser input fixed, the yield uncertainty contributes $0.45/2.08\approx 0.22$ to the gain uncertainty. [ref-072]

| Date | Laser Input (MJ) | Fusion Output (MJ) | Gain |
|------|------------------|--------------------|----- |
| Dec 2022 | 2.05 | 3.15 | 1.54 |
| Jul 2023 | 2.05 | 3.88 | 1.89 |
| Feb 2024 | 2.20 | 5.2 | 2.36 |
| Apr 2025 | 2.08 | 8.6 | 4.13 |

**Electrical input.** LLNL's [power conditioning description](https://lmf.llnl.gov/about/how-nif-works/power-conditioning-system) gives approximately 400 MJ stored and nearly 330 MJ delivered to flashlamps per shot. These equipment figures give the scale of the electrical input. They do not specify total facility consumption for the April shot. A target gain of 4.13 therefore does not establish electrical breakeven. [ref-073]

[ITER](https://www.iter.org/sites/default/files/media/2026-01/vol.1_ch.04_role_and_distinctive_feature_dv4qgd_v2_0.pdf#page=21) targets about 500 MW of fusion power and a ratio of fusion power to external heating power of at least 10. Its [July 2024 schedule](https://www.iter.org/sites/default/files/media/2024-07/baseline_press_conference_summary_july-2024_b.pdf#page=2) targeted 2039 for the start of D–T operation. [Commonwealth Fusion Systems](https://www.cfs.energy/) describes high-temperature superconducting magnets for SPARC. These descriptions provide no measured gain for either machine. [ref-074]

### 4.3 Deuterium-Deuterium and Aneutronic Fusion

**D–D fusion** requires no initial tritium, although one branch produces it. The [Canadian Nuclear Safety Commission](https://www.cnsc-ccsn.gc.ca/eng/nuclear-safety-security/science-research-health/health/tritium/standards-and-guidelines-for-tritium-in-drinking-water/) identifies tritium as a CANDU by-product with a half-life of 12.3 years. The four most recent values adopted in [Table 4 of the NIST review](https://nvlpubs.nist.gov/nistpubs/jres/105/4/j54luc2.pdf#page=7) average 4500.25 days. At 365.25 days per year this gives the same rounded half-life. We use the following [primary D–D reaction energies](https://aries.pppl.gov/LIB/MEETINGS/0407-Erice/Maisonnier.pdf#page=7). [ref-075]

$${}^2_1\text{D} + {}^2_1\text{D} \rightarrow {}^3_2\text{He} + n + 3.27 \text{ MeV}$$

$${}^2_1\text{D} + {}^2_1\text{D} \rightarrow {}^3_1\text{T} + p + 4.03 \text{ MeV}$$

In Winterberg’s particular ignition model (DIRD #11), the D–D temperature estimate is about ten times the D–T estimate. This ratio depends on the ignition criterion and plasma conditions. [ref-076]

**Aneutronic fusion.** The primary proton–boron-11 branch yields three charged alpha particles (DIRD #30, Fig. 10). The [reaction energy](https://doi.org/10.1038/srep21202) is rounded below. [ref-077]

$$p + {}^{11}_5\text{B} \rightarrow 3 \, {}^4_2\text{He} + 8.7 \text{ MeV}$$

The illustrative comparison in DIRD #30 uses ion energies of 300 keV for p-¹¹B and 50 keV for D–T. [ref-077] The ratio depends on the model. The primary reaction alone does not determine neutron production from secondary reactions or the efficiency of direct energy conversion.

### 4.4 Heavy Water (D₂O) as Fuel Reservoir

[ITER](https://www.iter.org/faqs) gives about 33 g of deuterium per cubic metre of seawater. Applying this concentration uniformly to [NOAA's estimated ocean volume](https://oceanservice.noaa.gov/facts/wherewater.html) of $1.335\times10^9$ km³ and converting with $10^9$ cubic metres per cubic kilometre and $10^6$ grams per tonne gives about $4.4\times10^{13}$ tonnes. This inventory alone cannot predict recoverable fuel or operating lifetime. [ref-078]

Heavy water (D₂O) contains deuterium at both hydrogen sites. A [historical account](https://digital.library.unt.edu/ark%3A/67531/metadc1020123/m2/1/high_res_d/4229686.pdf#page=14) describes early production by electrolysis. [ref-079]

The [US Department of Energy](https://www.energy.gov/sites/prod/files/2014/03/f8/Linking_Legacies.pdf#page=157) documents a wartime heavy-water plant at Trail, British Columbia, built for the Manhattan Project. [ref-080]

[Hero's Pneumatics](https://www.gutenberg.org/files/77400/77400-h/77400-h.htm), §50, describes a sphere rotated by escaping steam, an early example of reaction motion. [ref-081]

### 4.5 Compact Fusion Reactor Concepts

Miley (DIRD #9, §1) describes inertial electrostatic confinement (IEC), in which electrostatic fields accelerate ions toward a central region. DIRD #30 discusses candidate fusion fuels for propulsion. [ref-082]

These studies do not establish net electric power in a mobile reactor. A propulsion assessment would need the full power balance, including recirculating loads, conversion losses, shielding and heat rejection. Target gain alone cannot resolve this question. [ref-083]

### 4.6 Exotic Energy Sources

**Vacuum energy.** In a historical illustration of the cosmological constant problem, [Weinberg (1989), Eqs. (3.5)–(3.6)](https://doi.org/10.1103/RevModPhys.61.1), estimates the zero-point contribution of one field as $\Lambda^4/(16\pi^2)$ in units with $\hbar=c=1$. His illustrative cutoff $\Lambda\sim(8\pi G)^{-1/2}$ is about $2.4353\times10^{18}$ GeV. Substitution gives $2.2274\times10^{71}$ GeV⁴, rounded in the paper to about $2\times10^{71}$ GeV⁴. Comparing this term with the then upper bound of about $10^{-47}$ GeV⁴ on the magnitude of the total requires cancellation to better than 118 decimal places. The base-ten logarithm of the ratio is about 118.35. The estimate depends on the cutoff and supplies no extractable energy budget. [ref-084]

DIRD #24 discusses energy extraction. DIRD #36 (2011) addresses how to measure fluctuations and characterize negative energy states. A measurement of a field correlation alone supplies no usable power budget. [ref-085]

**Assessment.** Fusion merits study as a power source. The cited work establishes neither an integrated mobile power system nor the stress-energy distribution required by a chosen warp metric. A practical vacuum-powered system remains speculative. [ref-086]

---

## Section 5: Electromagnetic Signatures

### 5.1 Model-Dependent Quantum-Field Signatures

Quantum-field radiation is not determined by the phrase “spacetime manipulation.” A calculation must specify the time-dependent metric or material boundary, quantum field, initial state, observer, and detector response. The laboratory and curved-spacetime effects below are established in their own regimes, but they do not supply a universal UAP spectrum.

**The Dynamical Casimir Effect (DCE).** Rapidly changing electromagnetic boundary conditions can mix field modes and produce correlated photons. Wilson et al. (2011) demonstrated microwave DCE radiation in a superconducting transmission line whose electrical boundary condition was deliberately modulated with a SQUID. [ref-087] Lähteenmäki et al. observed photon production in a microwave cavity containing a Josephson metamaterial. In these experiments the drive and mode structure shape the spectrum. [ref-088]

An Alcubierre bubble wall is a metric gradient, not automatically a conducting or reflecting electromagnetic boundary. The cited DCE papers study superconducting circuits or laser-driven refractive-index perturbations and do not derive microwave, terahertz, or X-ray emission from a warp metric. [ref-089]

**The Unruh effect.** In the Minkowski vacuum, an ideal detector undergoing uniform linear acceleration has a thermal response at temperature [ref-090]

$$T_{Unruh} = \frac{\hbar a}{2\pi c k_B}$$

Here $a$ is the detector's **proper** acceleration. If the scenario value of 5,370 g were sustained as uniform proper acceleration, our substitution would give ~2 × 10⁻¹⁶ K. The reported coordinate motion supplies no such detector history. A geodesic observer has $a=0$. [ref-091]

**Hawking-like radiation.** Hawking calculated particle emission for a collapsing spacetime with specified initial vacuum conditions. For a Schwarzschild black hole of mass $M$, the temperature at infinity is $T=\hbar c^3/(8\pi G M k_B)$. [ref-092] In a 1+1 dimensional model of superluminal bubble formation, Finazzi, Liberati and Barceló calculate Hawking-like flux and exponentially growing energy density near the white horizon. This result supplies no emission law for a subluminal bubble. [ref-093]

**Synthesis:** DCE, Unruh, and Hawking radiation involve different physical setups and observer/state dependence. Analogies among them can guide explicit calculations but do not establish that a hypothetical engine emits electromagnetic radiation, much less a unique broadband fingerprint. [ref-094]

### 5.2 Terahertz Radiation Analysis

We use 0.1–10 THz as a working interval. [Neu and Schmuttenmaer (2018)](https://doi.org/10.1063/1.5047659) describe laboratory time-domain spectroscopy and how usable bandwidth and noise vary with the apparatus. Their measurements do not describe the instruments deployed in the reported cases. [ref-095]

For a future observation, we would document the calibrated band and noise floor. An observation outside that band cannot constrain emission in it. None of the cited calculations predicts a preferential THz band or a detectable flux from a warp metric, including the trial shell of Section 9.8. [ref-096]

### 5.3 Biological Effects of Electromagnetic Radiation

DIRD #26 (Green) compares a documented occupational exposure with reports attributed to unusual encounters. The report opens with exposed antenna engineers, who form a separate comparison group. The historical catalog in Appendix A of the DIRD lists reports of burns, eye problems including transient blindness, nausea and disorientation. Counts of symptoms in a catalog cannot establish a common cause or an exposure rate. [ref-097]

The [ICNIRP low-frequency guidelines](https://doi.org/10.1097/HP.0b013e3181f06c86) describe nerve stimulation by induced electric fields. The [radiofrequency guidelines](https://doi.org/10.1097/HP.0000000000001210) discuss tissue heating. Applying either mechanism to a particular report requires exposure measurements. [ref-098]

**Assessment:** The symptoms are nonspecific and compatible with multiple thermal, ionizing, neurological, environmental, and unrelated causes. Without measured spectrum and dose, contemporaneous clinical records, timing, controls, and exclusion of alternatives, neither EM exposure nor UAP causation is established. ODNI's 2022 Annual Report on UAP stated that no UAP encounter had been confirmed to contribute directly to adverse health-related effects in observers. [ref-099]

### 5.4 Electronic Interference Mechanisms

ODNI (2021, p. 5) reports that aircraft systems processed radio-frequency energy in association with a small number of sightings. A temporal association leaves the emitter unidentified. [ref-100]

The ODNI passage provides no instrument logs establishing a failure mechanism. The biological case catalog in DIRD #26 is also insufficient to attribute an equipment malfunction to a particular field. [ref-101]

The circuit experiments and refractive-index calculations in Section 5.1 do not predict the field strength or exposure at a reported event. [ref-102] Electronic interference alone cannot distinguish those mechanisms from other causes.

**Assessment:** Reported electronic interference is compatible with several conventional causes, including electromagnetic fields, equipment faults, environmental conditions, and reporting error. Attribution requires synchronized field measurements and instrument diagnostics; compatibility alone is not evidence of a warp-related source.

---

## Section 6: Advanced Materials and Structural Analysis

### 6.1 Metamaterials

The electromagnetic response of a metamaterial depends on the geometry of its components and their material properties. Shvets reviews the field for aerospace applications. Veselago (1968) analysed a medium with simultaneously negative permittivity and permeability, predicting reversed Doppler and Cherenkov effects. [ref-103] Smith et al. (2000) reported a composite with both effective parameters negative over a microwave band. Shelby et al. (2001) measured negative refraction through a microwave prism. [ref-104]

Pendry (2000) calculated that an ideal slab with matched negative parameters could restore evanescent components of an image. The calculation and numerical example concern resolution under specified material conditions. [ref-105]

**Transformation optics.** Pendry, Schurig and Smith (2006) used a coordinate transformation to derive material parameters that redirect waves. [ref-106] For a smooth orientation-preserving map in Cartesian coordinates, we write the transformation law in tensor form

$$\varepsilon'^{ij} = [\det(\Lambda)]^{-1} \, \Lambda^i{}_k \, \Lambda^j{}_l \, \varepsilon^{kl}, \qquad \mu'^{ij} = [\det(\Lambda)]^{-1} \, \Lambda^i{}_k \, \Lambda^j{}_l \, \mu^{kl}$$

where $\Lambda^i{}_k = \partial x'^i / \partial x^k$ is the coordinate transformation Jacobian; for a cloak designed from free space (ε = μ = 1 in relative units), ε′ = μ′.

**Experimental limits.** Scattering from a cylinder was reduced at microwave frequencies. [Valentine et al. (2009)](https://doi.org/10.1038/nmat2461) recovered a near-flat reflection profile in a waveguide experiment. [Ergin et al. (2010)](https://doi.org/10.1126/science.1186351) reduced the visibility of a bump on a reflector in a three-dimensional optical experiment. Both results are specific to the tested conditions. Monticone and Alù (2016) quantified the trade-off between bandwidth and scattering reduction for passive linear cloaks, including planar and spherical examples. [ref-107]

**Relevance to UAP.** A demonstration in one geometry and frequency band cannot establish broadband optical invisibility for a freely moving vehicle.

### 6.2 Extreme-Strength Materials

Whatever the propulsion hypothesis, a vehicle's structure must carry the loads it actually experiences: proper acceleration during any non-geodesic phase, tidal (geodesic-deviation) stresses across its finite size even on a geodesic worldline (Key Judgment 3), and pressure and thermal loads wherever it interacts with air or water. Because none of these load cases is measured for UAP (Section 7.3), the figures below describe present materials capability, not a demonstrated requirement.

**Current state of the art:**

- **Carbon nanotubes (CNTs).** Bai et al. (2018) reported about 80 GPa tensile strength for centimetre-long bundles of ultralong CNTs, corresponding to 43 GPa engineering tensile strength. [ref-108] The two stresses use different areas for the same load. Supplementary Table S7 illustrates this distinction at successive points along a single loading curve.

- **Graphene.** Lee et al. (2008) inferred a breaking strength of 42 N/m and an in-plane stiffness of 340 N/m from nanoindentation of suspended monolayers. With a nominal thickness of 0.335 nm these correspond to an intrinsic strength of about 130 GPa and a Young's modulus of about 1 TPa. [ref-109]

- **Ideal strength.** [Nie et al. (2019)](https://doi.org/10.1038/s41467-019-13378-w) describe a tensile-strength scale of order E/10, where E is Young’s modulus. For E ≈ 1 TPa the estimate gives about 100 GPa. Graphene’s measured value of about 130 GPa illustrates why this scale cannot serve as a strict upper bound. [ref-110]

**Specific strength.** [Yu et al. (2000), Table 1, tube 5](https://utw10193.utweb.utexas.edu/Archive/RuoffsPDFs/85.pdf#page=2) report a breaking load of 1,340 nN. For the outer wall alone, dividing by $\pi D t$ with $D=20$ nm and $t=0.34$ nm gives 62.73 GPa, reported as 63 GPa. Assuming a wall density of 2,200 kg/m³ gives $63 \times 10^9 / 2200$ N·m/kg, or about 29,000 kN·m/kg. This example omits the mass of all inner walls, so it cannot describe a whole tube or fibre.

**From tubes to fibres.** [Takakura et al. (2019)](https://doi.org/10.1038/s41467-019-10959-7) measured 25–66 GPa in 16 individual single-walled nanotubes and cited theoretical strengths of 100–200 GPa for ideal tubes. Supplementary Table 2 gives the 16 central values. Assuming no grip slip, the rounded fracture point gives a secant modulus of 50 GPa / 0.05 ≈ 1.0 TPa. The authors’ separate linear fit gives 1.05 ± 0.08 TPa (Supplementary Fig. 2).

[Taylor et al. (2021)](https://doi.org/10.1016/j.carbon.2020.07.058) reported 4.2 GPa for a solution-spun CNT fibre. [Taylor’s updated thesis chapter](https://repository.rice.edu/bitstreams/1ef50c64-cd74-400c-b8d7-747066d18988/download#page=58) reports a nominal Weibull strength of 4.2 ± 0.15 GPa for 17 specimens from one spool. The maximum observed strength was 4.57 GPa (Fig. 4.5). These values describe different specimens and test conditions. They establish no general upper limit for fibres. [ref-111]

### 6.3 Bismuth-Magnesium Layered Materials

AARO commissioned tests of a layered alloy alleged to have come from a 1947 crash. The attribution remained unverified.

**AARO/ORNL analysis (contracted 2022; ORNL synopsis April 2024; AARO supplement July 2024):** The All-domain Anomaly Resolution Office contracted Oak Ridge National Laboratory to analyze the specimen — a single parent sample and three previously derived subsamples of the same material, made available through DEVCOM from February 2023. Key findings: [ref-112]

- The material is a magnesium alloy containing zinc, bismuth, lead, and trace elements
- The bismuth-rich layers are nanocrystalline/amorphous and co-located with lead in a ~1:1 ratio, not the pure single-crystalline bismuth layer postulated for a terahertz waveguide
- Multiple repeating Bi–Pb layers, rather than a single layer, would likely interfere with rather than enable waveguide function; magnesium and lead isotope ratios fall within terrestrial ranges
- ORNL found strong support for terrestrial manufacture

**Historical interpretation.** In its [July 2024 supplement](https://www.aaro.mil/Portals/136/PDFs/Information%20Papers/AAROs_Supplement_to_ORNLs_Analysis_of_a_Metallic_Specimen.pdf?ver=sz9XCNLG8heNHWXWQJiLgw%3D%3D), AARO compared the material with mid-20th-century magnesium-alloy research and suggested a test object, manufacturing product or byproduct, or component of an aerospace study. These are possibilities. The evidence does not identify a particular manufacturing process. [ref-113]

**Assessment:** ORNL assessed with high confidence that the tested specimen was manufactured terrestrially and found a bismuth THz-waveguide function highly unlikely. Claims of a non-terrestrial or advanced metamaterial function are not supported by the tested sample, while chain of custody and original purpose remain unresolved.

### 6.4 Subatomic Bonding Concepts

Could interactions below the atomic scale enhance bulk tensile strength? Testing this hypothesis requires a model of the material.

**Strong interaction.** Quantum chromodynamics (QCD) describes the interactions of quarks and gluons. Its coupling depends on the energy scale. At the Z boson mass, the [Particle Data Group](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf#page=39) gives $\alpha_s(m_Z^2)=0.1180\pm0.0009$ (Eq. 9.25). The PDG takes separate unweighted means of the two central values and of their uncertainties in Eqs. 9.23–9.24. This value cannot be extrapolated unchanged to low energies. [ref-114]

**Quark matter.** At zero chemical potential, [Aoki et al. (2006)](https://arxiv.org/pdf/hep-lat/0611014v1) found lattice evidence for a smooth crossover. [Bazavov et al. (2019)](https://arxiv.org/pdf/1812.08235v2#page=7) put the chiral crossover temperature at 156.5 ± 1.5 MeV. [Brookhaven](https://www.bnl.gov/newsroom/news.php?a=110303&lang=en) reports liquid-like behaviour in RHIC heavy-ion collisions. [CERN](https://home.cern/atlas-observes-top-quarks-lead-lead-collisions/) describes a characteristic quark–gluon plasma lifetime of order 10⁻²³ s in heavy-ion collisions. Researchers infer plasma properties from collision products. [ref-115]

**Hypotheses about dense matter.** Bodmer (1971) considered compact nuclei of lower energy than ordinary nuclei. Witten (1984) examined a cosmological scenario in which dense quark nuggets could survive only if their energy per baryon were below 938 MeV. [ref-116] Neither hypothesis establishes that such matter exists or can serve as a structural material.

**Relevance to materials.** A coupling constant alone cannot predict a material’s tensile strength. The strong coupling exceeds the [electromagnetic fine-structure constant](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45) (about 7.3 × 10⁻³ at low energy), but both are dimensionless and depend on the energy scale, so their ratio is not a ratio of material strengths. For Bodmer and Witten we read only the abstracts. Neither abstract says how such matter would carry a tensile load in a bulk material. [ref-117]

**Assessment:** While the strong force is **verified** physics, the concept of macroscopic materials bonded by subatomic forces is **speculative** with no known physical mechanism for realization.

---

## Section 7: Integrated Propulsion Model — Synthesis

### 7.1 How the Pieces Fit Together

The preceding sections do not establish a unified propulsion model. They identify the minimum calculations that any metric-engineering hypothesis would have to supply:

```
Calibrated observations with uncertainties
 ↓
Explicit target metric and formation history
 ↓
Conserved supporting stress-energy T_mu_nu
 ↓
├── Reference worldline and finite-body tidal loads
├── Matter coupling, shocks, heating, drag, and wake
├── Null-geodesic images for defined observers
├── Quantum-field state and model-specific radiation
└── Stability, control, shutdown, and environmental effects
```

General relativity already couples energy and momentum to curvature. What is missing is a physically realizable, conserved, stable, and controllable source with the required sign, anisotropy, gradients, and dynamics. Fusion power, a Casimir cavity, and a mathematical metric cannot simply be concatenated into an engine; each arrow above requires its own quantitative model.

### 7.2 Energy Budget Analysis

The energy required for a warp bubble of a given size, for example 10 meters, is not a single number. A budget must state the metric, speed profile, wall function and thickness, stress-energy definition, formation history, and desired observable effect.

Bobrick and Martire give an Earth-mass shell of radius 10 m as an example of a small clock-rate change. The mass is an illustrative input. [ref-118] Pfenning and Ford use a different geometry. For $R=100$ m and $v_b=1$, Eq. (28) in SI units gives $E/c^2=-c^2(R^2/\Delta+\Delta/12)/(12G)$. Using the unrounded thickness limit from Eq. (22) gives $E/c^2\lesssim-9.5\times10^{62}$ kg ($|E|\gtrsim8.5\times10^{79}$ J). With the 100 Planck lengths of Eq. (23) we obtain about $-6.9\times10^{62}$ kg. The published gram value in Eq. (29) converts to $-6.2\times10^{62}$ kg. The three coefficients agree only in scale. None is a local energy density. [ref-119]

**Assessment:** Strongly curved published examples can have fantastically large and/or negative source requirements, but no single number applies to all subluminal metrics. Energy claims depend on the model, so they cannot be converted directly into a required reactor size.

### 7.3 Constraint Classification

The table separates measured engineering limitations from theoretical consistency conditions:

| Requirement or claim | Current evidence | Appropriate classification |
|----------------------|------------------|----------------------------|
| Quantum-inequality wall bound in Pfenning–Ford | Order 100 Planck lengths at sampling fraction 0.1 and unit dimensionless speed | Model-dependent semiclassical constraint |
| Macroscopic negative stress-energy | Ideal Casimir plates give −4.33 J/m³ at 100 nm; no freely configurable macroscopic source demonstrated | Fundamental/source-realization problem |
| Compact fusion power | The NIF laser shots (Section 4) show target gain only. They do not demonstrate a mobile power plant. | Reactor engineering problem, not a demonstrated warp power chain |
| Extreme structural loading | Material strengths are measured, but UAP loads and tidal tensor are not | Load case undefined, so required and available strength cannot be compared |
| Optical metamaterial cloaking | Limited demonstrations with loss and bandwidth constraints | Materials and optical-engineering problem; passive broadband cloaking of large objects is additionally bounded by passivity and causality |
| THz coverage | Usable bandwidth varies by instrument | Instrumentation issue, not evidence for a propulsion signature |
| Controlled target stress-energy | No physically realizable source or formation/control model specified | Foundational source/configuration/control problem |

**1. Mathematical existence is not physical realization.** A solution of the Einstein equations can require stress-energy that violates classical energy conditions or semiclassical quantum bounds. This is qualitatively different from scaling a demonstrated device. [ref-120a]

**2. Past breakthroughs are not a forecast.** [Bardeen](https://www.nobelprize.org/uploads/2018/06/bardeen-lecture.pdf) describes the development of the point-contact transistor. [Bednorz and Müller](https://www.nobelprize.org/uploads/2018/06/bednorz-muller-lecture.pdf) recount their search for superconductivity in copper oxides. Neither history gives a basis for estimating whether a proposed metric will become realizable. [ref-120b]

**3. Casimir measurements do not define a warp-material roadmap.** They support boundary-dependent vacuum stress in specific geometries; they do not show how to store that stress or scale it up. [ref-120c]

### 7.4 The Fundamental Constraints

The principal constraints are as follows:

1. **Observational input:** Public UAP cases generally lack calibrated data and metadata sufficient to establish the target trajectory or signatures. **Confidence: High.**
2. **Source realization:** Strongly curved warp examples require enormous, anisotropic and often negative stress-energy; compatibility with quantum inequalities and stability is unresolved. **Confidence: High for published model requirements; low for generalization.**
3. **Formation and control:** A complete model must generate, move, stabilize and remove the source while satisfying conservation and causality. No demonstrated implementation exists. **Confidence: High.**
4. **Matter and field coupling:** Isolation, shock suppression, radiation and imaging are calculation outputs, not automatic properties of a metric. **Confidence: High.**
5. **Ordinary engineering:** Fusion, magnets, optical metamaterials and sensors have genuine engineering gaps, but progress in them does not by itself solve the source-realization problem. **Confidence: High.**

### 7.5 Assessment: What Is Physically Possible vs. What Is Claimed

| Aspect | Physics Status | Materials Barrier | UAP Claim Compatibility |
|--------|---------------|-------------------|------------------------|
| Zero proper acceleration | Valid for a selected geodesic; finite-body tides remain | Requires explicit metric and tidal bounds | **Conditional, not evidential** |
| Warp metric | Mathematical solutions exist | Physical source, formation, stability and control unresolved | **Not established as realizable** |
| No sonic boom | Not implied by a generic metric | Atmosphere–metric–vehicle interaction undefined | **Undetermined** |
| Transmedium travel | Not implied by a generic metric | Matter boundary and coupling undefined | **Undetermined** |
| Negative stress-energy | Idealized QFT states can be negative relative to a reference | Macroscopic configurable source not demonstrated; quantum bounds apply | **Model-dependent fundamental constraint** |
| Energy requirements | Depend strongly on metric and desired effect | Cannot be reduced to compact-fusion sizing | **Model-dependent** |
| Structural integrity | CNT/graphene strengths measured | Relevant inertial, pressure and tidal loads not measured | **Undetermined** |
| Metamaterial cloaking | Limited-frequency demonstrations exist | Optical bandwidth and loss remain | **Engineering research, not UAP evidence** |
| EM signatures | Require explicit quantum-field calculation | No universal DCE/THz prediction in the studies checked [ref-057c] | **Undetermined** |
| Biological effects | General exposure mechanisms known | Exposure and UAP causation unestablished | **Underdetermined** |

**Bottom line:** The present literature supports conditional calculations, not a coherent UAP propulsion architecture. No physically realizable and controlled source for the required metric has been demonstrated. Claimed acceleration, medium isolation, morphology, EM spectrum, and biological effects remain source-dependent or model-dependent rather than mutually confirming evidence.

---

## Section 8: Intelligence Gaps and Research Directions

### 8.1 Key Unknowns

The following represent the most significant gaps in our understanding:

1. **Can a physically admissible target stress-energy be realized and controlled?** Casimir experiments validate boundary-dependent vacuum stress in specific geometries but do not supply a configurable macroscopic source.

2. **Can warp-type transport be sourced by positive energy?** Fuchs et al. report a numerical energy-condition test and a direction-dependent light transit-time difference of about 7.6 ns for their shell. [ref-055a] A 2026 preprint disputes both the reading of the shift as transport and the first step of the shell construction. [ref-055b] Independent checks should specify observer families, asymptotic boundary conditions, clock readings and acceleration history.

3. **What is the actual electromagnetic spectrum of UAP?** High-quality, calibrated, multi-spectral sensor data from UAP encounters is almost nonexistent. Without this data, all propulsion hypotheses remain underdetermined.

4. **What metric and source are actually being proposed?** Without a target metric, conserved $T_{\mu\nu}$, formation history, and desired observable effect, there is no geometry-independent energy requirement to compare with fusion or any other source.

### 8.2 Recommended Observation Priorities

1. **Deploy calibrated, synchronized multi-sensor systems** with complete timing, geometry, environmental data, raw measurements, uncertainty budgets, and chain of custody. Add THz coverage where practical as one band among many. The studies reviewed here predict no specific emission frequency for a warp metric. Watters et al. (2023) set out instrument requirements for an observatory of this kind. Szydagis et al. (2025) report a one-week field campaign with several instruments. They label their results null so far, with one ambiguity unexplained, and propose 3σ for an ambiguity that merits further study and 5σ for declaring an anomaly. [ref-117a]

2. **Calibrate multi-spectral imaging** across the full EM spectrum (radio through gamma) for high-temporal-resolution observation.

3. **Define detector sensitivity before deployment.** Gravimeters or strain sensors are useful only when a candidate model predicts an amplitude, waveform, bandwidth, range, and background-discrimination criterion.

4. **Collect environmental samples under a preregistered protocol** with blanks, controls, custody records, and baseline distributions. Isotope anomalies alone would not identify fusion or a propulsion mechanism.

### 8.3 Promising Research Avenues

1. **Explicit quantum-field calculations:** For any proposed time-dependent metric, specify the field, state, boundary conditions, observer, spectrum, and flux before selecting a detector band. Laboratory DCE remains an independent quantum-electronics topic, not a validated proxy for warp propulsion.

2. **Modified gravity theories:** Frameworks beyond standard GR (e.g., f(R) gravity, scalar-tensor theories) may relax energy conditions for warp geometries. This is an active area of theoretical research.

3. **Compact fusion.** Compare net electrical output per unit of total system mass and the heat that the complete system must reject.

4. **Laboratory analogues.** Superconducting circuits and transformation optics probe electromagnetic fields under prescribed boundary conditions. Steinhauer (2016) reported correlations across an acoustic horizon in an atomic Bose–Einstein condensate. [Barceló et al.](https://arxiv.org/pdf/gr-qc/0505065v4#page=125) explain why the condensate’s equations of motion differ from Einstein’s field equations. [ref-121] None demonstrates a source for a propulsion metric in general relativity.

### 8.4 What Would Constitute Definitive Evidence

For a spacetime manipulation propulsion system:

1. **A preregistered, metric-specific prediction** of kinematics, curvature, matter coupling, and any quantum-field spectrum before an event
2. **Repeatable measurements** matching those quantitative predictions across independent, calibrated instruments with adequate sensitivity
3. **A physically characterized source** whose measured stress-energy and dynamics generate the predicted geometry while satisfying conservation and stated stability conditions
4. **Independent replication** with raw data, metadata, uncertainty propagation, and conventional alternatives tested

For establishing UAP as beyond-current-technology:

5. **Confirmed acceleration exceeding 1,000 g** by multiple independent, calibrated sensor systems (we chose this threshold; it is not a derived limit)
6. **Confirmed transmedium transition** observed simultaneously by above-surface and below-surface sensors
7. **Material recovery** with secure chain of custody and reproducible properties inconsistent with terrestrial processes (ORNL assessed the layered magnesium–bismuth specimen of Section 6.3 as terrestrially manufactured with high confidence, while its original purpose remains unresolved)

---

## Section 9: Mathematical and Relativistic Foundations for Anomalous Flight

### 9.1 Invariant Kinematics

Use signature $(-,+,+,+)$, $x^0=ct$ and $[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma$ in a coordinate basis. On a future timelike worldline parametrized by proper time $\tau$, define

$$
u^\mu = \frac{dx^\mu}{d\tau},\qquad
u_\mu u^\mu = -c^2,\qquad
a^\mu = u^\nu \nabla_\nu u^\mu.
$$

Metric compatibility gives $2u_\mu a^\mu=d(u_\mu u^\mu)/d\tau=0$. In the instantaneous rest frame $a^{\hat 0}=0$, so the magnitude measured by an ideal accelerometer is

$$
\alpha = \sqrt{a_\mu a^\mu}.
$$

A geodesic gives $\alpha=0$ even at large coordinate acceleration. Relative acceleration across a cabin requires a separate calculation. [ref-122]

### 9.2 A Minimal Metric Ansatz

Take $N>0$ as the lapse, $\beta^i$ as the dimensionless shift and $\gamma_{ij}$ as the positive definite spatial metric. Expanding $\gamma_{ij}(dx^i+c\beta^i dt)(dx^j+c\beta^j dt)$ and adding the normal term gives

$$
\begin{aligned}
ds^2 &= -(N^2-\gamma_{ij}\beta^i\beta^j)c^2dt^2\\
&\quad + 2\gamma_{ij}\beta^j c\,dt\,dx^i + \gamma_{ij}dx^i dx^j.
\end{aligned}
$$

The future unit normal has $n_\mu=(-N,0,0,0)$, $n^\mu=(1,-\beta^i)/N$ and $n_\mu n^\mu=-1$. Its observers have four-velocity $c n^\mu$, hence $dx^i/dt=-c\beta^i$ and $d\tau=N\,dt$. For the Alcubierre metric set $N=1$, $\gamma_{ij}=\delta_{ij}$ and $\beta^i=(-v_s f/c,0,0)$ with $v_s=dx_s/dt$. Substitution gives

$$
ds^2 = -c^2 dt^2 + (dx - v_s(t) f(r_s)\,dt)^2 + dy^2 + dz^2,
$$

$$
\begin{aligned}
r_s &= \sqrt{(x-x_s(t))^2+y^2+z^2},\\
f(r_s) &= \frac{\tanh[\sigma(r_s+R)]-\tanh[\sigma(r_s-R)]}
{2\tanh(\sigma R)}.
\end{aligned}
$$

Here $R>0$ is a radius and $\sigma>0$ an inverse length. Since $f(0)=1$, the centre follows the normal with $ds^2=-c^2dt^2$ for any smooth prescribed $v_s(t)$. Timelikeness alone says nothing about how to generate this geometry. [ref-123]

### 9.3 Stress-Energy as the Core Constraint

The prescribed metric fixes the required total stress-energy tensor through

$$
G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}.
$$

Set $\Lambda=0$ below. Let $D_i$ and ${}^{(3)}R$ denote the spatial covariant derivative and scalar curvature of $\gamma_{ij}$. Use $\beta_i=\gamma_{ij}\beta^j$, $\partial_0=c^{-1}\partial_t$ and the sign convention

$$
\begin{aligned}
K_{ij}&=\frac{D_i\beta_j+D_j\beta_i-\partial_0\gamma_{ij}}{2N},\\
K_{\mathrm{tr}}&=\gamma^{ij}K_{ij}.
\end{aligned}
$$

Define $\rho_E=T_{\mu\nu}n^\mu n^\nu$ and $j_i=-\gamma_i{}^\mu T_{\mu\nu}n^\nu$ using the spatial projector. Both have units of energy density. The physical momentum density is $j_i/c$. Project the field equation twice along $n$ and once each along $n$ and a spatial direction. The Gauss and Codazzi identities then give the [slice constraints](https://arxiv.org/pdf/gr-qc/0703035#page=60) (Gourgoulhon, Eqs. 4.63–4.66, with SI factors restored)

$$
\begin{aligned}
{}^{(3)}R+K_{\mathrm{tr}}^2-K_{ij}K^{ij}
 &=\frac{16\pi G}{c^4}\rho_E,\\
D_j K^j{}_i-D_i K_{\mathrm{tr}}
 &=\frac{8\pi G}{c^4}j_i.
\end{aligned}
$$

These constraints leave the spatial evolution equations to be checked. On the flat slices above write $b=\beta^x=-v_s f/c$. The only potentially nonzero entries are $K_{xx}=\partial_x b$ and $K_{xA}=K_{Ax}=\partial_A b/2$ for $A=y,z$. The longitudinal square cancels. Hence

$$
\begin{aligned}
K_{\mathrm{tr}}^2-K_{ij}K^{ij}
 &=-\tfrac12[(\partial_y b)^2+(\partial_z b)^2],\\
j_x&=\frac{c^4}{16\pi G}(\partial_y^2+\partial_z^2)b.
\end{aligned}
$$

For $r_s>0$, $\partial_A b=-(v_s/c)f'(r_s)x^A/r_s$, so

$$
\rho_E = -\frac{c^2 v_s^2}{32\pi G}\,\frac{y^2+z^2}{r_s^2}\left(\frac{df}{dr_s}\right)^2 \le 0.
$$

A nonzero speed and gradient off the axis give negative density even at subluminal speed. This single observer suffices to refute the weak energy condition (WEC), which demands nonnegative density for every timelike observer. The density vanishes on the axis and by continuity at the centre. Pfenning and Ford's thin-wall bound uses additional profile and sampling assumptions. [ref-124]

The central zero alone cannot establish the WEC. Differentiating the smooth profile gives $f''(0)=-2\sigma^2/\cosh^2(\sigma R)$. Each transverse second derivative of $f$ at the centre equals this radial value, giving $j_x=-c^3v_s f''(0)/(8\pi G)$. For finite positive $\sigma,R$ and $v_s\ne0$ this component is nonzero. An observer with unit timelike tangent $V=(n+w e_x)/\sqrt{1-w^2}$, with $e_x$ a unit spatial basis vector and $|w|<1$, measures at the centre

$$
T(V,V)=\frac{-2w j_x+w^2 T(e_x,e_x)}{1-w^2}.
$$

For finite stress, sufficiently small $w$ of the same sign as $j_x$ gives a negative result. This local calculation concerns the specified spherical profile. Santiago, Schuster and Visser derive a broader null energy condition violation for nontrivial Natário-class flows under their stated assumptions. [ref-125]

### 9.4 Conservative and Exotic Branches

We distinguish a subluminal branch seeking to satisfy energy conditions from an exotic branch permitting violations. Bobrick and Martire motivate the first. Fuchs et al. sampled observer directions and speeds for a constant-velocity shell. Finite sampling cannot cover all observers, and acceleration remains open. Fell and Heisenberg explicitly found local WEC violations despite nonnegative Eulerian density. [ref-126]

Barzegar, Buchert and Vigneron (2026, preprint) question the physical interpretation of the shift in the Fuchs construction. [ref-055b] A transport test must specify the payload and reference paths from one departure event to the same receiver worldline, fixing the exterior and endpoint clocks. Compare the two arrival readings on that receiver's clock. A shift component alone cannot determine which arrives first.

### 9.5 Dimensionless Control Parameters

For a stated length scale $R>0$, use the dimensionless groups

$$
\begin{aligned}
\beta_s &= \frac{v_s}{c},\qquad
\Sigma = \sigma R \sim \frac{R}{\Delta},\\
\mathcal{A} &= \frac{\alpha R}{c^2},\qquad
\mathcal{K} = K_{\max} R^4,\\
\Xi &= \frac{G|E|}{R c^4}.
\end{aligned}
$$

Here $\beta_s$ describes coordinate motion. For a thin wall $\Delta$ is a transition scale of order $1/\sigma$. The acceleration scale is $c^2/R$. For the Kretschmann scalar $K=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$ take $K_{\max}=\sup |K|$ on a stated domain. Its units are inverse length to the fourth power. This scalar alone cannot bound tides for unspecified observers. For $\Xi$ specify the energy, slice and frame. Integrating $\rho_E$ over a slice need not give the ADM energy. For $\alpha>0$ we also define

$$
\Gamma_{\mathrm{rel}} = \frac{a_{\mathrm{app}}}{\alpha}.
$$

Use the coordinate acceleration magnitude $a_{\mathrm{app}}$ in a specified chart, with a stated time coordinate and observation protocol. In flat spacetime let $x'=x-a_0 t^2/2$ with constant $a_0$ and unchanged $t$. Then $d^2x'/dt^2=d^2x/dt^2-a_0$, while $\alpha$ is unchanged. Thus even a large ratio need not indicate curvature. When $\alpha=0$ and $a_{\mathrm{app}}>0$, report $\alpha/a_{\mathrm{app}}=0$. If both vanish, neither ratio is defined. [ref-127]

### 9.6 Implication for the UAP Question

A candidate must supply timelike paths, bounds on proper acceleration and tides, a conserved source and explicit energy conditions. To test an arrival claim, specify permitted parameters, clock errors and a rejection rule before measuring the arrival difference. An admissible trajectory alone leaves the event and the mechanism undetermined. [ref-127]

### 9.7 An Exploratory Model of Layered Field-Shell Transport

**Exploratory supplement (Sections 9.7–9.10).** The preceding assessment stands independently of this example. We list Fowler's *The Watchers II* as narrative background. [ref-128] The ideas for the model come from our own unpublished compilation of narrative accounts. We cannot trace individual descriptions in it to specific pages of Fowler's book. NASA's calibration and metadata requirements explain why such accounts cannot determine model parameters. [ref-129]

We test a subluminal core inside a single shell. A second, outer shell would require separate boundary data. Work in a chart inertial at spatial infinity with $x^0=ct$ and $\Lambda=0$. Let $X^i(t)$ be the prescribed centre and a dot denote $d/dt$. In the core we seek

$$
\begin{aligned}
q^i &= x^i-X^i(t),\qquad U^i=\dot X^i/c,\\
N &\approx N_0,\quad \gamma_{ij}\approx\delta_{ij},\quad
\beta^i\approx B^i(t).
\end{aligned}
$$

Here $N_0>0$ is constant. Small deviations of the metric do not bound its derivatives. Projecting the derivative of $n_\mu=-N\partial_\mu x^0$ onto a slice and using $n^\mu n_\mu=-1$ gives the normal observer's [proper acceleration](https://arxiv.org/pdf/gr-qc/0703035#page=44),

$$
a_i=c^2 n^\mu\nabla_\mu n_i=c^2 D_i\ln N.
$$

A spatially constant lapse makes these observers geodesic. Keeping one of them at the centre requires a separate velocity condition. We use the shell constructions of Bobrick and Martire and Fuchs et al. only as motivation. [ref-130]

**Source test.** We propose five sectors for bookkeeping. They represent electromagnetic fields, plasma, shell material, the interior medium and a possible renormalized vacuum term. With $a$ labelling a sector and $Q_a^\nu$ its exchange with the others, require

$$
\begin{aligned}
T^{\mathrm{req}}_{\mu\nu}&=\frac{c^4}{8\pi G}G_{\mu\nu},\\
T^{\mathrm{eff}}_{\mu\nu}&=\sum_a T^{(a)}_{\mu\nu},\qquad
\nabla_\mu T_{(a)}^{\mu\nu}=Q_a^\nu,\\
\sum_a Q_a^\nu&=0,\qquad T^{\mathrm{eff}}_{\mu\nu}=T^{\mathrm{req}}_{\mu\nu}.
\end{aligned}
$$

The contracted Bianchi identity $\nabla_\mu G^{\mu\nu}=0$ conserves the required tensor automatically. It supplies no constitutive laws for these sectors. A candidate must specify their equations and initial data, avoid counting interaction energy twice, reproduce all ten symmetric components and account for boundary fluxes. Passing the four constraints alone leaves the spatial evolution equations and stability to be checked. No such matter solution is supplied here.

We drew two analogies from our unpublished compilation. Silence might suggest testing acoustic transmission, and a sensation of suspension might suggest free fall. Readers cannot check the compilation. We infer no frequency, measured parameter or common cause from these analogies. [ref-131]

### 9.8 A Trial Geometry for a Spheroidal Shell

**Geometry and domain.** We choose the aspect ratio as a free input. [ref-132] An apparent outline also depends on the observer and light propagation (Section 3.3.1). The shape is oblate for $\varepsilon<1$, spherical for $\varepsilon=1$ and prolate for $\varepsilon>1$. Use fixed positive semiaxes and define

$$
\begin{aligned}
\chi^2 &=\sum_i d_i(q^i)^2,\qquad \varepsilon=R_z/R_\perp>0,\\
d_x&=d_y=R_\perp^{-2},\qquad d_z=R_z^{-2}.
\end{aligned}
$$

For finite $\Sigma>0$, the hyperbolic addition identities give

$$
\begin{aligned}
f(\chi) &= \frac{\tanh[\Sigma(\chi+1)]-\tanh[\Sigma(\chi-1)]}{2\tanh\Sigma}\\
&=\frac{1+\cosh(2\Sigma)}{\cosh(2\Sigma\chi)+\cosh(2\Sigma)}.
\end{aligned}
$$

This even profile has $0<f\le1$ and $f(0)=1$. We use this two-sided form because the one-sided taper $[1-\tanh(\Sigma(\chi-1))]/2$ has nonzero slope at zero, so $\chi=|q^x|/R_\perp$ on the equatorial axis gives a cusp. For $\Sigma\gg1$ the equatorial and polar transition scales are $R_\perp/\Sigma$ and $R_z/\Sigma$ in coordinates. Proper thickness requires the spatial metric. Building on the notation in [ref-133], we propose

$$
\begin{aligned}
N &= 1+(N_0-1)f,\qquad \beta^i=B^i(t)f,\\
\gamma_{ij}&=\delta_{ij}+4h_{ij}f(1-f).
\end{aligned}
$$

Take smooth $X,B$ and a constant symmetric $h$ with eigenvalues greater than $-1$. The multiplier $4f(1-f)$ lies in $[0,1]$, so $\gamma$ is uniformly positive definite. The lapse lies between $1$ and $N_0$ and $\det g=-N^2\det\gamma$ in the $x^0$ convention. This gives Lorentzian signature and a timelike gradient of the time function.

On a fixed core $\chi\le\chi_c<1$, monotonicity gives $\eta=1-f(\chi_c)$ as an upper bound on $1-f$. Thus $|N-N_0|\le |1-N_0|\eta$, $\|\beta-B\|\le\|B\|\eta$ and $\|\gamma-\delta\|_2\le4\|h\|_2\eta$. These component bounds make the approximations in Section 9.7 testable in the chosen chart.

**Motion.** Substituting $dx^i=dq^i+U^i dx^0$ gives the shift in the moving chart and the normal flow there,

$$
\beta_{\mathrm{com}}^i=B^i f+U^i,\qquad
\frac{dq^i}{dt}=-c(B^i f+U^i).
$$

The central normal follows the centre exactly if $B=-U$ throughout. It then has zero proper acceleration by reflection symmetry of $N$. Other normals can drift. A point at fixed $q$ is timelike only if $\gamma_{ij}(U^i+\beta^i)(U^j+\beta^j)<N^2$. A surface $\chi=\chi_b>0$ can have tangential slip. With $m_i=\partial_i\chi$, its normal covector is $(-U^i m_i,m_i)$ in the exterior chart. Its world tube is timelike precisely when

$$
\gamma^{ij}m_i m_j-\frac{[(U^i+\beta^i)m_i]^2}{N^2}>0.
$$

Neither condition follows from $|U|<1$ alone. The shift in moving coordinates tends to $U$ at infinity. We evaluate asymptotic charges in the original chart.

**Local curvature.** At the centre the even profile gives, with no sum over repeated component labels in the derivative formulas,

$$
\begin{aligned}
\mathcal C&=\frac{\Sigma^2}{\cosh^2\Sigma},\quad f=1-\mathcal C\chi^2+O(\chi^4),\\
f_{,ij}(0)&=-2\mathcal C d_i\delta_{ij},\\
\gamma_{ij,kl}(0)&=8\mathcal C h_{ij}d_k\delta_{kl}.
\end{aligned}
$$

Here commas denote spatial derivatives. All first spatial derivatives vanish there, as does $\partial_0\gamma$, so $K_{ij}=0$. With $G_{nn}=G_{\mu\nu}n^\mu n^\nu$, the spatial Riemann tensor in these locally Cartesian coordinates and the Hamiltonian constraint give, for distinct $i,j,k$,

$$
\begin{aligned}
{}^{(3)}R_{ijij}&=-4\mathcal C(d_i h_{jj}+d_j h_{ii}),\\
{}^{(3)}R_{ikjk}&=-4\mathcal C d_k h_{ij},\\
G_{nn}&=\tfrac12{}^{(3)}R
=\sum_{i<j}{}^{(3)}R_{ijij}.
\end{aligned}
$$

Thus for $h_{ij}=h_*\delta_{ij}$, $G_{nn}=-8\mathcal C h_*\sum_i d_i$. Any $h_*>0$ violates the weak energy condition (WEC) at the centre, independently of the exterior. The choice $h_*<0$ passes only this one density test.

On the central normal with $B=-U$ use the orthonormal spatial axes in the moving chart. The moving shift is $U(1-f)=O(\chi^2)$, the spatial metric is stationary there, and mixed time and space derivatives of the shift vanish at the origin. The time-time metric component is $-N^2+O(\chi^4)$. Hence $R_{0i0j}=N_0 N_{,ij}$ there. In the frame of Section 9.9 this yields

$$
\mathsf E_{ij}(0)=\frac{N_{,ij}(0)}{N_0}
=\frac{2\mathcal C(1-N_0)}{N_0}d_i\delta_{ij}.
$$

Zero central proper acceleration therefore leaves a calculable tidal signal. For flat slices ($h=0$), Section 9.3 also generalizes to an arbitrary lapse and shift amplitude $B$ with Euclidean spatial products,

$$
G_{nn}=-\frac{|B|^2|\nabla f|^2-(B\cdot\nabla f)^2}{4N^2}.
$$

Indeed $K_{ij}=(B_i f_{,j}+B_j f_{,i})/(2N)$. At nonzero $B$ any nonparallel gradient gives negative density. The unit-lapse case also falls under the restrictions in [ref-125].

**A global obstruction.** Extend these data smoothly over each complete, boundaryless $\mathbb R^3$ slice. At fixed time $\chi\ge |q|/\max(R_\perp,R_z)$. The profile and its derivatives decay exponentially with $r=|x|$, as do $\gamma-\delta$ and $K_{ij}$, including the term from translation. In the asymptotic chart the ADM integrals in SI units are [ref-133a]

$$
\begin{aligned}
E_{\mathrm{ADM}}&=\frac{c^4}{16\pi G}\lim_{r\to\infty}
\oint_{S_r}(\partial_j\gamma_{ij}-\partial_i\gamma_{jj})\,dS^i,\\
P_i&=\frac{c^3}{8\pi G}\lim_{r\to\infty}
\oint_{S_r}(K_{ij}-K_{\mathrm{tr}}\gamma_{ij})\,dS^j.
\end{aligned}
$$

Both vanish since the area grows as $r^2$. This is a boundary calculation. It does not imply vanishing local curvature or density.

Now require the total stress tensor to satisfy the dominant energy condition (DEC) at every point throughout an open time interval. For every future timelike $v$, the energy current $-T^\mu{}_\nu v^\nu$ must vanish or be future causal. In particular $\rho_E\ge\|j\|_\gamma$ on each slice in the units of Section 9.3. The data are smooth, uniformly comparable to Euclidean space, asymptotically flat with integrable sources, and $K_{\mathrm{tr}}=O(r^{-s})$ for any $s>2$. With $E_{\mathrm{ADM}}=c|P|=0$, [Huang and Lee, Corollary 4](https://arxiv.org/pdf/1706.03732v3#page=2) implies a Minkowski embedding of the initial data with their second fundamental form. This is an assertion about the data on a slice.

At the centre $K_{ij}=0$, so the [Gauss equation](https://arxiv.org/pdf/gr-qc/0703035#page=35) would force every spatial curvature component there to vanish. The mixed components above require all off-diagonal $h_{ij}=0$. The three pair sums $h_{ii}/d_i+h_{jj}/d_j=0$ then force all three diagonal entries to vanish. With $h=0$ the negative-density test forces $B=0$ at every time. For this remaining lapse-only metric, direct contraction gives $G_{nn}=G_{ni}=0$ and

$$
G_{ij}=\frac{\delta_{ij}\nabla^2N-\partial_i\partial_j N}{N}.
$$

At zero density and flux, any nonzero principal stress would give an observer boosted along that axis a spacelike energy current, violating the spacetime DEC. At the centre the two transverse second derivatives in each diagonal entry have the same sign unless $N_0=1$. Thus **only the flat geometry satisfies the DEC everywhere in this global family**. A coordinate choice of $X(t)$ in that limit produces no shell.

This deduction uses a specific smooth global profile and the DEC. It leaves open other exteriors, weaker source conditions and different profiles. To seek the positive ADM mass reported by Fuchs et al. one must change the exterior. [ref-055a] For a local patch with a timelike boundary, [match the induced metric](https://arxiv.org/pdf/gr-qc/0402099#page=12) and match the boundary extrinsic curvature or supply the surface stress fixed by its jump. Local violations inside a retained patch persist. We supply no matched solution, formation mechanism or stability proof.

**Reproducibility check.** In a synthetic example take $R_\perp=2$ m, $R_z=1$ m, $\Sigma=2$, $N_0=0.9$, $h_*=0.1$ and $X=0.2ct\,\mathbf e_x$ with $B=-U$. Computing the four-dimensional curvature in the exterior chart and using the constraints in the moving chart give $G_{nn}=-0.339124$ at the centre and $+0.500846$ at $q=(1.2,0,0.8)$ m on $\chi=1$, both in $\mathrm{m}^{-2}$. The central $\mathsf E_{zz}$ is $0.062801$ $\mathrm{m}^{-2}$. For the null vector $k=n+e_x$ with unit spatial leg $e_x$, $g(k,k)=0$ removes the trace term. The separate central contraction $G_{\mu\nu}k^\mu k^\nu=-0.276323$ $\mathrm{m}^{-2}$ directly violates the null energy condition (NEC). WEC failure alone would not imply this. These values test the implementation. They do not fit a reported event.

![Oblate profile and a separate spherical energy-density section with a zero on the axis](../../latex/figures/shell.png)

Two distinct examples at $\Sigma=6$ in the $y=0$ plane with the centre at the origin. (A) Oblate profile with $\varepsilon=0.55$. The contour marks $\chi=1$. (B) Normalized Eulerian energy density of the spherical Alcubierre example in Section 9.3 for nonzero speed. It vanishes on the dashed axis. Panel B gives no source for panel A.

**Several centres.** Let $f_a$ be the profile above about a centre $q_a$ with the same semiaxes and sharpness, and set $f=1-\prod_a(1-f_a)$ for any finite set of distinct centres that share the displacement $X(t)$. We insert this one function in the full ansatz and recompute the curvature. We do not add metrics. Since $0<f\le1$ and $f$ decays exponentially, the signature argument holds and both ADM integrals vanish. At each centre $f=1$ and $\nabla f=0$, and the Hessian of $f$ is that of a single bubble multiplied by $P_a=\prod_{b\ne a}[1-f_b(q_a)]>0$. Replacing $\mathcal C$ by $\mathcal C P_a$ repeats the central argument for $h$ and the lapse. The shift must vanish because $f$ decays in every direction and its gradient cannot be parallel to one fixed vector everywhere. Only flat geometry therefore satisfies the DEC everywhere, for any finite number and arrangement of centres.

**Traced outlines.** Take $B=U=0$, $\Sigma=6$, $h_{ij}=h_*\delta_{ij}$ and spherical bubbles of radius $r$. Put $A=1+4h_*f(1-f)$. Light then follows the optical index $n=\sqrt{A}/N$. We integrate null rays from a distant observer on the $z$ axis to their first crossing of the plane of the centres, where we place a thin craft. The outlines are therefore primary images. For $N_0=0.5$ some rays turn back and reach the rear face, which adds outer images that we do not draw. Panels A to F place one, two, three, four, five and seven bubbles around a round, cigar, triangular or V-shaped craft. These crafts keep their general form but change in apparent size. In panel A the disc of radius $0.7r$ appears with radius $1.00r$ for $N_0=0.5$ and $0.45r$ for $N_0=1.5$. Three centres can surround a triangle, a disc or a boomerang (panels C, G and H), and boomerangs also fit five or seven centres (panels E and F). The number of bubbles is an input here, not a result. For a disc of radius $0.95r$ inside three bubbles with $h_*=0$ and $N_0=1.5$, the image edge lies $0.92r$ from the middle towards a centre and $0.77r$ away from it, a rounded triangle. With $N_0=0.5$ these distances are $1.03r$ and $1.19r$, which reverses the triangle. With $N_0=0.9$ and $h_*=0.1$ they are $0.96r$ and $1.01r$, close to the true disc.

**What the examples cost.** For $K_{ij}=0$ and $\psi^4=A$, $G_{nn}=-4\psi^{-5}\nabla^2\psi$ and the integral of $\psi^5G_{nn}$ over coordinate space is zero. In these static examples any nonzero $h_*$ therefore gives negative energy density somewhere (panel I). For three bubbles with $h_*=0.1$ the minimum is $G_{nn}\approx-2.93/r^2$, or about $-1.4\times10^{41}$ $\mathrm{J/m^3}$ at $r=10$ m. The cases with $h_*=0$ have zero normal density but violate the DEC through their stresses. Light emitted at rest in a core reaches a distant static observer with its frequency multiplied by nearly $N_0$, so the strong image changes imply shifts by factors near $1.5$ or $0.5$ for emitted light. Reflected light from distant static sources would show no net shift. A calibrated spectrum of emitted light could test such a case. These parameters are chosen for illustration. We include no motion, atmosphere or matter source, and no report is fitted.

<a id="shape-figure"></a>

![Outlines of craft inside one to seven bubbles, traced images and normal curvature](../../latex/figures/multicentre.png)

Static examples at $\Sigma=6$. Shading and the thin solid contour show $f$ and $f=1/2$. Dashed lines are the assumed craft outlines. Blue and orange lines are the primary traced images for $N_0=0.5$ and $N_0=1.5$ with $h_*=0$. (A) One centre, round craft of radius $0.7r$. (B) Two centres $1.5r$ apart, cigar-shaped craft of length $2.6r$ and width $0.8r$. (C) Three centres $1.5r$ apart, triangular craft of side $2.2r$. (D) Four centres, three of them $2.2r$ apart and one in the middle, triangular craft of side $2.8r$. (E, F) Five and seven centres spaced $0.9r$ along arms that open at $100^\circ$, V-shaped craft of half-width $0.35r$. (G) The centres of C with a round craft of radius $0.95r$. (H) Three centres spaced $1.5r$ along the same arms, with a V-shaped craft of the same half-width. (I) $r^2G_{nn}$ in the plane of the centres for the arrangement in C with $h_*=0.1$. Blue there marks negative energy density.

**Shape trade-offs with thin walls.** The family above fixes no shape. As a separate exercise, we ask which outlines would cost least to move, turn fastest and hold the most volume. Take flat slices, unit lapse and a divergence-free shift that is uniform inside the craft and vanishes outside a wall of uniform thickness $D$. This class differs from the global family above. Its normal energy density is nowhere positive, and it is negative somewhere in the wall whenever the bubble moves, so the class violates the WEC. For a sphere with interior radius $R$ and speed $v$, [Bolívar et al. (2026, preprint, arXiv:2609.36211)](https://arxiv.org/abs/2609.36211) derive the smallest possible amount of negative energy. [ref-133b] Here $E$ is the volume integral of the energy density measured by the normal observers. It depends on the slicing and is not the ADM energy. For $D\ll R$ its magnitude is $|E|=c^4(v/c)^2R^4/(4GD^3)$. We extend that limit to other shapes. The flow displaced by the moving interior must return through the wall. Let the vector $q$ be the flow along the wall, summed over the wall thickness, per unit width of surface and at unit speed. Its surface divergence must equal the normal component of the direction of motion. A parabolic flow profile across the wall then gives $|E|\simeq\kappa\min\int|q|^2\,dA$ with $\kappa=3c^4(v/c)^2/(8\pi GD^3)$. The minimum is taken over all flows $q$ that meet this condition. This returns the published constant for the sphere. For motion along the axis of a spheroid, the integral is $\frac14\int\rho^2\,dA$, where $\rho$ is the distance from the axis. Below, the cost of moving a shape means $|E|$ at a given speed. The estimate requires $D$ to be much smaller than every radius of curvature.

**One bubble.** The table compares spheroids of equal volume and equal wall thickness by their axis ratio $\varepsilon$. A disc is cheapest to move edge-on and a cigar is cheapest to move lengthwise. Control measures how fast a shape can start to turn. It is the largest available torque divided by the moment of inertia, for a body of uniform density. We compute it about both axes perpendicular to the thrust and keep the smaller value. We assume that thrust points in one direction, perpendicular to the face of the disc or to the long axis of the cigar. Every unit of volume can supply the same maximum thrust. To turn, the craft uses the thrust in one half of its volume and leaves the other half off. For a disc the control relative to a sphere is $2\varepsilon^{1/3}/(1+\varepsilon^2)$, with its maximum $1.275$ at $\varepsilon=1/\sqrt5\approx0.447$. For a cigar the maximum is $1.058$ at $\varepsilon=\sqrt2$. This advantage depends on the thrust rule. If thrust may point in any direction, the sphere has the best control in the table and the disc with $\varepsilon=0.447$ falls to $0.76$. With a thin wall, cost alone selects no shape, since it keeps falling as a disc flattens or a cigar lengthens. If the wall is unbounded instead, the cost is proportional to Stokes drag. A cigar with $\varepsilon=2$ then saves only about $4\%$. A mildly flattened disc saves about $1\%$ at most, and a disc flatter than about $\varepsilon=0.5$ costs more than a sphere.

| Shape and axis ratio | Cost, thin wall | Cost, unbounded wall | Control |
|---|---|---|---|
| Disc, 0.2 | 0.47 | 1.13 | 1.12 |
| Disc, 0.447 | 0.73 | 1.01 | 1.27 |
| Sphere, 1 | 1 | 1 | 1 |
| Cigar, 2 | 0.73 | 0.96 | 1.01 |
| Cigar, 5 | 0.52 | 1.04 | 0.66 |

Values relative to a sphere of equal volume and wall thickness. Costs use the cheapest direction of motion. Lower cost and higher control are better.

**Splitting one bubble.** Splitting one sphere into $n$ separate spheres of the same total volume and wall thickness multiplies the thin-wall cost by $n^{-1/3}$. The gain fades for thicker walls. From the exact finite-wall result at $D=R/2$, with $R$ the radius of the single sphere, two bubbles cost $0.98$ and seven cost $1.06$ times as much as one. In the thin-wall limit a single sufficiently flat or long bubble gives the same saving, although it needs a thinner wall because its edge or tips curve more sharply. Cost therefore does not explain why there would be several bubbles.

**Arrangements of bubbles.** We also ranked connected planar arrangements of three to seven overlapping bubbles, each of radius $r$, and compared only arrangements with the same number. The candidates were all connected sets on a triangular lattice, regular rings, and symmetric vees with three, five or seven bubbles and openings of $60^\circ$ to $150^\circ$ in steps of $10^\circ$. The three criteria were inverse cost in the cheapest direction, control under the thrust rule for a single bubble, with thrust perpendicular to the plane and only the half of the volume farthest to one side thrusting, and enclosed volume. Each score is the product of the three values raised to weights that add up to one. We stepped the weights evenly through all combinations and recorded the share for which each arrangement came first. With three bubbles $1.5r$ apart the triangle leads for $51\%$ of the combinations and the straight line for $36\%$. The triangle also leads at $1.7r$, with $51\%$. At $1.3r$ it is nearly tied with the line, at $42\%$ and $41\%$, and at $1.2r$ the line leads. Vees of $70^\circ$ to $90^\circ$, which are close to a triangle, together take $13\%$ to $22\%$ at the three wider spacings. All vees of $100^\circ$ or more together stay below $1\%$ there. For four to seven bubbles $1.5r$ apart a ring or a hexagon with a central bubble leads, the line keeps $16\%$ to $30\%$, and for seven bubbles an open arc takes $36\%$. A triangle with a fourth bubble in the middle receives $4\%$. In this model a moderately flat disc gains in both cost and control. A cigar much longer than twice its width saves more only by losing control. Three bubbles favour a triangle unless they overlap strongly. A wide boomerang has no distinct advantage under this thrust rule.

**Limits of the comparison.** These are rankings under chosen assumptions. They do not derive the reported shapes and do not support any report. Overlapping bubbles meet in sharp creases, where the thin-wall condition fails, so their costs are rough estimates. Each share is an average over eight shifts of the numerical mesh. Single shifts differ by a few percentage points, and by more than ten for the triangle and the vees at $1.7r$. The thrust rule has no known physical basis. It gives no torque about the thrust axis, and it describes steering, not propulsion. Two choices were made after seeing results. In an earlier comparison we also required control to survive the loss of one bubble, and we dropped that requirement afterwards. We then fixed the three criteria, and at first gave every bubble the same thrust at its centre. We replaced this with thrust spread through the volume, to match the rule for a single bubble. The replacement matters. With thrust at the centres, a straight line cannot turn about its own axis and leads for only $4\%$. Vees of $150^\circ$ then lead for $16\%$ to $20\%$ with five bubbles and $7\%$ to $12\%$ with seven, at spacings from $1.3r$ to $1.7r$. With three bubbles, vees of $100^\circ$ or more together take $23\%$ to $44\%$, and at $1.7r$ a vee of $70^\circ$ leads instead of the triangle. The finding on wide boomerangs therefore depends on the thrust rule. The wall thickness is a free parameter, so the model predicts neither a best flatness nor a number of bubbles. The energies are also prohibitive. With the exact finite-wall coefficient, a sphere with $R=10$ m, $D=1$ m and $v=3$ km/s needs about $-3.7\times10^{37}$ J. The thin-wall formula gives $-3.0\times10^{37}$ J. Acceleration, stability, atmosphere and matter are not included.

### 9.9 Tidal and Electromagnetic Constraints

**Relative acceleration.** Let $u$ and $\xi$ be commuting tangent and separation fields of a timelike geodesic family. With $[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma$, torsion freedom and $\nabla_u u=0$ give $\nabla_u\nabla_u\xi=[\nabla_u,\nabla_\xi]u$. In a parallel-transported orthonormal frame with $e_{\hat{0}}=u/c$, exchanging the last two curvature indices gives the minus sign in the [linear deviation equation](https://arxiv.org/pdf/gr-qc/9712019#page=94).

$$
\frac{D^2 \xi^{\hat{i}}}{d\tau^2} = -c^2 R^{\hat{i}}{}_{\hat{0}\hat{j}\hat{0}}\,\xi^{\hat{j}}.
$$

The tidal matrix $\mathsf{E}_{ij}=R_{\hat{0}\hat{i}\hat{0}\hat{j}}$ is symmetric by pair exchange. For each specified freely falling observer, $\|\mathsf{E}\xi\|_2\le\|\mathsf{E}\|_2\|\xi\|_2$, where $\|\mathsf{E}\|_2$ is the largest absolute eigenvalue. Bound the spatial separation by $L_c$ throughout the sampled region and duration $\mathcal W$. The linear relative acceleration and its dimensionless bound then satisfy

$$
\Delta a_{\mathrm{tidal}} \le c^2 L_c \sup_{\mathcal W}\|\mathsf{E}\|_2.
$$

$$
\Theta = \frac{c^2 L_c}{g_\oplus}\sup_{\mathcal W}\|\mathsf{E}\|_2.
$$

Here $g_\oplus$ is standard gravity. A small $\Theta$ limits only this contribution. A large upper bound need not be attained. To test a predicted signal, specify the separation, orientation and waveform, bound higher-order terms and account for support forces, rotation and exposure time. [ref-134]

**Induction.** Use a stationary, single-turn loop in a small laboratory where curvature and frame corrections are negligible. With a fixed oriented surface $S$ and local laboratory time $t_\ell$, [Faraday's law](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/cha10faraday_law.pdf#page=3) gives

$$
\mathcal{E}_{\mathrm{ind}} = -\frac{d\Phi_B}{dt_\ell}, \qquad
\Phi_B = \int_S \mathbf{B}\cdot d\mathbf{A}.
$$

For a planar loop of area $A$ and uniform applied field $B_p\cos(\omega t_\ell)$ along a fixed direction at angle $\theta$ to the normal, neglect self-fields. Differentiating $\Phi_B=A B_p\cos\theta\cos(\omega t_\ell)$ gives

$$
\mathcal{E}_{\mathrm{ind}} = A B_p\omega\cos\theta\sin(\omega t_\ell).
$$

A static field or $\theta=\pi/2$ gives a null control. For a positive peak threshold referred to the loop input, define

$$
\Pi_{\mathrm{EMI}} = \frac{\max_{t_\ell\in I}|\mathcal{E}_{\mathrm{ind}}|}{\mathcal{E}_{\mathrm{crit}}}.
$$

Fix the window $I$, waveform, bandwidth and circuit transfer function before calibrating the threshold. The induced emf need not equal the terminal voltage. The metric supplies neither a field waveform nor a prediction of interference, sound or light.

### 9.10 Clock Comparisons and Reported Time Gaps

**Clocks.** For each clock $a$ (interior or reference), substitute its path into $ds^2=-c^2d\tau_a^2$. In the chart of Section 9.8 with $t$ normalized at infinity, set $w_a^i=\dot x_a^i/c+\beta^i$. The [rate along a timelike path](https://arxiv.org/pdf/gr-qc/0703035#page=77) is

$$
\lambda_a = \frac{d\tau_a}{dt} = \sqrt{N^2-\gamma_{ij}w_a^i w_a^j}>0.
$$

Evaluate the fields on each path. Only normal motion ($w_a^i=0$) gives $\lambda_a=N$. Compare elapsed proper times between specified events. For endpoints paired at common $t_1,t_2$ by a fixed protocol,

$$
\begin{aligned}
\Delta t_{\mathrm{geom}} &= \Delta\tau_{\mathrm{ref}}-\Delta\tau_{\mathrm{in}} \\
&= \int_{t_1}^{t_2}(\lambda_{\mathrm{ref}}-\lambda_{\mathrm{in}})\,dt.
\end{aligned}
$$

The rates depend on the chart. The proper intervals for fixed endpoints are invariant. Specify clock paths and either common departure and reunion or a calibrated [two-way link](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=911076) with delay, asymmetry, motion and drift corrections. A coordinate lapse alone is insufficient.

**Static example.** Fix the centre and set $\beta^i=0$, $h_{ij}=0$. Hold the clocks at $\chi=0$ and $\chi_r=2$. The outer clock requires support. Compare them by a reciprocal link in the static frame. With $\delta=1-N_0$ and $f_r=f(\chi_r)$, their rates are $1-\delta$ and $1-\delta f_r$. Eliminating the common coordinate duration gives

$$
\Delta t_{\mathrm{geom}} = \Delta\tau_{\mathrm{ref}}\,
\frac{\delta(1-f_r)}{1-\delta f_r}.
$$

For $R_\perp=2$ m, $R_z=1$ m, $\Sigma=6$, $\delta=10^{-6}$ and $\Delta\tau_{\mathrm{ref}}=100$ s, $f_r\approx6.14425\times10^{-6}$ gives about $99.9994$ microseconds. The offset vanishes for $N_0=1$ or equal lapse at the clocks. This tests a prescribed geometry only. The nontrivial static example violates the dominant energy condition (Section 9.8). No clock data fix $N_0$ here.

**Joint clock and tide test.** For this static example put $z_c=\Delta t_{\mathrm{geom}}/\Delta\tau_{\mathrm{ref}}$. Eliminate $N_0$ using $1-z_c=N_0/N(\chi_r)$ and the central Hessian in Section 9.8,

$$
\mathsf E_{zz}(0)=
\frac{2\mathcal C}{R_z^2}\frac{z_c}{(1-f_r)(1-z_c)}.
$$

The central free-fall gradient $-c^2\mathsf E_{zz}$ is about $-1.59\times10^8$ $\mathrm{s}^{-2}$ for those inputs. Even a small clock offset can imply strong differential acceleration. This is the infinitesimal separation limit along the polar axis. The held reference clock is outside the free-fall pair. With geometry and timing protocol fixed independently, incompatible simultaneous clock and gradiometer intervals reject this profile. Varying the radii or sharpness after measurement would change the test.

**Reports.** As a bookkeeping hypothesis, assume signed contributions in the same time units.

$$
\Delta t_{\mathrm{gap}} = \Delta t_{\mathrm{geom}} + \Delta t_{\mathrm{neuro}} + \Delta t_{\mathrm{recon}}.
$$

The latter two terms represent encoding or retrieval and subsequent reconstruction. Adding any duration to one and subtracting it from the other preserves the sum. Even independent clocks leave this split unidentified. Test the clock term separately (Appendix E).

Clancy et al. studied errors in word-list recall and recognition in groups defined by self-reported experiences. Cheyne et al. examined experiences accompanying sleep paralysis, including a sensed presence and chest pressure. Neither study measures clock discrepancies, tests our additive model or identifies the cause of an individual report. [ref-136]

---

# APPENDICES

---

## Appendix A: Glossary of Terms

| English Term | 中文術語 | Definition |
|-------------|---------|-----------|
| Alcubierre metric | 阿乎庫比耶度規 | A spacetime metric permitting apparent FTL travel by contracting space ahead and expanding it behind a bubble |
| Aneutronic fusion | 無中子核融合 | Fusion whose primary branch yields charged particles. Secondary reactions can produce neutrons. Direct energy conversion depends on the system design. |
| Casimir effect | 卡西米爾效應 | Measurable force between closely spaced conductors due to quantum vacuum fluctuations |
| Christoffel symbols | 克里斯托費爾符號 | Mathematical objects encoding how coordinate bases change across curved spacetime |
| Cosmological constant | 宇宙常數 | The constant Λ in Einstein's field equations; equivalent to a uniform vacuum energy density ρ<sub>Λ</sub>c² = Λc⁴/(8πG) |
| Deuterium | 氘（重氫） | Hydrogen isotope with one proton and one neutron |
| Dynamical Casimir effect | 動態卡西米爾效應 | Photon pair production from rapidly changing vacuum boundary conditions |
| Einstein field equations | 愛因斯坦場方程式 | The fundamental equations of general relativity relating spacetime curvature to matter-energy |
| Equivalence principle | 等價原理 | The principle that gravitational and inertial acceleration are locally indistinguishable |
| Exotic matter | 奇異物質 | Matter or fields that violate a classical energy condition. Which violations a warp geometry requires depends on the metric and the assumptions of each analysis. |
| Geodesic | 測地線 | The straightest possible path through curved spacetime; objects in free fall follow geodesics |
| Gravitational lensing | 重力透鏡效應 | The bending of light by spacetime curvature |
| Hawking radiation | 霍金輻射 | Thermal radiation emitted by black holes due to quantum effects near the event horizon |
| Heavy water | 重水（D₂O） | Water in which hydrogen is replaced by deuterium |
| Hypersonic | 極音速（高超音速） | Speeds exceeding Mach 5 |
| Lawson criterion | 勞森判據 | A condition for fusion energy balance. The required density–confinement time product depends on fuel, temperature, losses and the gain target. |
| Metamaterial | 超穎材料 | An artificial material whose electromagnetic response depends on its engineered structure and its constituents. |
| Metric tensor | 度規張量 | Mathematical object defining distances and angles in spacetime |
| Morris-Thorne metric | 莫里斯-索恩度規 | Mathematical framework for traversable wormholes |
| Null energy condition | 零能量條件 | The requirement T<sub>μν</sub>k<sup>μ</sup>k<sup>ν</sup> ≥ 0 for every null (lightlike) vector k<sup>μ</sup>; for a perfect fluid, ρc² + p ≥ 0. It is weaker than the weak energy condition |
| Proper acceleration | 固有加速度 | Acceleration measured by an onboard accelerometer |
| QCD (quantum chromodynamics) | 量子色動力學 | The theory of the strong nuclear force between quarks |
| Quark-gluon plasma | 夸克-膠子電漿 | Deconfined state of matter at extreme temperature/density |
| Strange matter | 奇異物質（奇夸克物質） | Hypothetical matter containing up, down, and strange quarks in equilibrium |
| Stress-energy tensor | 應力-能量張量 | Mathematical object encoding the density and flux of energy and momentum in spacetime |
| Supercavitation | 超空蝕 | Creating a gas cavity around an underwater vehicle to reduce drag |
| Terahertz (THz) | 太赫茲 | We use 0.1–10 THz as the working interval for this assessment. |
| Transmedium | 跨介質 | Capability to operate across multiple physical media (air, water, space) |
| Traversable wormhole | 可穿越蟲洞 | A topological shortcut through spacetime that permits passage |
| Tritium | 氚（超重氫） | Hydrogen isotope with one proton and two neutrons |
| UAP | 不明異常現象 | Unidentified Anomalous Phenomena (formerly Unidentified Aerial Phenomena) — the broad category encompassing unidentified airborne, submerged, or transmedium anomalies (objects, sensor returns, optical events). "Aerial" form in DoD use by 2020; renamed "anomalous" by the FY2023 NDAA. See §1.2 |
| UFO | 不明飛行物 | Unidentified Flying Object — a subset of UAP referring specifically to a discrete physical airborne object of unknown identity. UFO ⊂ UAP. See §1.2 |
| Unruh effect | 安魯效應 | Thermal response of an ideal uniformly accelerating detector in the Minkowski vacuum |
| Warp bubble | 曲速泡泡 | Region of distorted spacetime enclosing a vehicle in the Alcubierre framework |
| Weak energy condition | 弱能量條件 | The requirement that energy density be non-negative for all timelike observers |

---

## Appendix B: Key Equations Reference

**1. Einstein Field Equations**
$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$$

**2. Geodesic Equation**
$$\frac{d^2 x^\mu}{d\tau^2} + \Gamma^\mu_{\alpha\beta} \frac{dx^\alpha}{d\tau} \frac{dx^\beta}{d\tau} = 0$$

**3. Alcubierre Metric**
$$ds^2 = -c^2 dt^2 + (dx - v_s f(r_s) dt)^2 + dy^2 + dz^2$$

**4. Morris-Thorne Wormhole Metric**
$$ds^2 = -e^{2\Phi(r)} c^2 dt^2 + \frac{dr^2}{1 - b(r)/r} + r^2 d\Omega^2$$

**5. Gravitational Light Deflection**
$$\theta = \frac{4GM}{c^2 b}$$

**6. Lawson criterion for the D–T model of Section 4.2, neglecting radiation losses**
$$n \tau_E \ge \frac{12 k_B T}{E_{ch} \langle\sigma v\rangle}$$

**7. Unruh Temperature**
$$T = \frac{\hbar a}{2\pi c k_B}$$

**8. Hawking Temperature (Schwarzschild)**
$$T = \frac{\hbar c^3}{8\pi G M k_B}$$

**9. Dynamic Pressure**
$$q = \frac{1}{2}\rho v^2$$

**10. Mass-Energy Equivalence**
$$E = mc^2$$

---

## Appendix C: Complete DIRD List

Entries 01–37 use the [release archive’s file order](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/). The [2018 DIA letter and attachment list](https://documents.theblackvault.com/documents/dia/dia-aatip-reports.pdf) use a different order. The letter identifies items 37 and 38 as versions of one study. We list the additional version as entry 38. For archive #13 (letter item 19), the [alternate title page](https://documents.theblackvault.com/documents/Warp_Drive_Dark_Energy_1525479960070_41686974_ver1.0.pdf#page=2) names both Obousy and Davis.

| # | Title | Author(s) |
|---|-------|-----------|
| 01 | Metallic Glasses — Status and Prospects for Aerospace Applications | — |
| 02 | Aerospace Applications of Programmable Matter | — |
| 03 | Pulsed High-Power Microwave Source Technology | J. Wells |
| 04 | Biomaterials | B. Towe |
| 05 | Materials for Advanced Aerospace Platforms | — |
| 06 | Space Access — Where We've Been and Where We Could Go | P. Czysz |
| 07 | Invisibility Cloaking — Theory and Experiments | U. Leonhardt |
| 08 | Positron Aerospace Propulsion | — |
| 09 | Inertial Electrostatic Confinement Fusion | G. Miley |
| 10 | Metallic Spintronics | — |
| 11 | Advanced Nuclear Propulsion for Manned Deep Space Missions | F. Winterberg |
| 12 | Technological Approaches to Controlling External Devices in the Absence of Limb-Operated Interfaces | — |
| 13 | Warp Drive, Dark Energy, and the Manipulation of Extra Dimensions | R. Obousy, E. Davis |
| 14 | The Role of Superconductors in Gravity Research | G. Hathaway |
| 15 | Advanced Space Propulsion Based on Vacuum (Spacetime Metric) Engineering | H. Puthoff |
| 16 | The Space Communication Implications of Quantum Entanglement and Nonlocality | — |
| 17 | Maverick Inventor Versus Corporate Inventor | G. Hathaway |
| 18 | Traversable Wormholes, Stargates, and Negative Energy | E. Davis |
| 19 | Antigravity for Aerospace Applications | E. Davis |
| 20 | Biosensors and BioMEMS | B. Towe |
| 21 | High-Frequency Gravitational Wave Communications | R. Baker |
| 22 | Metamaterials for Aerospace Applications | G. Shvets |
| 23 | State of the Art and Evolution of High-Energy Laser Weapons (UNCLASSIFIED//FOUO version) | J. Albertine |
| 24 | Concepts for Extracting Energy from the Quantum Vacuum | E. Davis |
| 25 | An Introduction to the Statistical Drake Equation | C. Maccone |
| 26 | Anomalous Acute and Subacute Field Effects on Human Biological Tissues | K. Green |
| 27 | Laser Lightcraft Nanosatellites | E. Davis |
| 28 | Cockpits in the Era of Breakthrough Flight | — |
| 29 | Negative Mass Propulsion | F. Winterberg |
| 30 | Aneutronic Fusion Propulsion | Redacted (see note) |
| 31 | Detection and High Resolution Tracking of Vehicles at Hypersonic Velocities | W. Culbreth |
| 32 | Ultracapacitors as Energy and Power Storage Devices | J. Golightly |
| 33 | MHD Air Breathing Propulsion and Power for Aerospace Applications | S. Macheret |
| 34 | Cognitive Limits on Simultaneous Control of Multiple Unmanned Spacecraft | — |
| 35 | Quantum Computing and Utilizing Organic Molecules in Automation Technology | R. Genik |
| 36 | Quantum Tomography of Negative Energy States in the Vacuum | E. Davis |
| 37 | Aneutronic Fusion Propulsion | Redacted (see note) |
| 38 | State of the Art and Evolution of High-Energy Laser Weapons (SECRET/NOFORN version, absent from this release) | J. Albertine |

*The title pages of #30 and #37 carry the same title and redact the authors. The archive labels file #37 "II". The DIA list names V. Teofilo for "Aneutronic Fusion Propulsion" and W. Culbreth for "Aneutronic Fusion Propulsion II" without archive numbers. We have not confirmed which file is which.*

*DIA’s [FOIA-00159-2018 response](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/FOIA%2000159-2018.pdf) records 37 partially disclosed documents totaling 1,473 pages. Entry 38 was outside this release.*

---

## Appendix D: Confidence Level and Estimative Language Definitions

### Confidence Levels

| Level | Definition | Criteria |
|-------|-----------|----------|
| **High** | Based on well-established physics with extensive experimental verification | Multiple independent confirmations; broad scientific consensus; direct experimental evidence |
| **Moderate** | Based on theoretically sound frameworks with partial experimental support | Mathematical consistency established; indirect or partial experimental evidence; applied in novel contexts |
| **Low** | Based on unverified theories or limited data | Mathematically consistent but no experimental verification; speculative extrapolation; limited observational data |

### Estimative Probability Terms

| Term | Probability | Usage |
|------|------------|-------|
| Almost certain | 95–99% | "We assess it is almost certain that..." |
| Very likely | 80–95% | "It is very likely that..." |
| Likely / Probable | 55–80% | "It is likely that..." / "We assess it is probable that..." |
| Roughly even chance | 45–55% | "There is roughly an even chance that..." |
| Unlikely | 20–45% | "It is unlikely that..." |
| Very unlikely | 5–20% | "It is very unlikely that..." |
| Remote | 1–5% | "There is a remote chance that..." |

### Verification Status Markers

| Marker | Definition |
|--------|-----------|
| [VERIFIED] | Experimentally confirmed and peer-reviewed or, for observational and policy facts, documented in an authoritative primary government record |
| [THEORETICAL] | Mathematically consistent within established frameworks; not yet experimentally verified |
| [SPECULATIVE] | Hypothetical extrapolation beyond established theory; no mathematical proof or experimental basis |
| [ASSESSED] | Analytic judgment by the authors drawn from the cited sources; not itself an experimental or peer-reviewed result |

---

## Appendix E: Falsification Criteria for the Warp Bubble Framework

A test can exclude one parameter choice without resolving the entire source problem. State which inputs are fixed independently, which can vary and which observables are predicted. A family is excluded only if every allowed choice fails a joint test.

**Decision rule.** Fix the observable, duration, geometry, backgrounds, sensitivity, controls and stopping rule before examining outcomes. For a scalar prediction $p$ and corrected reading $y$, assume validated absolute error bounds $b_p,b_y\ge0$ covering model and measurement errors respectively. If both bounds hold, the two intervals share a true value. By the triangle inequality, reject the fixed prediction if

$$
|y-p|>b_y+b_p.
$$

For Section 9.10 take hypothetical bounds of $1$ microsecond each. A controlled reading of zero would exclude the offset predicted by the static example there. These tolerances are illustrative. A nondetection with an upper limit larger than the prediction is inconclusive. For random errors, preregister a joint prediction region accounting for covariance, systematic uncertainties, multiple comparisons, false-alarm rate and power. A statistical rejection is conditional on that error model.

**1. Motion.** Specify the observer, clock and trajectory. A calibrated accelerometer can test geodesic motion. Deformation also requires a material and support model.

**2. Curvature.** Compare predicted relative acceleration along a known baseline to a differential measurement. A measured excess can contradict an upper bound. A null cannot exclude an upper bound that permits zero.

**3. Matter coupling.** A claim of suppressed shock, drag, heating, cavitation or wake requires a quantitative prediction and comparison to a matched conventional control.

**4. Radiation and induction.** Fix the source, state, propagation and instrument response. There is no generic prediction of dynamical Casimir or terahertz emission. A calibrated loop tests a specified magnetic flux history.

**5. Source consistency.** Failure of a required field equation, matching condition, conservation law or energy condition already rules out the proposed metric and source together. State applicable quantum bounds, causal assumptions, formation history and stability requirements separately.

**6. Event attribution.** A conventional explanation can remove the motivation for a given case. It leaves the mathematical geometry open to separate analysis. The trial profiles in Section 9.8 do not predict how apparent shape changes with speed.

---

## Appendix F. What the sources support

[Read the source-by-source audit](source-audit.md). Each entry separates the material inspected from the claim it supports and lists the original and revised note IDs. Each source is rated by how well it supported an earlier draft (14 December 2026), except for seven sources added on 22 December 2026 and one added on 26 December 2026. The text was then revised, so a rating of Partial does not mark a remaining error. The ratings do not judge the truth of an entire paper or the likelihood of a reported event.

---

## Appendix G. Auxiliary evidence

[Read the 49 auxiliary assessments](auxiliary-audit.md). The review separates identified works, replacement evidence and claims that could not be traced. It records the original and revised note IDs for each entry.

---

## Appendix H. Quantitative checks

[Review the 40 active records](quantitative-audit.md). Each entry identifies the source, inputs, assumptions and limits of the check. Recalculations and reported values are marked separately.

---

# REFERENCES

Numbers in this list correspond to the source IDs in [the bibliography](../../references/bibliography.json). For example, 55 is src-055. The PDF numbers citations in order of appearance.

## Peer-Reviewed Literature [PR]

1. [PR] Alcubierre, M. "The warp drive: hyper-fast travel within general relativity." *Classical and Quantum Gravity* 11, L73–L77 (1994). DOI: 10.1088/0264-9381/11/5/001
2. [PR] Pfenning, M.J. & Ford, L.H. "The unphysical nature of 'Warp Drive'." *Classical and Quantum Gravity* 14, 1743–1751 (1997). arXiv: gr-qc/9702026. DOI: 10.1088/0264-9381/14/7/011
3. [PR] Van Den Broeck, C. "A 'warp drive' with more reasonable total energy requirements." *Classical and Quantum Gravity* 16, 3973–3979 (1999). DOI: 10.1088/0264-9381/16/12/314
4. [PR] Lentz, E.W. "Breaking the warp barrier: hyper-fast solitons in Einstein-Maxwell-plasma theory." *Classical and Quantum Gravity* 38, 075015 (2021). DOI: 10.1088/1361-6382/abe692
5. [PR] Santiago, J., Schuster, S. & Visser, M. "Generic warp drives violate the null energy condition." *Physical Review D* 105, 064038 (2022). DOI: 10.1103/PhysRevD.105.064038
6. [PR] Bobrick, A. & Martire, G. "Introducing physical warp drives." *Classical and Quantum Gravity* 38, 105009 (2021). DOI: 10.1088/1361-6382/abdf6e
7. [PR] Fell, S.D.B. & Heisenberg, L. "Positive energy warp drive from hidden geometric structures." *Classical and Quantum Gravity* 38, 155020 (2021). DOI: 10.1088/1361-6382/ac0e47
8. [PR] Morris, M.S. & Thorne, K.S. "Wormholes in spacetime and their use for interstellar travel: A tool for teaching general relativity." *American Journal of Physics* 56, 395–412 (1988). DOI: 10.1119/1.15620
9. [PR] Maldacena, J. & Susskind, L. "Cool horizons for entangled black holes." *Fortschritte der Physik* 61, 781–811 (2013). DOI: 10.1002/prop.201300020. arXiv: 1306.0533
10. [PR] Dyson, F.W., Eddington, A.S. & Davidson, C. "A determination of the deflection of light by the Sun's gravitational field." *Philosophical Transactions of the Royal Society A* 220, 291–333 (1920). DOI: 10.1098/rsta.1920.0009
11. [PR] Gilmore, G. & Tausch-Pebody, G. "The 1919 eclipse results that verified general relativity and their later detractors: a story re-told." *Notes and Records: The Royal Society Journal of the History of Science* 76, 155–180 (2022). DOI: 10.1098/rsnr.2020.0040
12. [PR] Abbott, B.P. et al. (LIGO Scientific Collaboration). "Observation of Gravitational Waves from a Binary Black Hole Merger." *Physical Review Letters* 116, 061102 (2016). Further reading, not cited in the text.
13. [PR] Touboul, P. et al. "MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle." *Physical Review Letters* 129, 121102 (2022).
14. [PR] Casimir, H.B.G. "On the attraction between two perfectly conducting plates." *Proceedings of the Royal Netherlands Academy of Arts and Sciences* 51, 793–795 (1948).
15. [PR] Lamoreaux, S.K. "Demonstration of the Casimir Force in the 0.6 to 6 micrometer Range." *Physical Review Letters* 78, 5–8 (1997).
16. [PR] Wilson, C.M. et al. "Observation of the dynamical Casimir effect in a superconducting circuit." *Nature* 479, 376–379 (2011). DOI: 10.1038/nature10561
17. [PR] Lähteenmäki, P. et al. "Dynamical Casimir effect in a Josephson metamaterial." *Proceedings of the National Academy of Sciences* 110, 4234–4238 (2013).
18. [PR] Hawking, S.W. "Black hole explosions?" *Nature* 248, 30–31 (1974).
19. [PR] Hawking, S.W. "Particle creation by black holes." *Communications in Mathematical Physics* 43, 199–220 (1975). DOI: 10.1007/BF02345020
20. [PR] Unruh, W.G. "Notes on black-hole evaporation." *Physical Review D* 14, 870–892 (1976).
21. [PR] Steinhauer, J. "Observation of quantum Hawking radiation and its entanglement in an analogue black hole." *Nature Physics* 12, 959–965 (2016).
22. [PR] Veselago, V.G. "The electrodynamics of substances with simultaneously negative values of ε and μ." *Soviet Physics Uspekhi* 10, 509–514 (1968).
23. [PR] Smith, D.R. et al. "Composite medium with simultaneously negative permeability and permittivity." *Physical Review Letters* 84, 4184–4187 (2000).
24. [PR] Shelby, R.A., Smith, D.R. & Schultz, S. "Experimental verification of a negative index of refraction." *Science* 292, 77–79 (2001).
25. [PR] Pendry, J.B. "Negative refraction makes a perfect lens." *Physical Review Letters* 85, 3966–3969 (2000). DOI: 10.1103/PhysRevLett.85.3966
26. [PR] Pendry, J.B., Schurig, D. & Smith, D.R. "Controlling electromagnetic fields." *Science* 312, 1780–1782 (2006).
27. [PR] Bai, Y. et al. "Carbon nanotube bundles with tensile strength over 80 GPa." *Nature Nanotechnology* 13, 589–595 (2018).
28. [PR] Lee, C., Wei, X., Kysar, J.W. & Hone, J. "Measurement of the elastic properties and intrinsic strength of monolayer graphene." *Science* 321, 385–388 (2008). DOI: 10.1126/science.1157996
29. [PR] Witten, E. "Cosmic separation of phases." *Physical Review D* 30, 272–285 (1984).
30. [PR] Bodmer, A.R. "Collapsed nuclei." *Physical Review D* 4, 1601–1606 (1971).

## Government Documents [GOV]

31. [GOV] Office of the Director of National Intelligence. "Preliminary Assessment: Unidentified Aerial Phenomena." June 25, 2021.
32. [GOV] Office of the Director of National Intelligence. "2022 Annual Report on Unidentified Aerial Phenomena." January 2023.
33. [GOV] All-domain Anomaly Resolution Office. "Report on the Historical Record of U.S. Government Involvement with Unidentified Anomalous Phenomena (UAP), Volume I." February 2024 (released March 2024).
34. [GOV] Oak Ridge National Laboratory for AARO. "Synopsis: Analysis of a Metallic Specimen." April 2024 (released by AARO with "Supplement to Oak Ridge National Laboratory's Analysis of a Metallic Specimen," July 2024).
35. [GOV] Intelligence Community Directive 203: "Analytic Standards." Office of the Director of National Intelligence, 2015 (as amended).

## Defense Intelligence Reference Documents [DIRD]

36. [DIRD] Obousy, R.K. & Davis, E. "Warp Drive, Dark Energy, and the Manipulation of Extra Dimensions." DIA-08-1004-001. [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_13-DIRD_Warp_Drive_Dark_energy_and_the_Manipulation_of_Extra_Dimensions.pdf)
37. [DIRD] Puthoff, H. "Advanced Space Propulsion Based on Vacuum (Spacetime Metric) Engineering." DIA-08-1003-015. [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_15-DIRD_Advanced_Space_Propulsion_Based_on_Vacuum_Spacetime_Metric_Engineer.pdf)
38. [DIRD] Davis, E. "Traversable Wormholes, Stargates, and Negative Energy." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_18-DIRD_Traversible_Wormholes_Stargates_and_Negative_Energy.pdf)
39. [DIRD] Winterberg, F. "Advanced Nuclear Propulsion for Manned Deep Space Missions." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_11-DIRD_Advanced_Nuclear_Propulsion_for_Manned_Deep_Space_Missions.pdf)
40. [DIRD] Green, K. "Anomalous Acute and Subacute Field Effects on Human Biological Tissues." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_26-DIRD_Anomalous_Acute_and_Subacute_Field_Effects_on_Human_Biological_Tissues.pdf)
41. [DIRD] Leonhardt, U. "Invisibility Cloaking — Theory and Experiments." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_07-DIRD_Invisibility_Cloaking-Theory_and_Experiments.pdf)
42. [DIRD] Miley, G. "Inertial Electrostatic Confinement Fusion." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_09-DIRD_Inertial_Electrostatic_Confinement_Fusion.pdf)
43. [DIRD] Shvets, G. "Metamaterials for Aerospace Applications." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_22_Metamaterials_for_Aerospace_Applications.pdf)
44. [DIRD] Davis, E. "Antigravity for Aerospace Applications." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_19-DIRD_Antigravity_for_Aerospace_Applications.pdf)
45. [DIRD] Davis, E. "Concepts for Extracting Energy from the Quantum Vacuum." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_24-DIRD_Concepts_for_Extracting_Energy_from_the_Quantum_Vacuum.pdf)
46. [DIRD] Davis, E. "Quantum Tomography of Negative Energy States in the Vacuum." [2011](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_36-DIRD_Quantum_Tomography_of_Negative_Energy_States_in_the_Vacuum.pdf)
47. [DIRD] Author redacted. "Aneutronic Fusion Propulsion." [2010](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_30-DIRD_Aneutronic_Fusion_Propulsion.pdf)

## Books and Monographs [BOOK]

48. [BOOK] Misner, C.W., Thorne, K.S. & Wheeler, J.A. *Gravitation.* W.H. Freeman, 1973.
49. [BOOK] Wald, R.M. *General Relativity.* University of Chicago Press, 1984.
50. [BOOK] Birrell, N.D. & Davies, P.C.W. *Quantum Fields in Curved Space.* Cambridge University Press, 1982.
51. [BOOK] Visser, M. *Lorentzian Wormholes: From Einstein to Hawking.* AIP Press, 1995.
52. [BOOK] Kaku, M. *Physics of the Impossible.* Doubleday, 2008. Further reading, not cited in the text.

## Preprints [PRE]

53. [PRE] Schützhold, R. "Refractive index perturbations -- Unruh effect, Hawking radiation or dynamical Casimir effect?" arXiv: 1110.6064 (2011).

## Further Sources

54. [BOOK] Elizondo, L. *Imminent: Inside the Pentagon’s Hunt for UFOs.* William Morrow, 2024. Participant memoir. Chapter 16 read in a Chinese edition.
55. [PR] Knuth, K.H., Powell, R.M. & Reali, P.A. "Estimating Flight Characteristics of Anomalous Unidentified Aerial Vehicles." *Entropy* 21, 939 (2019). DOI: 10.3390/e21100939
56. [GOV] NASA UAP Independent Study Team. "NASA Unidentified Anomalous Phenomena Independent Study Team Report." 2023.
57. [GOV] UK Ministry of Defence. "Unidentified Aerial Phenomena in the UK Air Defence Region (Project Condign)." 2000. National Archives web archive edition.
58. [GOV] All-domain Anomaly Resolution Office. "Effect of Forced Perspective and Parallax View on UAP Observations." AARO Information Paper, May 2024.
59. [GOV] Lawrence Livermore National Laboratory. "Achieving Fusion Ignition." 2025.
60. [PR] Clancy, S.A., McNally, R.J., Schacter, D.L., Lenzenweger, M.F. & Pitman, R.K. "Memory distortion in people reporting abduction by aliens." *Journal of Abnormal Psychology* 111, 455-461 (2002). DOI: 10.1037/0021-843X.111.3.455
61. [PR] Cheyne, J.A., Rueffer, S.D. & Newby-Clark, I.R. "Hypnagogic and Hypnopompic Hallucinations during Sleep Paralysis: Neurological and Cultural Construction of the Night-Mare." *Consciousness and Cognition* 8, 319-337 (1999). DOI: 10.1006/ccog.1999.0404
62. [PR] Fuchs, J., Helmerich, C., Bobrick, A., Sellers, L., Melcher, B. & Martire, G. "Constant velocity physical warp drive solution." *Classical and Quantum Gravity* 41, 095013 (2024). DOI: 10.1088/1361-6382/ad26aa
63. [PR] Everett, A.E. & Roman, T.A. "Superluminal subway: The Krasnikov tube." *Physical Review D* 56, 2100–2108 (1997). DOI: 10.1103/PhysRevD.56.2100
64. [PR] Hiscock, W.A. "Quantum effects in the Alcubierre warp-drive spacetime." *Classical and Quantum Gravity* 14, L183–L188 (1997). DOI: 10.1088/0264-9381/14/11/002
65. [PR] Finazzi, S., Liberati, S. & Barceló, C. "Semiclassical instability of dynamical warp drives." *Physical Review D* 79, 124017 (2009). DOI: 10.1103/PhysRevD.79.124017
66. [PR] Clark, C., Hiscock, W.A. & Larson, S.L. "Null geodesics in the Alcubierre warp-drive spacetime: the view from the bridge." *Classical and Quantum Gravity* 16, 3965–3972 (1999). DOI: 10.1088/0264-9381/16/12/313
67. [PR] Müller, T. & Weiskopf, D. "Detailed study of null and timelike geodesics in the Alcubierre warp spacetime." *General Relativity and Gravitation* 44, 509–533 (2012). DOI: 10.1007/s10714-011-1289-0
68. [PR] Olum, K.D. "Superluminal travel requires negative energies." *Physical Review Letters* 81, 3567–3570 (1998). DOI: 10.1103/PhysRevLett.81.3567
69. [PR] Schurig, D. et al. "Metamaterial electromagnetic cloak at microwave frequencies." *Science* 314, 977–980 (2006). DOI: 10.1126/science.1133628
70. [PR] Monticone, F. & Alù, A. "Invisibility exposed: physical bounds on passive cloaking." *Optica* 3, 718 (2016). DOI: 10.1364/OPTICA.3.000718
71. [BOOK] Fowler, R.E. *The Watchers II.* Wild Flower Press, 1995. Narrative background only.
72. [PR] Deguchi, S. et al. "Microbial growth at hyperaccelerations up to 403,627 × g." *PNAS* 108, 7997–8002 (2011). [DOI](https://doi.org/10.1073/pnas.1018027108)
73. [GOV] All-domain Anomaly Resolution Office. [Go Fast](https://www.aaro.mil/Portals/136/PDFs/case_resolution_reports/AARO_GoFast_Case_Resolution_Card_Methodology_Final.pdf). Case Resolution, February 6, 2025, p. 1.
74. [PRE] Barzegar, H., Buchert, T. & Vigneron, Q. "General formalism, classification, and demystification of the current warp-drive spacetimes." [arXiv:2602.16495v1](https://arxiv.org/abs/2602.16495v1) (2026), pp. 21, 27.
75. [PR] Huang, L.-H. & Lee, D.A. "Equality in the Spacetime Positive Mass Theorem." *Communications in Mathematical Physics* 376, 2379–2407 (2020). [DOI](https://doi.org/10.1007/s00220-019-03619-w) · [Definition 2.8](https://arxiv.org/pdf/1706.03732#page=5)
76. [PRE] Powell, R. et al. "The Reported Shape, Size, Kinematics, Electromagnetic Effects, and Presence of Sound of Unidentified Aerial Phenomena from Select Reports, 1947-2016." Scientific Coalition for UAP Studies (2023). [DOI](https://doi.org/10.5281/zenodo.10287332)
77. [PRE] Loeb, A. & Kirkpatrick, S.M. "Physical Constraints on Unidentified Aerial Phenomena." [Draft](https://lweb.cfa.harvard.edu/~loeb/LK1.pdf), March 7, 2023, pp. 4–5.
78. [PR] Haqq-Misra, J. & Kopparapu, R. "Limits on Kinematic Inference from Redacted Military Airborne Sensor Videos." *Journal of Aerospace Information Systems*, accepted Technical Note (2026). Read as [arXiv:2608.12445v3](https://arxiv.org/abs/2608.12445v3).
79. [PRE] Peings, Y. & von Rennenkampff, M. "Reconstruction of potential flight paths for the January 2015 “Gimbal” UAP." AIAA AVIATION 2023 Forum, conference paper. DOI: 10.2514/6.2023-4101. Read as [arXiv:2306.08773v2](https://arxiv.org/abs/2306.08773v2).
80. [PR] Knuth, K.H. et al. "The new science of Unidentified Aerospace-Undersea Phenomena (UAP)." *Progress in Aerospace Sciences* 156, 101097 (2025). DOI: 10.1016/j.paerosci.2025.101097
81. [PR] Watters, W.A. et al. "The Scientific Investigation of Unidentified Aerial Phenomena (UAP) Using Multimodal Ground-Based Observatories." *Journal of Astronomical Instrumentation* 12, 2340006 (2023). DOI: 10.1142/S2251171723400068
82. [PR] Szydagis, M. et al. "Initial results from the first field expedition of UAPx to study unidentified anomalous phenomena." *Progress in Aerospace Sciences* 156, 101099 (2025). DOI: 10.1016/j.paerosci.2025.101099
83. [PRE] Bolívar, N., Vasilev, I. & Abellán, G. "Zero expansion is not free: the sharp minimum of Eulerian negative energy in Natário warp drives." [arXiv:2609.36211v1](https://arxiv.org/abs/2609.36211v1) (2026), pp. 6, 9–10.

---

## AI Collaboration & Data Verification

This document was produced through a structured collaboration between the human authors and multiple AI systems: GPT (GPT-5, GPT-6.3 Astra) and Claude (Opus, Fable) models, through Codex, Claude Code and OpenClaw. They supported literature synthesis, structure, translation, repository optimization, validation, metadata consistency checks, and disclosure/reporting refinements. The AI contribution included:

- **Literature synthesis**: Organizing and cross-referencing 83 bibliography sources across peer-reviewed articles, government documents, DIRDs, and books.
- **Equation typesetting**: Formatting mathematical expressions in both Markdown (GitHub-compatible) and LaTeX (REVTeX 4-2).
- **Structural organization**: Establishing the nine-section architecture, bilingual parity (EN ↔ ZH-TW), and appendix structure.
- **Data infrastructure**: Generating JSON Schema validation, per-section statistics files, timeline CSVs, and the source registry.
- **Optimization and verification support**: Tightening validation workflows, synchronizing publication metadata, auditing live URLs, and refining AI disclosure sections.
- **Translation**: Producing the Traditional Chinese (繁體中文) parallel text.

The authors retain responsibility for scientific judgments and conclusions. AI assistance included drafting, checking derivations, identifying counterexamples and implementing numerical and symbolic tests.

### Data Verification

We checked 40 numerical values used in this paper. Two of them describe the same Nimitz scenario. Another 5 values were withdrawn, with the reasons recorded in the data files. For each value we record separately how well the source supports it, what kind of evidence it is and whether we could recompute it. None of these counts measures the fraction of UAP reports confirmed. See the [verification report](verification-report.md) for the following checks.

- Source provenance and reliability tier for all 83 bibliography entries
- Cross-referencing of numerical values against peer-reviewed publications
- URL verification status for all 34 tracked web sources
- The authors’ verification markers and the distinction between confidence and likelihood in ICD 203

---

## License

This work is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

You are free to share and adapt this material for any purpose, provided appropriate credit is given.

---

## Certificate of Authorship

We, the undersigned authors, certify that:

1. This document is an original work of independent scientific analysis produced in collaboration with AI tools: GPT (GPT-5, GPT-6.3 Astra) and Claude (Opus, Fable) models, through Codex, Claude Code and OpenClaw.
2. No classified, proprietary, or restricted information was used in its preparation.
3. The reviews in Appendices F and G identify the accessible evidence and gaps. The authors’ unpublished compilation informs only the illustrative assumptions in Sections 9.7–9.10.
4. The source review distinguishes published results from our calculations and conjectures. Some source passages remain inaccessible.
5. Verification markers ([VERIFIED], [THEORETICAL], [SPECULATIVE], [ASSESSED]) reflect our assessment of the evidence for each claim as of this version. The case survey ends in March 2026.
6. The human authors retain responsibility for the scientific judgments. The AI collaboration statement describes assistance with drafting, review and calculation.

**Authors:** Kris Lai, Andrei Tihoc \
**ORCID (Kris Lai):** [0009-0000-2223-4826](https://orcid.org/0009-0000-2223-4826) \
**Original manuscript:** March 2026 \
**Version DOI:** [10.5281/zenodo.25643069](https://doi.org/10.5281/zenodo.25643069) \
**Series DOI (all versions):** [10.5281/zenodo.19138270](https://doi.org/10.5281/zenodo.19138270)

---

*UNCLASSIFIED — OPEN SOURCE ANALYSIS*
