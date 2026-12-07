# S074, second reading (ai-2)

Source: Chowdhury, S.; Banerjee, R. J. Am. Chem. Soc. 2000, 122, 5417–5418, doi:10.1021/ja994302g.
I read it from the two phone photos only. Both photos carry EXIF orientation 6. I rotated them upright and cropped them to zoom: `S074_p5417_up.png`, `S074_p5418_up.png`, `tab1.png`, `kie_col.png`, `kd_col.png`, `text.png`, `eq2.png`, `fn.png`. No supporting information was in hand. I did not look at any first reading.
The files were produced by `<workdir>/tools_r2/mk.py` (outside r2/, and outside the repository). I checked them with `tools/validate.py` on a temporary copy of the repository in a temporary directory: all rows pass, and the sign check pairs the new series with the six values within a factor of three.

## Entered

| file | rows | content |
|---|---|---|
| enzymes | 1 | `MCM_PROFR_WT`, methylmalonyl-CoA mutase, recombinant *P. shermanii* |
| steps | 1 | `MCM_PROFR_WT_MMCOA`: methyl carbon of methylmalonyl-CoA to the C5′ of the 5′-deoxyadenosyl radical, `H_atom` |
| measurements | 6 | M0756–M0761: k+2H/k+2D from Table 1 at 5, 10, 12, 15, 18 and 20 °C: 49.9, 43.1, 42.7, 39.9, 37.2 and 35.6 |
| temperature | 2 | T0186: AH/AD 0.078 ± 0.009 and Ea_D − Ea_H 3.41 ± 0.07 kcal/mol. T0187: ΔH‡D−ΔH‡H 5.9 kcal/mol (see the inconsistencies below) |
| rates | 6 | R0456–R0461: k+2D from Table 1, 0.89, 1.4, 1.9, 3.0, 4.6 and 6.1 s−1 at 5–20 °C |

## Decisions

- **Enzyme.**
  - The source prints no EC number, no UniProt accession and no PDB entry.
  - I looked up UniProt on rest.uniprot.org on 7 Dec 2026 (verified): P11653 is MUTB_PROFR, the large subunit, and P11652 is MUTA_PROFR, the small subunit. Both are reviewed, EC 5.4.99.2, *Propionibacterium freudenreichii* subsp. *shermanii*.
  - I entered both accessions, the large subunit first. That the heterodimer is meant is my own assignment; the source says only "methylmalonyl-CoA mutase".
  - `pdb` is empty. UniProt lists 1E1C and 1REQ–7REQ, but I did not check which of them are wild type, and the source uses none.
- **Step.**
  - Scheme 1 treats Co–C homolysis and H-atom abstraction as one step, k+2. The source calls it "hydrogen atom abstraction from the substrate", so `transfer` is `H_atom`.
  - The acceptor (C5′ of deoxyadenosyl) is not named explicitly in the text. Footnote 8 names the 5′ position of deoxyadenosine.
- **quantity = single_turnover.** k+2 is a pre-steady-state stopped-flow rate constant, obtained from fits of kobs against [S] (eq 1).
- **method = noncompetitive.** H and D were measured separately.
- **kind = observed (rule 5).** The source never calls the value intrinsic. Footnote 8 says the effects "may represent a lower limit".
- **value_origin = fit_T (rule 14).** Table 1 footnote b says that k+2H and k+2D were "obtained from the respective best fit lines shown in Figure 2". So each ratio is calculated from Arrhenius fits and stated at one temperature.
- **Errors.** No error is printed for the effects or for k+2, so `error_type` is `none` and `n_measurements` is empty. The "average of four experiments" in footnote a applies only to the kobs column.
- **heavy_other = 2.** The label is [CD3]-methylmalonyl-CoA, >99.5 atom % D.
- **pH and conditions.** pH 7.5, 50 mM potassium phosphate. These come from footnote 6, which describes the experiments with the deuterated substrate.
- **Rule 1.**
  - The Fig. 2 legend says the k+2H values "had been determined previously" (ref. 6a, the same authors, Biochemistry 2000). The isotope effect is formed in this paper from k+2H published elsewhere, so the KIE rows are entered and the credit is recorded in `notes`.
  - The k+2H rate constants themselves are not entered in rates.csv, because they are attributed to ref. 6a.
  - The "≥20 at 25 °C" estimate (ref. 4) is not entered.
  - The semiclassical limits (0.7–1 and 1.15 kcal/mol, ref. 5) are not entered.
