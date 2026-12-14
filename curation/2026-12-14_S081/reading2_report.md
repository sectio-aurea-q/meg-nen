# S081 — second reading (ai-2), blind

Source: Grant, K. L.; Klinman, J. P. Biochemistry 1989, 28, 6597–6605, doi:10.1021/bi00442a010.
Reader: ai-2. Files written: `<workdir>/reading2_enzymes.csv`, `reading2_steps.csv`, `reading2_measurements.csv`,
`reading2_temperature.csv`, `reading2_rates.csv` (header only), built by `<workdir>/scripts/build.py`.
The first reading and all other files of the working directory were not opened.

## Pages and photos read

All 23 photos were opened. None needed rotating or cropping; the close-ups were sharp enough.

| page | photos | used for numbers |
|---|---|---|
| 6597 | 01, 02 | 02 (abstract, Materials) |
| 6598 | 03, 04, 05 | 03 (Methods, eqs 1–8) |
| 6599 | 06 (full page), 07 (close-up of Table I), 08 (close-up of Table II) | Table I from 07, Table II from 08, text from 06 |
| 6600 | 09, 10 (full page), 11, 12 (close-ups of Table III), 13, 14 (close-ups of the figures) | Table III from 11 and 12 (the same in 09 and 10) |
| 6601 | 15 (6601 with the top of 6602 visible), 16 (close-up of Table IV), 17 (Figure 5) | Table IV from 16, text from 15 |
| 6602 | 18, 19 | text, eq 13–14 |
| 6603 | 20 (full page), 21 (close-up of Table V) | Table V from 21 (not entered) |
| 6604 | 22 | text |
| 6605 | 23 | only the reference list above the title of Luyten et al. was read as part of S081; nothing in it is entered |

The duplicate photos agree for every number read: Table I (06 and 07), Table II (06 and 08), Table III (09, 10, 11, 12), Table IV (15 and 16), Table V (20 and 21).

## Rows produced

- enzymes: 1 (BSAO_BOVIN_WT)
- steps: 1 (BSAO_BOVIN_WT_BZA)
- measurements: 16 (M0835–M0850)
  - M0835–M0838: Tables I and II, the 25 °C averages (1° H/T, 1° D/T, 2° H/T, 2° D/T)
  - M0839–M0844: Table IV, (kH/kD)stopped flow at 0, 5, 15, 25, 35 and 45 °C
  - M0845–M0850: Table IV, (kH/kD)steady state at the same temperatures. These are values the source calculated (see decision 6).
- temperature: 4 (T0212–T0215), Table III
- rates: 0

## Decisions

1. **Enzyme.** The ID is BSAO_BOVIN_WT, from the source's abbreviation BSAO plus the UniProt organism code. I looked up the UniProt accession, EC number and PDB entries on the web, because the source prints none of them. UniProt Q29437 (AOCX_BOVIN) is "Primary amine oxidase, liver isozyme", with the AltName "Serum amine oxidase", and gives EC 1.4.3.21. RCSB lists 1TU5 and 2PNC for it: both are bovine plasma copper amine oxidase from Bos taurus with no mutation, and 2PNC is in complex with clonidine. Both entries are listed in `pdb`. The source names the cofactor as PQQ, as was believed at the time. I note this and do not correct it.
2. **Step.** There is one step: benzylamine C-1 → not named. The source calls it "proton abstraction" (abstract, p. 6603), so `transfer` = proton. The source does not name the acceptor. The donor is written as H_S, following eq 13 (p. 6602: "H_S and H_R represent the primary and secondary positions"). The secondary effects belong to the same step, as `kie_type` secondary.
3. **Averages, not single experiments (rule 4).** Tables I and II print the result of each experiment and an average. I entered only the averages and listed the experiments in `notes`.
   - n_measurements = 5 for H/T and 6 for D/T. This rests on footnote a of Table I: "Each entry for (kD/kT)obs and (kH/kT)obs reflects a separate experiment". Table II's footnote a says "See footnote a, Table I".
4. **Error types.**
   - Table I averages: `sd`. Footnote c reads "Average values and standard deviations for measured isotope effects".
   - Table II averages: `not_stated`. Its footnote c says only "Average values of the isotope effects", and its footnote a refers only to footnote a of Table I, not footnote c.
   - Table IV stopped flow: `other`. Footnote a reads "Error bars refer to the deviation of multiple measurements from average values", which does not say which statistic. n_measurements is empty: p. 6599 says three to five runs were averaged at each temperature *before* fitting, so the number behind the ± is not stated.
   - Table IV steady state: `not_stated`.
5. **Swain–Schaad predictions not entered (rule 4).** I did not enter (kH/kT)calc = 38.7 ± 2.9 (Table I) or 1.176 ± 0.040 (Table II). Footnote b gives them as [(kD/kT)obs]^3.26, the prediction of the relation under test (eqs 10–12).
   - Also not entered: the Table V exponents (derived quantities, Schema "Derived quantities"), Figure 6 (plot only), and the semiclassical limits in the footnotes of Table III.
   - Also not entered: (kH/kD)^1.44 = 12.5^1.44 = 38 on p. 6599. The source attributes it to Palcic & Klinman (1983) (rule 1).
