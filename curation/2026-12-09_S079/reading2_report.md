# S079: second reading (ai-2, blind)

Francisco, W. A.; Knapp, M. J.; Blackburn, N. J.; Klinman, J. P. J. Am. Chem. Soc. 2002, 124, 8194–8195, doi:10.1021/ja025758s.
I read it from two phone photos of a paper copy: `8ad2e8d1-image.jpg` (p. 8194) and `48824a07-image.jpg` (p. 8195). I enlarged the text passages that carry numbers (crops in `img/`). The supporting information is not in hand. According to the source, it holds the input parameters and the model calculation (λ, ω_g) and no isotope-effect table. I did not look at any first reading.

## Rows produced
- enzymes: 1 (`PHM_RAT_WT`; organism uncertain, see below)
- steps: 1 (`PHM_RAT_WT_HIPP`)
- measurements: 4 (M0785–M0788)
- temperature: 1 (T0206)
- rates: 4 (R0462–R0465)

## Enzyme and step
- **Organism not printed.** Ref. 8 says only that PHM "was purified from a cell line constructed and kindly provided by Drs. Richard E. Mains and Betty A. Eipper, as described previously" (ref. 26, Jaron & Blackburn 1999, not opened). I assigned rat from background knowledge of the Mains/Eipper PHM catalytic-core preparation, not from the source. The UniProt accession P14925 (rat PAM) and EC 1.14.17.3 also come from background knowledge. **A curator should confirm all three against ref. 26 and UniProt.**
- **Construct.** It is very likely the catalytic core (PHMcc) rather than full PAM. The source does not say, so `variant` = WT. `pdb` is left empty. The structure cited in ref. 25 (Prigge 1997; 1PHM from memory, not looked up) is of the catalytic core.
- **Step.** H• abstraction from the glycine α-carbon of hippuric acid (p. 8194, "H• abstraction from the α-carbon of glycine"). `transfer` = H_atom. The acceptor is not named in the communication.

## Values entered

| row | value | exact place | as printed |
|---|---|---|---|
| M0785 | Dk intrinsic 10.4 ± 0.3, 37 °C | p. 8195 left col., paragraph "Choosing two temperatures" | "kcat, Dkcat and Dk are 34.4 ± 0.8 s−1, 1.37 ± 0.19 and 10.4 ± 0.3" |
| M0786 | Dk intrinsic 11.7 ± 0.7, 15 °C | same | "4.33 ± 0.12 s−1, 1.25 ± 0.23 and 11.7 ± 0.7" |
| M0787 | Dkcat 1.37 ± 0.19, 37 °C | same | see M0785 |
| M0788 | Dkcat 1.25 ± 0.23, 15 °C | same | see M0786 |
| T0206 | AH/AD 5.9 ± 3.2; Ea(D) − Ea(H) 0.37 ± 0.33 kcal/mol | pp. 8194–8195, sentence crossing the page break | "AH/AD = 5.9 ± 3.2 and Ea(D) − Ea(H) = 0.37 ± 0.33 kcal/mol" |
| R0462 | kcat 34.4 ± 0.8 s−1, 37 °C | p. 8195 left col. | as above |
| R0463 | kcat 4.33 ± 0.12 s−1, 15 °C | same | as above |
| R0464 | kchem 870 ± 60 s−1, 37 °C | same | "870 ± 60 s−1 at 37 °C" |
| R0465 | kchem 180 ± 20 s−1, 15 °C | same | "180 ± 20 s−1 at 15 °C" |

### Field decisions
- **Dk (M0785/M0786).**
  - `kind` intrinsic: the source calls Dk "the intrinsic deuterium IE".
  - `value_origin` combined: Northrop equation from competitive D(kcat/KM) and T(kcat/KM), with exponent 1.442 (p. 8194).
  - `quantity` kcat/KM, as the schema requires for Northrop values. `method` competitive.
  - `error_type` se: ref. 8 says "The standard error for the intrinsic isotope effect was calculated as previously described".
  - pH 6.0 and buffer from ref. 8. Temperatures 37 °C = 310.15 K and 15 °C = 288.15 K.
- **Dkcat (M0787/M0788).**
  - `kind` observed, `value_origin` ratio.
  - `method` noncompetitive: the source does not state the method, but an effect on kcat needs separate light and heavy rates (noted).
  - `error_type` not_stated. pH left empty, because ref. 8 gives conditions only for the competitive measurements.
- **T0206.**
  - Sign: the printed fit equation is DkIry = AH/AD exp{[Ea(D) − Ea(H)]/RT}, which is heavy minus light, so `dEa_kcal` = +0.37 with no conversion.
  - Range 5–45 °C comes from the text "AH/AD < kH/kD (5–45 °C)" (p. 8195), giving 278.15–318.15 K.
  - `n_temperatures` is empty. Fig. 1B shows 8 points, but points in a figure are not counted.
  - `kind` intrinsic ("A fit of the intrinsic primary IEs"). The fit method is ref. 14 (least-squares exponential fit of DkIry vs 1/T).
