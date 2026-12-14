# S081, reading 1 (ai-1)

Grant, K. L.; Klinman, J. P. Biochemistry 1989, 28, 6597–6605, doi:10.1021/bi00442a010.
Files: `<workdir>/reading1_enzymes.csv`, `reading1_steps.csv`, `reading1_measurements.csv`, `reading1_temperature.csv`, `reading1_rates.csv`. The script that writes them is `<workdir>/scripts/make.py`; the originals were not modified.

## Pages and photos read (all 23 photos opened)

| page | photos | used for numbers |
|---|---|---|
| 6597 (title, abstract, introduction, Materials) | 01, 02 (duplicates, both sharp) | 02 |
| 6598 (Materials, Methods, eqs 1–8) | 03, 04, 05 (three shots of the same page) | 03 |
| 6599 (Tables I, II, eq 9, stopped-flow methods, Results) | 06 (whole page); 07 (crop of Table I); 08 (crop of Table II) | Table I from 07, Table II from 08, both checked against 06 |
| 6600 (Figs. 1–4, Table III, text) | 09, 10 (whole page); 11, 12 (crops of Table III and Fig. 3); 13, 14 (crops of the figures) | Table III from 12, checked against 11, 09 and 10 |
| 6601 (Table IV, Fig. 5, text) | 15 (whole page, slightly skewed); 16 (crop of Table IV); 17 (crop of Fig. 5) | Table IV from 16, checked against 15 |
| 6602 (eq 13, Fig. 6, Discussion, eq 14) | 18, 19 (duplicates) | 19 |
| 6603 (Table V, eq 15–16, text, footnote 4) | 20 (whole page); 21 (crop of Table V) | 20, 21 |
| 6604 (Discussion, first part of the references) | 22 | 22 |
| 6605 (rest of the references) | 23 | only the reference list above the title of Luyten et al. was read as part of S081 |

All duplicate photos give the same numbers, with no difference between them.

## Rows produced

- enzymes: 1 (BSAO_BOVIN_WT)
- steps: 1 (BSAO_BOVIN_WT_BZA)
- measurements: 16 (M0835–M0850)
- temperature: 5 (T0212–T0216)
- rates: 0 (header only)

## Decisions

### Enzyme and step
- ID `BSAO_BOVIN_WT`. BSAO is the paper's own abbreviation, and BOVIN is the UniProt organism code. The enzyme was purified from bovine serum "as previously reported to a final specific activity of 0.3 unit/mg (Summers et al., 1979)" (p. 6597).
- **Web look-up (allowed by the task, and stated in notes):** UniProt Q29437 (AOCX_BOVIN, "Primary amine oxidase, liver isozyme", alt. name "Serum amine oxidase (SAO)"), EC 1.4.3.21. PDB 1TU5 and 2PNC ("bovine plasma copper-containing amine oxidase"; 2PNC with clonidine). In both, the RCSB sequence is identical to UniProt 17–762, and residues 1–16 are the signal peptide. The source itself prints no EC number, accession or sequence.
- Step `BSAO_BOVIN_WT_BZA`: the substrate is benzylamine, and the donor is C-1 (H_S). The source says "H_S and H_R represent the primary and secondary positions of substrate" (eq 13, p. 6602). `transfer` = proton, because the abstract says "an enzyme-catalyzed proton abstraction reaction". The acceptor atom is not named. The source names the cofactor as PQQ, and I copied that name as printed, without comment.

