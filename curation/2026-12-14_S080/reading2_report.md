# S080 – second reading (ai-2)

Source: Jonsson, T.; Edmondson, D. E.; Klinman, J. P. "Hydrogen Tunneling in the Flavoenzyme Monoamine Oxidase B". Biochemistry 1994, 33, 14871–14878, doi:10.1021/bi00253a026. I worked only from the phone photos in `<workdir>/photos/` and the rules in `<workdir>/docs/`. The source has no supporting information. I did not open the first reading.

## Pages and photos

| page | photos | used for numbers |
|---|---|---|
| 14871 | photo01 (sharp) | abstract: AH/AT 0.13 ± 0.03, AD/AT 0.52 ± 0.05 |
| 14872 | photo02 (sharp) | Materials, syntheses, >99 % D; noncompetitive buffers; O2 ~260 µM |
| 14873 | photo03 (sharp, rotated by EXIF; crops in `<workdir>/ai2/tmp/`), photo15 (blurred duplicate) | Tables 1 and 2, competitive methods, protium correction, Vmax/KM statement |
| 14874 | photo04 (sharp, Table 3 and the upper text), photo05 and photo14 (blurred duplicates of the whole page) | Table 3; text with AH/AT and AD/AT; eq 4; footnote 3 (read from photo05/photo14, blurred but legible in outline) |
| 14875 | photo06 (fair) | Figs. 1–2 legends; C = 0.6 simulation text (35.6, 1.54, 0.19) |
| 14876 | photo07 (fair), photo08 (upper half only, Fig. 3 plots), photo11 (blurred duplicate) | Fig. 3 legend (fit equations), secondary AH/AT 0.77 ± 0.15 and AD/AT 0.92 ± 0.04, 63 / 9 / 54 kJ/mol |
| 14877 | photo09 (fair), photo10 (blurred duplicate) | Discussion (exponents, intrinsic 36 / 1.54) – no entries |
| 14878 | photo12 (sharp), photo13 (duplicate) | mechanism statement (H-atom abstraction) |

Where there were duplicates, I compared them: the Table 1 and Table 2 numbers in photo03 are the same as in photo15, and the Table 3 numbers in photo04 are the same as in photo05 and photo14, as far as the blurred copies can be read. I read no number off a figure.

## Rows produced

- `reading2_enzymes.csv`: 1 row (AOFB_BOVIN_WT)
- `reading2_steps.csv`: 1 row (AOFB_BOVIN_WT_PMBA)
- `reading2_measurements.csv`: 46 rows (M0789–M0834)
- `reading2_temperature.csv`: 5 rows (T0207–T0211)
- `reading2_rates.csv`: header only

## Enzyme and step

- **Enzyme.** The source says "isolated from bovine liver mitochondria as described by Salach (1979)" and calls it "the 8α-S-cysteinyl flavin adenine dinucleotide (FAD)-dependent enzyme monoamine oxidase B". I looked up the UniProt accession, the mnemonic and the EC numbers on the web (UniProt REST): P56560, AOFB_BOVIN, EC 1.4.3.21 and 1.4.3.4. The source prints none of these. UniProt has no PDB cross-reference for bovine MAO-B, so `pdb` is empty.
- **Step.** Substrate: p-methoxybenzylamine. Donor: C1, the benzylic α-carbon. The source does not name the acceptor, so the field says that and names the flavin only as the enzyme's cofactor. I wrote `transfer` = `H_atom` from p. 14878: "the most straightforward mechanism which can be written for MAO-B involves a single-step hydrogen atom abstraction process…". The notes add that the introduction calls the nature of the step unknown, so this is the source's proposal. A first reading that chose `unknown` would have a defensible reason.

## Measurements

**Table 1 (pH 7.5; 2.0, 25.0 and 43.2 °C) and Table 3 (pH 6.1; 10.0, 15.0, 25.0, 30.0, 35.0, 40.0 and 43.0 °C):** 10 temperatures × 4 columns = 40 rows. The four columns are 1° kH/kT, 1° kD/kT, 2° kH/kT and 2° kD/kT.

