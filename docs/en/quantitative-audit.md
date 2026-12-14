# Appendix H. Quantitative checks

[Manuscript](full-text.md) · [繁體中文](../zh-TW/quantitative-audit.md) · Draft [bf93f40](https://github.com/djchrisssssss/ufo-dynamics-reverse-engineering/tree/bf93f406b6d8cbd5f01c1e607a5a179de2059081/data/statistics) · 2026-12-14

Of 25 records without a prior calculation, we could calculate 14 from public inputs and check 11 only against sources. Including the earlier 15 calculations, the 40 active records comprise 29 recalculations and 11 source checks only. Five withdrawals are excluded.

All 12 partial ratings belong to the earlier calculations. The sources supply inputs and we add assumptions or extrapolate. Recomputing a number cannot confirm an event or replicate an experiment. Source-only entries retain the published value even when a separate scale check is possible.

Run [the calculations](../../scripts/science.py) with Python 3. The [statistics](../../data/statistics) record values and units at display precision.

### s02-001 · Nimitz model mode

**5370 g** · Source only · Supported

The published Monte Carlo mode is 5,370 (+1,430/−820) g. As a separate check assume independent Gaussian inputs D = 8,530 ± 90 m and T = 0.78 ± 0.08 s. For A = 4D/(g₀T²), g₀ = 9.80665 m/s², weight both time roots by |T|/(2A) and integrate over D (512 midpoints across ±9σ). The density peaks near 5,383.5 g ≈ 5,380 g. This cannot recover the original random draws or verify a radar track.

- [Knuth et al. (2019), Estimating Flight Characteristics of Anomalous Unidentified Aerial Vehicles, §2.4.1, Eq. (3), sampling paragraph and Fig. 3B](https://www.mdpi.com/1099-4300/21/10/939)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-002 · Sustained loading

**9 g** · Source only · Supported

NASA reports inability to lift the head at sustained +9 g along the x axis. This is a tabulated effect under a specific loading direction and duration. The table supplies no individual data to estimate a general tolerance threshold.

- [NASA OCHMO-TB-024, Acceleration, Rev B, p. 11, sustained x-axis effects table](https://www.nasa.gov/wp-content/uploads/2023/07/acceleration-technical-brief-ochmo.pdf#page=11)

### s02-003 · Impact test setting

**20 g** · Source only · Supported

The NASA review lists 10, 15, 20 and 25 g as peak settings in 146 restrained impact tests with 58 volunteers and lateral support. The 20 g setting is a protocol input. Without individual acceleration traces we cannot reconstruct the pulses or infer a safe limit.

- [Lawrence et al., NASA/TM-2008-215198, pp. 5–6, summary of Stapp and Taylor (1964)](https://ntrs.nasa.gov/api/citations/20080018587/downloads/20080018587.pdf#page=9)

### s02-005 · MICROSCOPE uncertainty

**1 × 10⁻¹⁵** · Source only · Supported

The published dimensionless η(Ti,Pt) = [−1.5 ± 2.3 (statistical, 1σ) ± 1.5 (systematic)] × 10⁻¹⁵. The 10⁻¹⁵ denotes the precision scale. The systematic term is an upper bound, so we keep the errors separate. No independent fit to mission data.

- [Touboul et al., MICROSCOPE Mission, final results, pp. 4–5, systematic errors and Eq. (5)](https://arxiv.org/pdf/2209.15487v1#page=5)

### s02-006 · Sound speed

**343 m/s** · Recomputed · Supported

For small adiabatic disturbances in dry ideal air at 20 °C (293.15 K), use γ = 1.40, R = 8.31 J/(mol K) and M = 0.02897 kg/mol. Then √(γRT/M) ≈ 343.11 m/s → 343 m/s. This local speed alone cannot predict an audible boom.

- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)

### s02-007 · Reentry temperature

**1650 °C** · Recomputed · Supported

NASA gives an upper external surface temperature of 3,000 °F on reentry. Recomputing only the conversion gives (3,000 − 32) × 5/9 ≈ 1,648.9 °C → 1,650 °C to the nearest ten. No flight heating model or speed at the peak follows.

- [NASA Kennedy Space Center, Space Shuttle thermal protection, FS-2000-06-29-KSC, p. 1](https://www3.nasa.gov/centers/kennedy/pdf/91372main_tps.pdf)

### s02-009 · Solar deflection

**1.75 ″** · Recomputed · Supported

For a static spherical Sun in the weak field, set b = 6.957 × 10⁸ m and GM = 1.3271244 × 10²⁰ m³/s² (nominal IAU values), c = 299,792,458 m/s. The leading deflection 4GM/(c²b) in radians times 648,000/π gives 1.75119″ → 1.75″. This checks the prediction without remeasuring eclipse plates.

- [Dyson, Eddington and Davidson (1920), A determination of the deflection of light by the Sun’s gravitational field, pp. 331–332](https://w.astro.berkeley.edu/~kalas/labs/documents/dyson1920.pdf)
- [IAU 2015 Resolution B3, Solar Conversion Constants, nominal solar radius and mass parameter (PDF p. 3)](https://arxiv.org/pdf/1510.07674#page=3)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-010 · Density ratio

**830** · Recomputed · Partial support

At 20 °C NIST gives 0.998202 g/cm³ for air-free water, or 998.202 kg/m³ ≈ 998 kg/m³. For dry ideal air at 1 atm use pM/(RT) = 101,325 Pa × 0.02897 kg/mol ÷ (8.31 J/(mol K) × 293.15 K) ≈ 1.20496 kg/m³. The rounded inputs give 998/1.20 ≈ 831.67 → 830 at two significant figures. The ratio depends on the air model.

- [NIST IR 6969, §9, Table 9.8, air-free water, 20 °C row, .0 column (PDF p. 10)](https://www.nist.gov/system/files/documents/2019/05/29/section-9-reference-tables-20190506.pdf#page=10)
- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s02-011 · Dynamic pressure

**5 MPa** · Recomputed · Partial support

NASA supplies q = ρv²/2. We choose separate uniform flows at 100 m/s with the rounded densities in s02-010. Water gives 998 × 100²/2 = 4,990,000 Pa = 4.99 MPa ≈ 5 MPa. Air gives 1.20 × 100²/2 = 6,000 Pa. At equal speed the ratio is the density ratio. Water-entry loads also depend on geometry and transients.

- [NASA Glenn, Density Effects, dynamic pressure equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/density-effects/)
- [NIST IR 6969, §9, Table 9.8, air-free water, 20 °C row, .0 column (PDF p. 10)](https://www.nist.gov/system/files/documents/2019/05/29/section-9-reference-tables-20190506.pdf#page=10)
- [OpenStax, University Physics Volume 1, §17.2, discussion after Table 17.1 and ideal-gas sound-speed example](https://openstax.org/books/university-physics-volume-1/pages/17-2-speed-of-sound)

### s02-013 · Descent scenarios

**g by duration** · Recomputed · Partial support

Assume rest to rest, constant acceleration then equal braking over two equal times. The first half gives d/2 = a(t/2)²/2, hence a/g₀ = 4d/(g₀t²) with d = 8,530 m and g₀ = 9.80665 m/s². At 0.78, 1.0, 1.5 and 2.0 s the magnitudes round to 5,719, 3,479, 1,546 and 870 g. Only 0.78 s is the reported central input. The others are hypothetical. The signed mean is zero and no occupant load is measured.

- [Knuth et al. (2019), Estimating Flight Characteristics of Anomalous Unidentified Aerial Vehicles, §2.4.1, Eq. (3), sampling paragraph and Fig. 3B](https://www.mdpi.com/1099-4300/21/10/939)
- [NIST, CODATA recommended values, entries for standard acceleration of gravity, standard atmosphere and speed of light in vacuum](https://physics.nist.gov/cuu/Constants/Table/allascii.txt)

### s03-001 · Wall thickness limit

**1.2 × 10⁻³³ m** · Recomputed · Supported

Use the linear wall and short sampling interval for the massless scalar inequality. For dimensionless speed 1 and a sampling fraction of 0.1, Eq. (22) gives (3/4) × √(3/π) / 0.1² = 73.29 Planck lengths. With 1.616255 × 10⁻³⁵ m per Planck length this is 1.18 × 10⁻³³ m. Eq. (23) rounds first to 100, giving 1.62 × 10⁻³³ m. Both describe an upper scale under the stated assumptions.

- [Pfenning and Ford (1997), Eqs. (19)–(23)](https://arxiv.org/pdf/gr-qc/9702026v3#page=9)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s03-002 · Ideal Casimir plates

**−4.33375258 J/m³** · Recomputed · Partial support

At zero temperature take two ideal conducting planes with negligible edges. Relative to infinite separation the energy per area is −π²ℏc/(720 a³). Divide by a = 100 nm = 10⁻⁷ m. With ℏ = h/(2π), h = 6.62607015 × 10⁻³⁴ J s and c = 299792458 m/s, the mean is −4.33375258 J/m³. This is a model average. The extra digits check arithmetic, not experimental resolution.

- [Casimir (1948), p. 795, final energy and force equations](https://web.mit.edu/kardar/www/research/seminars/Casimir/Casimir1948.pdf#page=4)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s03-003 · Integrated mass equivalent

**−9.5 × 10⁶² kg** · Recomputed · Supported

At dimensionless speed 1, integrate the linear wall in Eq. (27). Multiply −(R²/d + d/12)/12 by c²/G to convert length to kg. With R = 100 m, G = 6.67430 × 10⁻¹¹ SI and the unrounded thickness limit d from s03-001, the bound is −9.47 × 10⁶² kg. Using 100 Planck lengths gives −6.94 × 10⁶² kg. Eq. (29) quotes −6.2 × 10⁶⁵ g. The coefficients agree only in scale. An upper bound on the signed negative quantity gives a lower bound on its magnitude.

- [Pfenning and Ford (1997), Eqs. (22), (23), (27)–(29)](https://arxiv.org/pdf/gr-qc/9702026v3#page=9)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s04-001 · Hydrogen combustion

**1.34 × 10⁷ J/kg** · Recomputed · Partial support

For H₂ + ½O₂ → H₂O(g), take the magnitude of −241.826 kJ/mol and count both reactants. 241826 J/mol ÷ 0.0180153 kg/mol ≈ 1.34 × 10⁷ J/kg. Use the unrounded quotient for every ratio. Condensation heat is excluded.

- [NIST Chemistry WebBook, Water, molecular weight and gas phase thermochemistry, standard formation enthalpy (CODATA)](https://webbook.nist.gov/cgi/cbook.cgi?Name=water&cTC=on&cTG=on)

### s04-002 · Uranium fission

**8.2 × 10¹³ J/kg** · Recomputed · Partial support

DOE counts 187 + 23 − 10 = 200 MeV of heat per fission, including capture photons and subtracting escaping neutrinos. Approximate the uranium mass by 235 u. Use 1.602176634 × 10⁻¹³ J/MeV and 1.66053906892 × 10⁻²⁷ kg/u here and for the next three reactions. This gives 8.2 × 10¹³ J/kg of fuel before electrical conversion.

- [DOE-HDBK-1019/1-93, Nuclear Physics and Reactor Theory, Tables 6–7 and following paragraph, PDF pp. 85–86](https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf#page=85)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-003 · D–T specific energy

**3.37 × 10¹⁴ J/kg** · Recomputed · Partial support

Divide the tabulated 17.589 MeV by (2.01410177812 + 3.0160492779) u for one D and one T atom. Conversion gives 3.37 × 10¹⁴ J/kg, about 2.5 × 10⁷ times the chemical baseline. This ratio excludes plant mass and power costs.

- [IAEA Technical Reports Series 357, Table 5.4, D–T channel, p. 49 (PDF p. 59)](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-004 · D–D branches

**8.7 × 10¹³ J/kg** · Recomputed · Partial support

Assume equal weights for the two primary channels. (3.27 + 4.03)/2 = 3.65 MeV per pair. Divide by 2 × 2.01410177812 u and convert to obtain 8.7 × 10¹³ J/kg. Exclude further reactions of the products.

- [Maisonnier, EFDA, Fusion Reaction, slide 7, D–D channels](https://aries.pppl.gov/LIB/MEETINGS/0407-Erice/Maisonnier.pdf#page=7)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-005 · Proton–boron fusion

**7.0 × 10¹³ J/kg** · Recomputed · Partial support

Use 8.7 MeV for the primary three-alpha channel and approximate the combined reactant mass by (1 + 11) u. Conversion gives 7.0 × 10¹³ J/kg. Secondary reactions and electrical efficiency are outside this estimate.

- [Scientific Reports 6, 21202 (2016), abstract, primary proton–boron-11 reaction](https://pmc.ncbi.nlm.nih.gov/articles/PMC4756368/)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)

### s04-006 · Annihilation

**9 × 10¹⁶ J/kg** · Recomputed · Partial support

Assume complete conversion of the combined rest mass of equal amounts of matter and antimatter. E/m = (299792458 m/s)² ≈ 8.99 × 10¹⁶ J/kg, rounded to 9 × 10¹⁶ J/kg. Recoverable energy can be lower.

- [NIST CODATA, Speed of light in vacuum, exact SI value](https://physics.nist.gov/cuu/Constants/Value/c.html)

### s04-007 · D–T mass defect

**17.6 MeV** · Recomputed · Supported

The neutral-atom mass difference (2.01410177812 + 3.0160492779 − 4.00260325413 − 1.00866491606) u times 931.49410372 MeV/u gives 17.5893 MeV, consistent with IAEA’s 17.589 MeV and rounded to 17.6 MeV. Electron rest masses cancel and binding corrections are negligible at this precision. The neutron share uses the separate split in Teofilo Eq. 2.1.

- [IAEA Technical Reports Series 357, Table 5.4, D–T channel, p. 49 (PDF p. 59)](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [NIST, Atomic Weights and Isotopic Compositions for Helium, helium-4 row](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=2)
- [CODATA 2022, neutron mass in u, PDF p. 47](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47)
- [CODATA 2022, atomic mass constant and energy equivalent, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49)
- [Teofilo, DIRD 30, Eq. (2.1), reaction energy split](https://documents2.theblackvault.com/documents/dia/AAWSAP-DIRDs/DIRD_30-DIRD_Aneutronic_Fusion_Propulsion.pdf)

### s04-008 · NIF target gain, Dec 2022

**1.54** · Recomputed · Supported

Fusion yield divided by laser energy at the target gives 3.15 MJ ÷ 2.05 MJ ≈ 1.5366, rounded to 1.54. The denominator excludes facility electricity.

- [LLNL, Achieving Fusion Ignition, December 5, 2022 shot](https://lmf.llnl.gov/science/achieving-fusion-ignition)

### s04-009 · NIF target gain, Apr 2025

**4.13** · Recomputed · Supported

8.6 MJ ÷ 2.08 MJ ≈ 4.1346 gives a target gain of 4.13. Holding laser energy fixed, the reported yield uncertainty contributes 0.45/2.08 ≈ 0.22 to the gain uncertainty. This excludes electrical losses.

- [LLNL, Achieving Fusion Ignition, April 7, 2025 shot](https://lmf.llnl.gov/science/achieving-fusion-ignition)

### s04-010 · Flashlamp energy

**330 MJ** · Source only · Supported

LLNL specifies nearly 330 MJ delivered to the flashlamps per shot and about 400 MJ stored. These nominal equipment figures lack the shot-specific metering needed to reconstruct delivered energy or whole-facility consumption independently.

- [LLNL, Power Conditioning System, opening two paragraphs](https://lmf.llnl.gov/about/how-nif-works/power-conditioning-system)

### s04-011 · Deuterium in seawater

**33 g/m³** · Source only · Supported

ITER quotes about 33 g/m³ of seawater. For scale only, reference water at D/H ratio R = 155.76 × 10⁻⁶ gives (10⁶/18.0153) × 2R/(1+R) × 2.01410177812 ≈ 34.82 g of D per tonne of water. Salinity, density and isotope variation prevent an exact reconstruction of the seawater figure.

- [ITER FAQ, Will fusion run out of fuel?](https://www.iter.org/faqs)
- [IAEA-TECDOC-1247, Table I, hydrogen isotope ratio of V-SMOW, PDF p. 46](https://www-pub.iaea.org/MTCD/Publications/PDF/te_1247_prn.pdf#page=46)
- [NIST, Atomic Weights and Isotopic Compositions for Hydrogen, D and T rows](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1)
- [NIST Chemistry WebBook, Water, molecular weight and gas phase thermochemistry, standard formation enthalpy (CODATA)](https://webbook.nist.gov/cgi/cbook.cgi?Name=water&cTC=on&cTG=on)

### s04-012 · Ocean inventory

**4.4 × 10¹³ tonnes** · Recomputed · Partial support

Apply ITER’s 33 g/m³ uniformly to NOAA’s ocean volume. 1.335 × 10⁹ km³ × 10⁹ m³/km³ × 33 g/m³ ÷ 10⁶ g/tonne = 4.4055 × 10¹³ tonnes, rounded to 4.4 × 10¹³. This estimates inventory only. Recoverability is unknown.

- [NOAA National Ocean Service, Where is all of Earth’s water?, ocean volume estimate](https://oceanservice.noaa.gov/facts/wherewater.html)
- [ITER FAQ, Will fusion run out of fuel?](https://www.iter.org/faqs)

### s04-014 · Tritium half-life

**12.3 years** · Recomputed · Supported

Following the NIST review, average the four latest adopted values in its Table 4. (4499 + 4503 + 4500 + 4499)/4 = 4500.25 days, or 12.321 years at 365.25 days/year. This reproduces 12.3 years from published evaluations. NIST recommends 4500 ± 8 days. No raw decay data were refitted.

- [Canadian Nuclear Safety Commission, INFO-0766, Standards and Guidelines for Tritium in Drinking Water, §1.1](https://www.cnsc-ccsn.gc.ca/eng/nuclear-safety-security/science-research-health/health/tritium/standards-and-guidelines-for-tritium-in-drinking-water/)
- [Lucas and Unterweger, Comprehensive Review and Critical Evaluation of the Half-Life of Tritium, Table 4, pp. 547–548](https://nvlpubs.nist.gov/nistpubs/jres/105/4/j54luc2.pdf#page=7)

### s04-015 · Zero-point contribution

**2 × 10⁷¹ GeV⁴** · Recomputed · Supported

One free mode per wave vector, zero-point factor 1/2, a sharp three-momentum cutoff and negligible mass give Λ⁴/(16π²) for cutoff Λ in natural units. The reduced Planck energy √(ℏc⁵/(8πG)) divided by 1.602176634 × 10⁻¹⁰ J/GeV gives 2.4353 × 10¹⁸ GeV. Substitution yields 2.2274 × 10⁷¹ GeV⁴, rounded to one significant digit. This is one regulator-dependent term.

- [Weinberg (1989), §III, Eqs. (3.5)–(3.6)](https://doi.org/10.1103/RevModPhys.61.1)
- [NIST, 2022 CODATA constants, gravitational constant and Planck units](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s04-016 · Cancellation precision

**>118 decimal places** · Recomputed · Supported

Compare the unrounded s04-015 term with the historical absolute bound near 10⁻⁴⁷ GeV⁴ on the sum. The base-ten logarithm of their ratio is about 118.35. This explains the quoted cancellation beyond 118 decimal places for that cutoff. It is a historical scale comparison, not measured precision.

- [Weinberg (1989), §III, paragraph following Eq. (3.6)](https://doi.org/10.1103/RevModPhys.61.1)

### s06-001 · Ideal nanotubes

**100–200 GPa** · Source only · Supported

The authors cite 100–200 GPa as a theoretical range for ideal single-walled tubes. At a reference modulus of 1 TPa, these stresses are 0.10–0.20 times the modulus. This comparison gives no fracture strain. We did not rerun the underlying atomistic models.

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, abstract](https://www.nature.com/articles/s41467-019-10959-7)

### s06-002 · Bundle stress

**80 GPa** · Source only · Supported

The abstract reports about 80 GPa by wall area and 43 GPa by engineering area. For the treated seven-tube bundle at 10.99% strain, 1247.9 nN / 15.8005 nm² = 78.98 GPa. The second printed area needs the packing correction, giving 1247.9 × 0.9069 / 26.2480 = 43.12 GPa. This is a pre-peak point. Peak tension is 1389.9 nN at 12.58%. One loading trace cannot recover the abstract values by averaging.

- [Bai et al. (2018), Carbon nanotube bundles with tensile strength over 80 GPa, abstract](https://www.nature.com/articles/s41565-018-0141-z)
- [Bai et al. (2018), Carbon nanotube bundles with tensile strength over 80 GPa, Supplementary Table S7 and note, pp. 10–11, CNTB-7 with STR treatment](https://static-content.springer.com/esm/art%3A10.1038%2Fs41565-018-0141-z/MediaObjects/41565_2018_141_MOESM1_ESM.pdf#page=10)

### s06-003 · Secant modulus

**1.0 TPa** · Recomputed · Supported

Assume zero initial stress and no slip at the grips. The rounded fracture point gives a secant modulus of 50 GPa / 0.05 = 1000 GPa = 1.0 TPa. The authors fitted 1.05 ± 0.08 TPa for the (15,8) tube. We did not refit the curve.

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Results, discussion of Fig. 2f](https://www.nature.com/articles/s41467-019-10959-7)
- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Supplementary Fig. 2, p. 4, (15,8) tube](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-019-10959-7/MediaObjects/41467_2019_10959_MOESM1_ESM.pdf#page=4)

### s06-004 · Outer-wall specific strength

**29000 kN·m/kg** · Recomputed · Partial support

Assign the load and mass to the outer wall alone. Using area πDt, 1340 nN / (π × 20 nm × 0.34 nm) = 62.73 GPa, reported as 63 GPa. Assume wall density 2200 kg/m³. Then 63 × 10⁹ / 2200 / 1000 = 28,636 kN·m/kg, about 29,000. Yu supplies the stress. The density assumption and exclusion of inner walls limit this illustration to the outer wall.

- [Yu et al. (2000), Strength and Breaking Mechanism of Multiwalled Carbon Nanotubes Under Tensile Load, pp. 638–639, Table 1, tube 5](https://utw10193.utweb.utexas.edu/Archive/RuoffsPDFs/85.pdf#page=2)

### s06-005 · Graphene strength

**130 GPa** · Recomputed · Supported

Use the nominal graphite spacing of 0.335 nm. The monolayer breaking force per width gives 42 N/m / (0.335 × 10⁻⁹ m) = 125.37 GPa, about 130 GPa to two significant figures. This converts the published indentation result to an equivalent stress.

- [Lee et al. (2008), Measurement of the elastic properties and intrinsic strength of monolayer graphene, pp. 385–388, abstract and graphite spacing](https://doi.org/10.1126/science.1157996)

### s06-006 · Graphene modulus

**1.0 TPa** · Recomputed · Supported

Divide the in-plane stiffness by the same nominal thickness. 340 N/m / (0.335 × 10⁻⁹ m) = 1.015 TPa, about 1.0 TPa for the monolayer. This conversion uses the published stiffness without refitting the indentation data.

- [Lee et al. (2008), Measurement of the elastic properties and intrinsic strength of monolayer graphene, pp. 385–388, abstract and graphite spacing](https://doi.org/10.1126/science.1157996)

### s06-007 · Ideal strength estimate

**≈ E/10** · Source only · Supported

The authors give E/10 as an order-of-magnitude estimate for ideal crystals. With E = 1 TPa, E/10 = 100 GPa. The example uses the published coefficient. It neither derives that coefficient nor accounts for loading direction or defects.

- [Nie et al. (2019), Approaching diamond’s theoretical elasticity and strength limits, Introduction, first paragraph](https://www.nature.com/articles/s41467-019-13378-w)

### s06-008 · Spun fibre strength

**4.2 GPa** · Source only · Supported

The paper reports 4.2 GPa. Taylor’s updated thesis gives a nominal Weibull strength of 4.2 ± 0.15 GPa from 17 specimens on one spool, with a maximum of 4.57 GPa. The relative quoted uncertainty is 100 × 0.15 / 4.2 ≈ 3.57%. The figure gives no numerical table of all 17 failures for a fresh fit.

- [Taylor et al. (2021), Improved properties, increased production, and the path to broad adoption of carbon nanotube fibers, abstract](https://www.sciencedirect.com/science/article/pii/S0008622320307193)
- [Taylor, Rice University dissertation, updated chapter 4, pp. 40–41, Fig. 4.5 and discussion](https://repository.rice.edu/bitstreams/1ef50c64-cd74-400c-b8d7-747066d18988/download#page=58)

### s06-009 · Single-tube range

**25–66 GPa** · Recomputed · Supported

Use central values in GPa for the πdt wall area with t = 0.34 nm. The entries are 66, 59, 57, 52, 47, 45, 44, 43, 43, 43, 43, 40, 40, 37, 36, 25. The minimum is 25 for (27,5) and the maximum 66 for (13,12). The 25–66 GPa sample range excludes error bars.

- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Supplementary Table 2, p. 9, all 16 experimental rows](https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-019-10959-7/MediaObjects/41467_2019_10959_MOESM1_ESM.pdf#page=9)
- [Takakura et al. (2019), Strength of carbon nanotubes depends on their chemical structures, Results, nominal area definition near Fig. 2f](https://www.nature.com/articles/s41467-019-10959-7)

### s06-010 · Strong coupling

**0.1180 ± 0.0009** · Recomputed · Supported

At the Z mass the PDG averages the lattice and non-lattice results without weights. (0.1184 + 0.1175) / 2 = 0.11795 rounds to 0.1180. The prescribed mean uncertainty is (0.0008 + 0.0010) / 2 = 0.0009. This reproduces only the final combination for 2023.

- [Particle Data Group (2024), Quantum Chromodynamics, p. 39, Eqs. (9.23)–(9.25)](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf#page=39)

### s06-011 · Fine-structure constant

**≈ 7.3 × 10⁻³** · Recomputed · Supported

Invert the recommended low-energy value 137.035999177(21). Its central value gives 1 / 137.035999177 ≈ 0.00729735256433, about 7.3 × 10⁻³. This checks reciprocal consistency within the same adjustment. Couplings at different scales do not predict a strength ratio.

- [CODATA recommended values of the fundamental physical constants, 2022 adjustment, Table XXXIII, p. 45, inverse fine-structure constant](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=45)

### s06-012 · Plasma lifetime

**≈ 10⁻²³ s** · Source only · Supported

CERN quotes a characteristic lifetime of about 10⁻²³ s for the quark–gluon plasma produced in heavy-ion collisions. Light travels 299792458 m/s × 10⁻²³ s ≈ 3 fm in this time. This checks the scale only. The report does not give event data to reconstruct lifetimes or establish a plasma size.

- [CERN, ATLAS observes top quarks in lead–lead collisions, 15 November 2024, paragraph on QGP lifetime](https://home.cern/atlas-observes-top-quarks-lead-lead-collisions/)