### Measurements entered
1. **Table I, average (kH/kT)obs = 35.2 ± 0.8** (M0835) and **(kD/kT)obs = 3.07 ± 0.07** (M0836). Both are at 25 °C and pH 8.5 (table title), on V/K, so `quantity` = kcat/KM. The method is the competitive 3H/14C double label. Rule 4 says to enter the average, so the 5 and 6 single experiments are listed in notes. Footnote c says "Average values and standard deviations for measured isotope effects", so `error_type` = sd. `n_measurements` = 5 and 6, because footnote a says "Each entry … reflects a separate experiment".
2. **Table II, average secondary (kH/kT)obs = 1.195 ± 0.016** (M0837) and **(kD/kT)obs = 1.051 ± 0.011** (M0838), with n = 5 and 6. **error_type = not_stated.** Footnote c of Table II says only "Average values of the isotope effects", without "standard deviations". Footnote a refers back only to footnote a of Table I (the conditions and "separate experiment"). I did not carry the "sd" from Table I over, because that would be an inference.
3. **Table IV, (kH/kD)stopped flow** at 0, 5, 15, 25, 35 and 45 °C (M0839–M0844). These are anaerobic rates of BSAO reduction at saturating 20 mM benzylamine (k3, eq 15; Fig. 5 legend), so `quantity` = single_turnover, `method` = noncompetitive and `oxygen` = anaerobic ("Anaerobic stopped-flow measurements … made anaerobic", p. 6599). Footnote a says "carried out with dideuterated benzylamines and therefore reflect both primary and secondary isotope effects", so `kie_type` = primary and `heavy_other` = 1. For `error_type` I chose **other**, because footnote a says "Error bars refer to the deviation of multiple measurements from average values" and does not say whether that is a standard or a mean deviation. `n_measurements` is empty: "Three to five runs were carried out at each temperature and averaged" gives a range and no count per row.
4. **Table IV, (kH/kD)steady state** at the same six temperatures (M0845–M0850), with `value_origin` = **combined**. Footnote b: "These values are determined from the tritium isotope effects in Tables I and II, according to the relationship [(kH/kT)1°·(kH/kT)2°]^1/1.44 = (kH/kD)steady state". I entered them under rule 4 ("an effect for one isotope pair obtained from that for another"). The source reports them as the steady-state isotope effect of the step and compares them with the stopped-flow values. They are not the prediction of the relation under test: the text says the Swain–Schaad relation is "justified" and used for the calculation. Because they stand for dideuterated substrate, `heavy_other` = 1, `quantity` = kcat/KM, and `method` = competitive (the underlying 3H/14C data are competitive). The ± is not explained, so `error_type` = not_stated. As a check, (35.2 × 1.195)^(1/1.44) = 13.4 against the printed 13.5 at 25 °C.
5. **value_origin:** H/T rows are `ratio`. D/T rows (M0836, M0838) are **`corrected`**, because the Methods state "it was necessary to correct for a 1.3% protium contamination in deuterated, 14C-labeled amines" and give eqs 2–9 for "pure deuterated substrate". The text adds "Following correction, no systematic trends are observed". The correction is described for deuterated 14C samples in general, so I applied it to the secondary D/T row too.
6. **kind = observed** for all rows. Eq 14 writes T(V/K) in terms of an intrinsic Tk and a commitment C_H, but the source never says that a measured value *is* intrinsic. It says only that a commitment trend, if any, "is very small" (p. 6603), and that the D/T AL/AT "is expected to be free of ambiguity regarding the nature of rate-limiting steps" (p. 6602). Both statements are hedged or are about the method (rule 5).
7. **heavy_other.** Primary H/T = 0: the other C-1 position is H in both molecules. Primary D/T = 0: the other position is D in both the light (CD2) and the heavy (CDT) molecule. The remote ring-14C reporter is not counted. Secondary rows are left empty.
8. **Conditions:** 100 mM sodium pyrophosphate pH 8.5, 1 mM benzylamine, 3H/14C = 10/1, 5 mM NADH, catalase, and liver ADH coupling (p. 6598). `cosolvent` = **"poly(ethylene glycol) 8000 50 mg/mL"**, which is present in both the steady-state and the stopped-flow solutions. It was added "to minimize temperature effects on protein stability" (p. 6599), and I recorded it as an added polymer/viscogen. pH = 8.5 throughout, with a note that the steady-state pH varied "from pH 8.4 at 0 °C to pH 8.6 at 45 °C". Temperatures were converted with T + 273.15.
9. **oxygen:** empty for all steady-state rows, because the Methods do not mention oxygen or air. The stopped-flow rows are `anaerobic`.