- **quantity** is `kcat/KM`. Printed basis (p. 14873): "All isotope effects are on the second order rate constant Vmax/KM, since tritium is a trace label in these experiments".
- **method** is `competitive` (the competitive tritium method with the 14C reference, eq 1).
- **kind** is `observed`. The tables are titled "Observed Isotope Effects", and the source never says of these values that they are intrinsic.
- **error_type** is `sd`, from footnote a: "average of one experiment (5–7 timepoints), with standard deviation, unless otherwise stated".
  - Table 3 footnotes c and d: "Average and standard deviation of all time points of two / three individual experiments", so `n_measurements` is 2 or 3.
  - Table 1 footnote c: "Average of all time points of five individual experiments". This footnote names no other error type, so I kept `sd` under footnote a and set n = 5.
  - Rows without a footnote get n = 1 (one experiment). The 5–7 time points are in the notes.
- **value_origin.** The kD/kT rows, primary and secondary, are `corrected`: "Correction of isotope effects due to protium contamination in deuterated substrates was done as described by Grant and Klinman (1989), assuming a protium contamination in [1,1-2H2-UL-14C]-p-methoxybenzylamine of 3%". The kH/kT rows are `ratio`.
- **heavy_other** is 0 for the primary rows. In [1,1-1H2-1-3H] against [1,1-1H2-UL-14C], and in the 2H2 analogue, the non-transferred position carries the same isotope on the light and the heavy path. The remote 14C label is not counted. For the secondary rows the field is empty.
- **oxygen** is `air`. The competitive section says "using air-saturated buffers" and prints no number; the noncompetitive section gives ~260 µM.
- **conditions** come from p. 14873:
  - pH 7.5 in 0.10 M HEPES; pH 6.1 in 0.10 M phosphate
  - 0.1–0.5 units MAO-B and 6500 units catalase
  - amine 0.5–1.0 mM, 3H/14C about 10
  - 5 mM semicarbazide in most experiments
  - Triton X-100, which I put in `conditions`, not `cosolvent`, because it is a detergent and not a cosolvent or viscogen
- **as_printed** keeps the footnote letter, e.g. "21.43 ± 0.81 (footnote c)".

**Table 2 (25.0 °C, noncompetitive H/D, [1,1-2H2] substrate):** 6 rows, D(Vapp) and D(Vmax/KM) at pH 6.0, 7.5 and 9.0.

- **quantity.** D(Vapp) is written as `kcat`, with a note that it is an apparent Vmax at air oxygen. Footnote a: "Reported numbers are for O2 concentrations of ~260 µM (air saturation)… The values for D(Vapp) may therefore be slightly lower than for D(Vmax) (O2 is saturating)". The source says the Vmax/KM values "should not be affected by lack of saturation by O2".
- **oxygen** is `~0.26` (mM), from "~260 µM".
- **heavy_other** is 1 (dideuterated).
- **error_type** is `not_stated`: the footnote gives only "Data analyzed using a hyperbolic fit".
- **value_origin** is `ratio`.
- **Buffers**, by pH: 0.10 M sodium phosphate (6.0), 0.10 M HEPES (7.5), 0.10 M borate (9.0).

Temperature conversions: T(K) = T(°C) + 273.15, given to two decimals.

## Temperature series

**T0207 – primary H/T, pH 6.1, 283.15–316.15 K**

- **AH/AT = 0.13 ± 0.03** (p. 14874: "The values for the primary AH/AT and AD/AT obtained are 0.13 ± 0.03 and 0.52 ± 0.05"; also in the abstract).
- **dEa.** The source prints no energy difference for this series. It prints only the observed fit in the Fig. 3 legend: "ln(kH/kT) = 1536.7 − 2.036". The "/T" is missing in print; I read it as 1536.7/T, as in the other three equations of that legend.
  - dEa = 1536.7 K × R (R = 1.987204 cal mol⁻¹ K⁻¹) = **3.054 kcal/mol**. This conversion is mine, and the notes say so.
  - Sign: eq 4 is ln(kL/kT) = ln(AL/AT) − ΔEa/RT. A positive slope means Ea(T) > Ea(H), so heavy minus light is positive.
  - Check: 0.13·exp(3.054/RT) = 22.5 at 25 °C, against 21.98 ± 1.16 in Table 3. exp(−2.036) = 0.131.
  - dEa_error is not printed.
- **Fit method.** Footnote 3: the reported parameters come from a nonlinear fit to kL/kT = AL/AT exp(−ΔEa/RT), and the linear and nonlinear fits give the same results.
- **n_temperatures = 7.** The legends of Figs. 1 and 3 say the fitted data are those of Table 3, which has 7 printed temperatures. I counted no points in a figure.

**T0208 – primary D/T, pH 6.1**

