# S078: second reading (ai-2, blind)

Kohen, A.; Jonsson, T.; Klinman, J. P. Biochemistry 1997, 36, 2603–2611, doi:10.1021/bi962492r.
I read it from 10 phone photos of a paper copy (p. 2607 photographed twice). I did not look at any first reading or at any other file besides CURATION.md, SCHEMA.md and the S076 format example.

## Pages in hand (all nine pages are present)

| page | content | photo |
|---|---|---|
| 2603 | title, abstract, introduction | 6629b3c7 |
| 2604 | introduction end, Materials, synthesis of [1-2H]- and [UL-14C,1-2H]-2-deoxyglucose | 6a6c665d |
| 2605 | deglycosylation, Methods (competitive KIE, eqs 1–2) | 18625060 |
| 2606 | Fig. 1, Table 1 (glucose), Fig. 2, initial velocity methods, eq 3, Results start | adb8352c |
| 2607 | **Table 2**, Fig. 3, eqs 4–6, kinetic complexity | c6e9a1f3, 5f0c0b1d |
| 2608 | Table 3 (KM), Fig. 4, eq 7, Fig. 5, Discussion start | 40faffbe |
| 2609 | Fig. 6, Discussion | 6e9a3553 |
| 2610 | Discussion end, references | af9d794e |
| 2611 | references | c68a3a8c |

Both photos of p. 2607 agree number for number in Table 2 and in the text. The lower edge of p. 2604 and the top of p. 2605 join without a gap. No supporting information is mentioned.

## Rows produced

- enzymes: 2 new (`GOX_ASPNG_REC205`, `GOX_ASPNG_DEGLY205`)
- steps: 2 new (`GOX_ASPNG_REC205_2DG`, `GOX_ASPNG_DEGLY205_2DG`)
- measurements: 0 (header only)
- temperature: 7 (T0199–T0205)
- rates: 0 (header only)

## Decisions

### Enzymes and steps
- **Three glycoforms.** On p. 2605 the source says: "Both wild-type (molecular mass 155 ± 10 kDa) and recombinant (molecular mass 205 ± 15 kDa) glucose oxidases were deglycosylated ... to the same glycoform (molecular mass 136 ± 3 kDa)". It also says "the recombinant enzyme was used to produce the deglycosylated GO used below". p. 2607 and p. 2609 call the 155 kDa form "the wild-type enzyme" and the 205 kDa form "recombinant GO".
- **155 kDa = `GOX_ASPNG_WT`, reused.** Materials (p. 2604) list two commercial wild-type preparations. The Sigma enzyme (VII-S) is marked "for synthesis only". The Boehringer Mannheim enzyme (grade I, 211 units/mg) is therefore the wild type used for kinetics, which matches the existing row. Step `GOX_ASPNG_WT_2DG` is reused.
- **205 kDa = new `GOX_ASPNG_REC205`.** This is the recombinant enzyme from yeast, a gift of S. Rosenberg, Chiron (Frederick et al. 1990).
- **136 kDa = new `GOX_ASPNG_DEGLY205`.** This is the recombinant enzyme deglycosylated with endoglycosidase H and α-mannosidase.
- **Ids.** Both ids follow S075's names Rec205/Degly205. UniProt P13006 and EC 1.1.3.4 (printed p. 2603, 2604) are as for the wild type. I did not compare the sequences.
- **pdb left empty.** The only structure the source cites (Hecht et al. 1993) is of deglycosylated *native* GO, not of these preparations.
- **Steps.** These are copies of the WT step's donor and acceptor wording. The source speaks of "C–H bond cleavage", with FAD → FADH2, and names no acceptor atom. transfer = unknown.

### temperature.csv: Table 2 (p. 2607), "Values for AH/AT and AD/AT"
Reading (rows 136/155/205):

| glycoform | AH/AT | AD/AT |
|---|---|---|
| 136 | 0.84 (±0.34) | 1.47 (±0.09) |
| 155 | 1.28 (±0.18) | 1.30 (±0.10) |
| 205 | 1.46 (±0.20) | 0.89 (±0.04) |