### Temperature series (Table III, p. 6600)
- T0212–T0215 are 1° H/T, 1° D/T, 2° H/T and 2° D/T, all on V/K, competitive and observed. The range is 0–45 °C (273.15–318.15 K; p. 6600 says "extended to include the temperature range of 0–45 °C").
- **Sign:** the column heading is "Ea(T) − Ea(L) (kJ/mol)", which is heavy minus light, so the printed sign was kept. I also recomputed each series: AL/AT·exp(dEa/RT) at 298.15 K gives 36.9, 3.15, 1.193 and 1.048, against the printed 35.2, 3.07, 1.195 and 1.051.
- **Conversion** (÷4.184, 4 significant figures): 14.2 ± 0.7 → 3.394 ± 0.1673; 4.51 ± 0.48 → 1.078 ± 0.1147; 0.96 ± 0.15 → 0.2294 ± 0.03585; 0.068 ± 0.136 → 0.01625 ± 0.03250. The kJ/mol values are kept in `as_printed`.
- **n_temperatures is empty.** The number of temperatures in each fit is not stated. Table V lists exponents at 0, 5, 15, 25, 35 and 45 °C, "derived from data in Tables I and II and Figures 1 and 3", but this is not a statement of the number behind the fit. Points in the figures were not counted.
- **T0216, H/D, calculated:** p. 6604 says "the isotope effect on enthalpies of activation is very large, with Ea(D) − Ea(H) = 9.7 kJ/mol (Table III)". I entered this as dEa 2.318 kcal/mol, with AH_AX and the errors empty because none are printed. **There is a conflict in the source:** p. 6601 prints the same difference as "[Ea(D) − Ea(T)] − [Ea(H) − Ea(T)] = 10.6 kJ/mol (Table III)". The Table III values give 14.2 − 4.51 = 9.69, which matches 9.7. I entered 9.7 and recorded the conflict in notes. `heavy_other` = nd, because the H/T and D/T series differ in the non-transferred position.

### Not entered, and why
- (kH/kT)calc 38.7 ± 2.9 (Table I) and 1.176 ± 0.040 (Table II): these are Swain–Schaad predictions printed beside the measured effects (rule 4).
- The individual experiments in Tables I and II: averages were entered instead, with the experiments listed in notes (rule 4).
- The semiclassical limits in the Table III footnotes and in the text (27, 2.7, 0.6, 0.9, 0.7, 5.8, 8.3, 2.5 kJ/mol): these are literature limits, not measurements.
- Table V (exponents ln(kH/kT)/ln(kD/kT)): these are derived Swain–Schaad exponents (SCHEMA, derived quantities).
- "(kH/kD)^1.44 = 12.5^1.44 = 38" (p. 6599): this is a previous stopped-flow estimate attributed to Palcic & Klinman (1983) (rule 1).
- Figs. 1–6: values could only be read off the plots.
- Activation energies of the stopped-flow k3: Ea(D) / "enthalpy of activation" 66 kJ/mol, Ea(H) = 58 kJ/mol ("data not shown") and the estimate of 55 kJ/mol. No H/D isotope effect on the Arrhenius parameters of k3 is printed. The collection stores a light-isotope Ea only inside a series row, and adding one would require deriving dEa (66 − 58), which the source does not print. These are therefore reported here but not entered.
- Km values in Table IV footnote a: these are not isotope effects. The footnote lists seven temperatures (including 10 °C), while the table has six rows.
- **Rate constants:** none is printed as a number, since k_obs appears only in Fig. 5. rates.csv therefore has the header only.