- **AD/AT = 0.52 ± 0.05** (text and abstract).
- **dEa = 489.85 K × R = 0.9734 kcal/mol**, from "ln(kD/kT) = 489.85/T − 0.647" (Fig. 3 legend). The sign is positive by the same reasoning as T0207.
  - Check: 0.52·exp(0.9734/RT) = 2.69 at 25 °C, against 2.690 ± 0.086.
- The legend gives AD/AT as 0.53 (observed). I entered the 0.52 ± 0.05 of the text and recorded the 0.53 in the notes.
- Cross-check printed by the source: Ea(D) − Ea(H) = 9 kJ/mol. From my two dEa values, 3.054 − 0.9734 = 2.08 kcal/mol = 8.7 kJ/mol.

**T0209 / T0210 – secondary H/T and D/T, pH 6.1**

- AH/AT = 0.77 ± 0.15 and AD/AT = 0.92 ± 0.04 (p. 14876: "…the values being 0.77 ± 0.15 and 0.92 ± 0.04, respectively"). The text cites "Figure 1B"; the secondary plot is actually Figure 2.
- The source prints no slope for the secondary series, so dEa is empty. I did not read it off Fig. 2.

**T0211 – H/D difference, calculated by the source**

- p. 14876: "Ea(D)−Ea(H) = [Ea(D)−Ea(T)]−[Ea(H)−Ea(T)] = 9 kJ/mol (using the slopes in Figure 1)".
- 9 ÷ 4.184 = **2.151 kcal/mol**. The sign is the source's own (heavy minus light).
- AH_AX is empty because no AH/AD is printed.
- `Ea_light_kcal` is left empty. The 54 kJ/mol for protonated substrate is estimated as 63 kJ/mol minus 9 kJ/mol. The 63 kJ/mol is an "enthalpy of activation" from noncompetitive [1,1-2H2] initial rates at 10, 25 and 40 °C ("graph not shown"), and the source does not state the quantity. That is a different measurement.
- `method` is `competitive` because the slopes come from the competitive series.
- This row is a judgment call: it applies rule 4's "effect for one isotope pair obtained from that for another" to a series. If the settlement does not accept that, it can be dropped.

Error types: the ± of the series values is not stated in the source. `temperature.csv` has no error_type field, so this is noted in the rows.

## What I did not enter, and why

- **Exponents (1° exp, 2° exp) in Tables 1 and 3, the averages 3.13 ± 0.04 and 2.36 ± 0.13, and the exponents 2.57, 1.20, 3.08, 2.14, 3.31, 3.44, 3.10 and 2.34.** These are Swain–Schaad-type exponents, derived quantities that are not stored (SCHEMA, rules 4 and 7).
- **kH/kD = 8.4 at 25 °C, pH 7.5** ("comparable to a kH/kD isotope effect of 8.4 from the Schwain–Schaad relationship"). This is a Swain–Schaad estimate printed beside the measured effects (Table 2, 8.9 ± 1.6), which rule 4 excludes.
- **"21.4 ± 0.8" in the Results text.** It is the rounded Table 1 value (21.43 ± 0.81), not a separate measurement.
- **Simulated intrinsic values under an assumed commitment C = 0.6:**
  - primary kH/kT 35.6 (also "36") and secondary kH/kT 1.54 at 25 °C
  - calculated AH/AT 0.19 and AD/AT 0.59
  - the intrinsic fit lines ln(kH/kT) = 1561.3/T − 1.665 and ln(kD/kT) = 466.02/T − 0.535 (Fig. 3)

  The source calls these a "Simulation of intrinsic … isotope effects … assuming a temperature independent commitment", with C "assumed to have a fixed value of 0.6". C is assumed, not measured, and the source does not report these as the intrinsic effects of the step: the abstract says only that a commitment "cannot be rigorously ruled out". So they are not values the source calculates from its own measurements as the isotope effect of the step (rule 4).
- **Ea(D) 63 kJ/mol and Ea(H) 54 kJ/mol as such.** The table has no heavy-isotope Ea field. The 54 kJ/mol is estimated, and the quantity behind it is not stated (see T0211).
- **KM(O2) = 120 µM.** It is attributed to Walker (1987), and it is not an isotope effect.
- **Rate constants.** None is printed as a number. "20-fold", "13-fold" and "260-fold" are only ratios of rates, so `rates.csv` is header only.
- **Table 1 (pH 7.5) as a series.** The source fits no Arrhenius series to it.

## Status

Every row is `single` with `checked_by` = ai-2 and `extracted_by` empty. It is the second reading only and has not yet been compared with the first.
