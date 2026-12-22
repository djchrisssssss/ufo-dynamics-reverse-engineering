# Section 4: Energy Sources — Nuclear Fusion and Beyond — References

## Primary Sources

1. [nif-ignition] LLNL. "Lawrence Livermore National Laboratory achieves fusion ignition." December 2022.
   - URL: https://www.llnl.gov/article/49306/national-ignition-facility-achieves-fusion-ignition
2. [iter] ITER Organization. Official website.
   - URL: https://www.iter.org/sites/default/files/media/2026-01/vol.1_ch.04_role_and_distinctive_feature_dv4qgd_v2_0.pdf#page=21
3. [cfs-sparc] Commonwealth Fusion Systems. SPARC project.
   - URL: https://www.cfs.energy/
4. [src-042] Miley, G. "Inertial Electrostatic Confinement Fusion." DIRD #9.
5. [src-045] Davis, E. "Concepts for Extracting Energy from the Quantum Vacuum." DIRD #24.
6. [src-046] Davis, E. "Quantum Tomography of Negative Energy States in the Vacuum." DIRD #36, January 11, 2011.
7. [src-047] Author redacted. "Aneutronic Fusion Propulsion." DIRD #30 (DIA-08-1011-003). The DIA list names V. Teofilo (I) and W. Culbreth (II). Their match to archive files #30 and #37 is unconfirmed.
8. [src-039] Winterberg, F. "Advanced Nuclear Propulsion for Manned Deep Space Missions." DIRD #11.

## Data Points Referenced

| ID | Metric | Value | Source |
|----|--------|-------|--------|
| s04-001 | Chemical combustion specific energy | ~1.34 × 10⁷ J/kg | NIST water vapour formation enthalpy |
| s04-002 | U-235 heat per unit fuel mass | ~8.2 × 10¹³ J/kg | DOE handbook, Tables 6–7 and following paragraph |
| s04-003 | DT fusion specific energy | ~3.37 × 10¹⁴ J/kg | IAEA Table 5.4 and NIST isotope masses |
| s04-004 | DD fusion specific energy | ~8.7 × 10¹³ J/kg | EFDA, slide 7, equal primary weights |
| s04-005 | p-B11 specific energy | ~7.0 × 10¹³ J/kg | Scientific Reports 6, 21202 |
| s04-006 | Antimatter specific energy | ~9 × 10¹⁶ J/kg | E = mc² |
| s04-007 | DT reaction energy | 17.6 MeV/event | IAEA TRS 357, Table 5.4, NIST mass difference (total) and DIRD #30 Eq. 2.1 (split) |
| s04-008 | NIF Dec 2022 gain | 1.54 | nif-ignition |
| s04-009 | NIF Apr 2025 gain | 4.13 | src-059 |
| s04-010 | NIF energy delivered to flashlamps | ~330 MJ | nif-power |
| s04-011 | Deuterium in seawater | ~33 g/m³ | ITER FAQ |
| s04-012 | Global ocean deuterium | ~4.4 × 10¹³ tonnes | s04-011 and NOAA volume |
| s04-013 | Global tritium production | Withdrawn | No traceable annual total |
| s04-014 | Tritium half-life | 12.3 years | Canadian Nuclear Safety Commission, INFO-0766 and NIST review, Table 4 |
| s04-015 | Illustrative one-field term | ~2 × 10⁷¹ GeV⁴ | Weinberg (1989), Eq. (3.6) |
| s04-016 | Required cancellation in the 1989 example | More than 118 decimal places | Weinberg (1989), text after Eq. (3.6) |

## Additional Sources (v1.2.1)

9. [src-059] Lawrence Livermore National Laboratory. "Achieving Fusion Ignition." LLNL NIF web page (accessed 2026-12-14).
   - URL: https://lmf.llnl.gov/science/achieving-fusion-ignition

## Notes

- [nif-power] [LLNL equipment description](https://lmf.llnl.gov/about/how-nif-works/power-conditioning-system) distinguishes stored energy from flashlamp input. Neither is a shot-specific facility total.
- Divide fusion yield by energy delivered to the target for each shot in src-059.
- [iaea-dt-q] [IAEA, D–T Q-value](https://nds.iaea.org/records/a8fmf-nx198/files/technical-reports-series-357.pdf?download=1#page=59) and [nist-hydrogen] [NIST isotope masses](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=1) supply inputs for the D–T calculation.
- [ITER Organization](https://www.iter.org/sites/default/files/media/2026-01/vol.1_ch.04_role_and_distinctive_feature_dv4qgd_v2_0.pdf#page=21) gives a mission target. Its [July 2024 plan](https://www.iter.org/sites/default/files/media/2024-07/baseline_press_conference_summary_july-2024_b.pdf#page=2) targeted 2039 for D–T operation.
- [Wurzel and Hsu](https://arxiv.org/pdf/2105.10954#page=8), Eq. (16) and Tables II and III, distinguish model assumptions behind ignition thresholds.
- [ITER Organization](https://www.iter.org/faqs) and [NOAA ocean volume](https://oceanservice.noaa.gov/facts/wherewater.html) supply the concentration and volume used for the ocean inventory.
- [Hero, Pneumatics, §50](https://www.gutenberg.org/files/77400/77400-h/77400-h.htm) describes steam-driven rotation. The text offers no forecast for fusion.

- [CODATA 2022, PDF p. 49](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=49) gives the atomic mass constant and its energy equivalent. The D–T check uses the [helium-4 atomic mass](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=2) and the [neutron mass](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=47).
- [Lucas and Unterweger, Table 4](https://nvlpubs.nist.gov/nistpubs/jres/105/4/j54luc2.pdf#page=7) gives four adopted half-lives averaging 4500.25 days. The authors recommend 4500 ± 8 days.
- [IAEA-TECDOC-1247, Table I, PDF p. 46](https://www-pub.iaea.org/MTCD/Publications/PDF/te_1247_prn.pdf#page=46) gives the V-SMOW isotope ratio for a scale check per tonne of reference water. The 33 g/m³ seawater estimate comes directly from ITER.