In print, the AD/AT column sits about half a line higher than the AH/AT column. I matched the rows by order. The match is confirmed in two places:
- The abstract prints "1.47 (±0.09), 1.30 (±0.10), and 0.89 (±0.04) for the 136, 155, and 205 kDa glycoforms".
- The text (p. 2607) says "the value of 0.8 obtained with the full data set" for the 136 kDa H/T series.

Fields for these rows:
- **Entered as** T0199–T0204, `AH_AX` with its ±.
- **quantity and method:** `kcat/KM`, competitive. The KIE is T(V/K) from eq 1, with tritium and a [UL-14C] reporter (p. 2605).
- **kind:** observed. The source says the H/T KIE is "masked" by kinetic complexity. For D/T it only *assumes* an insignificant commitment ("This calculation assumes ..."). It never calls a value intrinsic, so rule 5 gives observed.
- **pH and conditions:** pH 9.0, 10 mM bis-tris propane (Fig. 2 legend; Methods p. 2605).
- **Temperature range:** "The temperature was varied from 0 to 45 °C" (p. 2606), so 273.15–318.15 K.
- **n_temperatures:** empty. It is not printed, and I did not count the Fig. 2 points.
- **dEa, Ea_light:** empty. Eq 2 defines E_T − E_L, but no value is printed.
- **heavy_other:** 0. C1 of 2-deoxyglucose carries one H, and the 14C reporter is not counted (rule 13). The exchangeable O–D of the deuterated substrate exchanges back in water and is not counted.
- **Labelled position (D/T):** the light partner is [UL-14C, 1-2H]-2-deoxyglucose. p. 2604 says its deuterium content "was not directly determined". This is noted in the rows.
- **oxygen:** empty. The pages say nothing about oxygen for the competitive KIE experiments. Pure oxygen (Fig. 4) applies only to the kcat measurements.
- **The ±:** Table 2 footnote a calls it "standard experimental error (calculated as described under Methods)". temperature.csv has no error_type field, so this is recorded in the notes.

### temperature.csv: T0205 (p. 2607, right column)
- **Entered:** "Using only the low-temperature region of the curve in Figure 2A, a KIE on the preexponential factor of 5.7 (±3.2) is calculated." This is a printed Arrhenius-prefactor isotope effect from the source's own data: the 136 kDa glycoform, H/T.
- **Range:** the curvature is described only as "under 15 °C", with no exact range or break. T_min/T_max are therefore empty, T_break_K is `nd` and branch is `low`.
- **Borderline:** a curator may decide that a sub-range fit of a curved plot (not a broken-line fit) should not take the `branch` fields. In that case, keep the row without branch and with T_break_K empty.

## Not entered, with the rule
- **Abstract, "enthalpies of activation are 8.1 (±0.4), 11.0 (±0.3), and 13.7 (±0.3) kcal/mol"** (136/155/205). These are the activation enthalpies of kcat for [1-2H]-2-deoxyglucose from Fig. 4 (oxygen-consumption assay, pure O2, 0.5 M substrate, Michaelis correction eq 7).
  - They are not isotope effects. The collection stores an Ea only as `Ea_light_kcal` of an isotope-effect series (rule 4, 4b).
  - They belong to a different quantity (kcat, noncompetitive) from the competitive T(V/K) series, so they cannot be put into Ea_light of T0202–T0204.
  - The Discussion (p. 2609) repeats them as "13.6" and "8.2".
- **kcat values:** plotted only in Fig. 4 (rule 4). The text says only "roughly 3-fold higher" (p. 2609), which is not a value.
- **Table 1 (p. 2606):** KM and kcat with glucose, 498/508/505 s−1 at 25 °C only. That is one temperature, a different substrate, and no isotope label (rule 4b).
- **Table 3 (p. 2608):** KM for O2 and 2-deoxyglucose at 25 and 45 °C. These are not rate constants or isotope effects (rule 4).
- **"kcat for oxidation of 2-deoxyglucose by GO is 50 s−1 at pH 5.6, 25 °C" and "1200 s−1 for glucose" (p. 2604):** attributed to Kriechbaum et al. 1989 (rule 1), and given at one temperature only (rule 4b).
- **Swain–Schaad exponents 3.26–3.34 (eqs 4–5) and 2.82–2.98 (Fig. 3 range):** derived quantities (rules 4, 7).
- **Semiclassical limits:** 0.6–1.6 (AH/AT), 0.9–1.2 or 1.22 (AD/AT). These are theoretical values from the literature (rule 1/4).
- **Commitment C_H ≈ 0.5 at 25 °C (p. 2607):** not an isotope effect. The intrinsic H/T KIE that the source "calculates" from eq 5 is not printed as a number.
- **Fig. 5 legend:** the earlier AD/AT values are from Jonsson (1994) (rule 1) and are plotted only. "Smaller by 20–25%" is not a value.
- **Figs. 2, 3, 4 and 5:** plot values only (rule 4).
- **pH study of the H/T KIE at 25 °C (p. 2605):** no numbers are printed.
- **Masses, specific activity (430 units/mg), yields, and O2 saturation (1150/920 µM):** not kinetic isotope data.