- **Rates (rule 4b).** Each quantity is printed at two temperatures.
  - kcat with unlabelled substrate, isotope H: R0462/R0463.
  - kchem, `quantity` other: R0464/R0465. It is a source-calculated estimate from kchem = [kcat(Dk − 1)]/(Dkcat − 1) (ref. 22). The notes say it is calculated. `error_type` other (propagated error: "considerable propagated error in these numbers").
  - **Borderline:** rule 4b does not explicitly address rate constants that the source calculates rather than measures. A curator may prefer to drop R0464/R0465.
- **Labelling pattern** of the deuterated and tritiated hippuric acid is not printed, so `heavy_other` = nd everywhere.
- **Oxygen** = nd on the competitive rows (Dk and the series). Ref. 8 says "under an atmosphere of oxygen", but neither "saturating" nor a concentration is printed. Oxygen is left empty on the kcat rows, which state nothing about oxygen.

## Numbers not entered, with the rule
- **Observed D(kcat/KM) and T(kcat/KM) vs temperature:** Fig. 1A only (rule 4).
- **Intrinsic Dk at the other temperatures:** Fig. 1B only (rule 4). Only 37 and 15 °C are printed as numbers.
- **"primary H/D IE of 10.5"** (p. 8195, left col.): no temperature is stated (rule 11). It is probably an average or representative value over the range.
- **Intrinsic α-secondary D IE, "average value ... 1.27 ± 0.09"** (p. 8194): an average over temperatures, with no single temperature (rule 11). It is also calculated from secondary tritium IEs that are shown nowhere as numbers.
- **"ΔH‡ of ca. 13 kcal/mol"**: an Eyring estimate for kchem from two temperatures. It is not an isotope effect and not an Arrhenius Ea of a printed series, and it is approximate ("ca."), so `Ea_light_kcal` is left empty (rules 4, 4b: nothing beyond what fits the field).
- **Semiclassical limits** (0.7 < AH/AD < 1.4; Ea(D) − Ea(H) = 1.2 kcal/mol; maximum value 7): reference values, not measurements (rules 1, 6).
- **Exponent 1.442:** a Swain–Schaad input, not an isotope effect (rule 4).
- **λ = 20 kcal/mol and ω_g = 45 cm−1 (PHM); λ 19.5 kcal/mol and ω_g 400 cm−1 (SLO):** model parameters, not isotope effects. The SLO values come from ref. 5 (rule 1).

## Arithmetic checks
- **Series against printed intrinsic values**, KIE = 5.9·exp(0.37/RT) with R = 1.98720e-3 kcal mol−1 K−1:
  - 310.15 K: 10.75, against printed 10.4 ± 0.3 (+3 %).
  - 288.15 K: 11.26, against printed 11.7 ± 0.7 (−4 %).
  - Both agree within the printed errors, and the sign is confirmed. With the opposite sign the predictions would be about 3.2, which is far off.
- **kchem = kcat(Dk − 1)/(Dkcat − 1):**
  - 37 °C: 34.4·9.4/0.37 = 873.9, printed 870 ± 60. Consistent.
  - 15 °C: 4.33·10.7/0.25 = 185.3, printed 180 ± 20. Consistent within rounding and the error.
- **ΔH‡ from 870 and 180 s−1 (two-point):**
  - Ea = 12.7 kcal/mol, so ΔH‡ = Ea − RT ≈ 12.1 kcal/mol (at the mean T). This matches "ca. 13" loosely; with the unrounded 873.9/185.3 the result is about the same.
  - For comparison, kcat alone gives Ea ≈ 16.7 kcal/mol.

## Inconsistencies and points for the curator
1. **"10.5" vs the fit.** The "primary H/D IE of 10.5" has no temperature. It lies between the printed 10.4 (37 °C) and 11.7 (15 °C) and is close to the fit at 37 °C (10.75). Not entered.
2. **AH/AD < kH/kD** is stated for 5–45 °C. The fit reproduces this: 10.6–11.5 against 5.9. No inconsistency.
3. **Dkcat at 15 °C** (1.25 ± 0.23) has a relative error of about 92 % on (Dkcat − 1). The source acknowledges the large propagated error in kchem.
4. **Conditions are split.** The text gives conditions only for the competitive measurements (ref. 8). The kcat and Dkcat conditions are in ref. 7 or unstated.

## Uncertain readings
- **Organism, UniProt and construct:** see "Enzyme and step". Assigned from background knowledge, not from the source.
- **Rates R0464/R0465:** source-calculated (borderline under rule 4b).
- **Oxygen coding:** "atmosphere of oxygen" coded nd. A curator might prefer `saturating`, but the source does not use that word.
- **All printed digits are sharp** in the enlarged crops. There is no doubt about any number.