6. **Table IV (kH/kD)steady state entered as calculated values: likely to be disputed.** Footnote b reads: "These values are determined from the tritium isotope effects in Tables I and II, according to the relationship [(kH/kT)1°·(kH/kT)2°]^(1/1.44) = (kH/kD)steady state". I read this as "an effect for one isotope pair obtained from that for another" that the source reports as an isotope effect of the step. Rule 4 says such a value is entered, with notes saying it is calculated. The paper uses it to compare with the stopped-flow effects (k2 ≫ k3), not to test the Swain–Schaad relation. Indeed p. 6601 says the use of Swain–Schaad "is justified by the very close agreement…".
   - Coding: `value_origin` combined, `quantity` kcat/KM, `method` competitive (the tritium data behind it), `heavy_other` 1 (dideuterated centre, product of the primary and secondary effects).
   - A stricter reading might exclude these six rows as Swain–Schaad estimates printed beside a measured effect. This should be decided when the two readings are compared.
7. **Stopped-flow effects.** These are the pre-steady-state rate of BSAO reduction at saturating (20 mM) benzylamine, k3 of eq 15, so `quantity` = single_turnover and `method` = noncompetitive (separate [1,1-1H] and [1,1-2H] substrates).
   - `heavy_other` 1: footnote a says the measurements "were carried out with dideuterated benzylamines and therefore reflect both primary and secondary isotope effects".
   - `oxygen` anaerobic: p. 6599 reads "Anaerobic stopped-flow measurements"; the solutions were degassed with argon and scavenged with glucose oxidase.
   - The 10 °C entry in footnote a is a Km value only. Table IV has no 10 °C row.
8. **heavy_other for the tritium effects.** Primary H/T and primary D/T are 0.
   - In the competitive tritium method the light and heavy molecules differ only at the transferred position. For D/T, both carry D at the non-transferred C-1 position.
   - The remote 14C ring label is not counted (rule 13).
   - Secondary rows are left empty.
9. **value_origin.** Measured averages are `ratio`.
   - D/T rows (M0836, M0838) are `corrected`. The source corrects for the 1.3 % protium contamination of the deuterated 14C amine (eqs 2–9) and says that "in the absence of a correction, D/T isotope effects vary with fractional conversion".
   - Table IV steady-state rows are `combined`.
10. **kind.** Everything is `observed`.
    - The source never calls these values intrinsic.
    - p. 6602 says a D/T effect "is expected to be free" of complicating steps. That is said of the method and is hedged.
    - p. 6603 says a commitment trend, "if there is" one, "is very small", and that the effects "arise from a single rate-limiting proton abstraction step". This is not an assertion that the measured value *is* the intrinsic effect (rule 5).
11. **Temperature series (Table III).** Its header is "E_a(T) − E_a(L) (kJ/mol)". T is the heavy isotope, so the printed value is already heavy minus light by the source's own definition, and the sign is kept. I converted by ÷ 4.184 to four significant figures:
    - 14.2 → 3.394; 0.7 → 0.1673
    - 4.51 → 1.078; 0.48 → 0.1147
    - 0.96 → 0.2294; 0.15 → 0.03585
    - 0.068 → 0.01625; 0.136 → 0.03250

    Recomputing each effect at 25 °C from its series gives 36.9, 3.15, 1.19 and 1.05, against the printed 35.2, 3.07, 1.195 and 1.051. The factor-of-three check passes.
    - T range: 273.15–318.15 K ("extended to include the temperature range of 0–45 °C", p. 6599).
    - n_temperatures is left empty. The source prints no count, and Table V's six temperatures (45 … 0 °C) are a derived table, so I did not use them as the count. This is a candidate for disagreement.
    - Ea_light is empty: it is not printed for these series.
12. **Not entered from the text.**
    - E_a(D) − E_a(H) = 10.6 kJ/mol (p. 6601): an arithmetic combination of the Table III rows, apparently primary plus secondary for the dideuterated substrate.
    - E_a(D) − E_a(H) = 9.7 kJ/mol (p. 6604): the primary difference, 14.2 − 4.51.
    - Neither is a fitted series and neither has an A ratio.
    - Enthalpy of activation 66 kJ/mol (Figure 5, dideuterated), Ea(H) = 55 kJ/mol (calculated) and 58 kJ/mol ("data not shown"). These are activation energies of single rates, not isotope effects, and no stopped-flow isotope-effect series is fitted in the source, so no `temperature.csv` row can carry them as Ea_light.
13. **Rates.** None. Figure 5 shows k_obs only as a plot. The source prints no rate constant as a number, so rule 4b is not met. The Km values in footnote a of Table IV are not rate constants.
14. **Conditions fields.**
    - pH is 8.5 (the buffer pH). Notes record the stated drift from pH 8.4 at 0 °C to 8.6 at 45 °C.
    - `cosolvent` = "poly(ethylene glycol) 8000 50 mg/mL" on every row. It is present in both the steady-state and the stopped-flow solutions, added "to minimize temperature effects on protein stability". Whether PEG counts as a cosolvent is a judgement call.
    - `oxygen`: anaerobic for the stopped-flow rows. It is empty for the steady-state tritium rows and series, because their Methods do not mention oxygen.
    - No pressure, no heavy solvent.

## Most likely to need checking

- Decision 6: whether the six calculated Table IV (kH/kD)steady state values are admitted.
- n_temperatures empty versus 6.
- `cosolvent` PEG 8000.
- `not_stated` versus `sd` for the Table II averages.
- `other` for the stopped-flow errors.
- `corrected` versus `ratio` for the D/T rows.