## Inconsistencies inside the source
1. **AD/AT for the 136 kDa form.** The Discussion (p. 2608) says "The experimental value of AD/AT of 1.46". Table 2 and the abstract print 1.47 (±0.09), and 1.46 is the AH/AT of the 205 kDa form. The p. 2609 text gives "approximately 1.5". I entered 1.47.
2. **AH/AT for the 136 kDa form.** The Discussion (p. 2608) says that for the 136 kDa form both AH/AT and AD/AT "appear to be significantly larger than unity". Table 2 prints AH/AT = 0.84 (±0.34), which is below unity, and the text on p. 2607 says "0.8". The statement perhaps refers to the low-temperature value of 5.7.
3. **Enthalpies of activation.** The abstract gives 8.1 and 13.7 kcal/mol. The Discussion (p. 2609) gives 8.2 and 13.6. These values are not entered.
4. **O2 saturation at 45 °C.** The text (p. 2608) says 0.9 mM, and Table 3 footnote a says 920 µM. These are consistent after rounding. The text's "KM rise to 276 µM at 45 °C" is consistent with the Table 3 values 280/280/270 (mean 276.7).
5. **Range of the Arrhenius fits.** The fitted range is stated once, in the Results (0 to 45 °C). The Fig. 2 axis (1/T ≈ 0.0031–0.0037) is consistent with this.

## Arithmetic checks
- 0 °C + 273.15 = 273.15 K; 45 °C + 273.15 = 318.15 K.
- The abstract and Table 2 agree for all three AD/AT values and errors.
- No dEa is printed, so no sign convention had to be fixed (rule 10). Eq 2 is k_L/k_T = A_L/A_T exp[(E_T − E_L)/RT], which is heavy minus light, consistent with the schema.
- Rough check of the low-temperature value against the full fit: 5.7 versus 0.84 is a 6.8-fold difference in intercept for the same data. That is plausible only with the curvature the source describes, and I cannot check it without the plotted points.

## Uncertain readings
- All the digits in Table 2 are sharp in both photos. The only uncertainty is the column offset, and the abstract and text resolve it.
- **WT = Boehringer preparation:** inferred because Sigma VII-S is "for synthesis only".
- **T0205:** whether to use the branch fields, or whether to enter the row at all, is borderline.
- **oxygen of the competitive series:** left empty because nothing about oxygen is printed for those experiments.

## Summary of rows
| id | step | value | location |
|---|---|---|---|
| T0199 | DEGLY205_2DG, H/T | AH/AT 0.84 ± 0.34 | Table 2, row 136 |
| T0200 | WT_2DG, H/T | AH/AT 1.28 ± 0.18 | Table 2, row 155 |
| T0201 | REC205_2DG, H/T | AH/AT 1.46 ± 0.20 | Table 2, row 205 |
| T0202 | DEGLY205_2DG, D/T | AD/AT 1.47 ± 0.09 | Table 2, row 136; abstract |
| T0203 | WT_2DG, D/T | AD/AT 1.30 ± 0.10 | Table 2, row 155; abstract |
| T0204 | REC205_2DG, D/T | AD/AT 0.89 ± 0.04 | Table 2, row 205; abstract |
| T0205 | DEGLY205_2DG, H/T, low-T region | AH/AT 5.7 ± 3.2 | p. 2607, right column |