- **Rule 4b, k+2D.**
  - Entered: the values are printed numbers, at stated temperatures, at six temperatures, with D in the transferred position.
  - `notes` say that they are values read off the Arrhenius fit line, not individual measurements.
  - Only the 5–20 °C values are printed, although D was measured from 5 to 37 °C.
- **kobs column (80 ± 4 … 267 ± 5 s−1) not entered.**
  - kobs = k+2[S]/(Kd+[S]) + kr is a composite that includes the reforming rate kr. It is not the rate constant of the hydrogen-transfer step.
  - The isotope of kobs is also not stated unambiguously. Footnote a says "(R,S)-methylmalonyl-CoA … see Figure 1", and Figure 1 is the CD3 substrate. Yet the numbers (80 s−1 at 5 °C) do not match the CD3 plateaus of Fig. 1 (about 10 s−1 at 5 °C). They fit the protiated substrate better, but that would be an inference. Rule 4b requires the row to state the isotope.
- **Temperature series T0186.**
  - Sign: eq 2 reads ln(k+2H/k+2D) = ln(AH/AD) + (Ea_D − Ea_H)/RT, so the printed 3.41 is heavy minus light and is entered as +3.41.
  - Range: T_min 278.15 K and T_max 293.15 K. This is the overlap of the stated ranges (H 5–20 °C, D 5–37 °C) and matches the Table 1 rows. The text does not say in words which points entered the fit.
  - `n_temperatures` is empty: it is not printed, and points in a figure are not counted.
  - `Ea_light` is not printed.
- **T0187 (ΔH‡D−ΔH‡H = 5.9 kcal/mol).**
  - Entered under SCHEMA ("Results of an Eyring analysis go into dEa_kcal"), with AH_AX and the range empty and no error.
  - Flagged as inconsistent (see below). The comparison may decide to drop it.

## Inconsistencies inside the source

1. **ΔH‡D−ΔH‡H 5.9 against Ea_D−Ea_H 3.41 kcal/mol.** These should be equal, because ΔH‡ = Ea − RT for each isotope. Separate slopes of the k+2H and k+2D values in Table 1 give about 3.8 kcal/mol (my own check). The 5.9 cannot be reproduced from anything printed.
2. **10 °C row.** 64.6 / 1.4 = 46.1, but the table prints 43.1. Rounding 1.4 (1.35–1.45) allows 44.6–47.9, so the difference is real. Entered as printed. All the other rows reproduce within rounding (12 °C: 43.6 against 42.7, within the rounding of 1.9).
3. **AH/AD and ΔEa against the table.** 0.078·exp(3.41/RT) gives 37.3 at 5 °C and 27.2 at 20 °C, against the printed 49.9 and 35.6, about 25 % low. A least-squares fit of the six Table 1 values gives about 3.54 kcal/mol and 0.082 (not stored). This is within the factor-three check.
4. **Who measured H.** The Results text says the studies used "5−37 °C and 5−20 °C with the deuterated and protiated substrates respectively", which reads as if both were measured in this study. The Fig. 2 legend and Table 1 footnote b attribute the H data to ref. 6a. I followed the explicit attribution.

## Uncertain readings

- **12 °C, k+2H/k+2D.** In the photo it is printed "42:7": a speck sits above the decimal point. I read it as 42.7, which is consistent with 82.8/1.9 = 43.6 within rounding.
- All other digits of Table 1 and the text values (0.078 ± 0.009, 3.41 ± 0.07, 5.9, 35.6, 49.9) read clearly at zoom.
