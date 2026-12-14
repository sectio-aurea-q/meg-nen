# S080 — reading 1 (ai-1)

Source: Jonsson, T.; Edmondson, D. E.; Klinman, J. P. "Hydrogen Tunneling in the Flavoenzyme Monoamine Oxidase B". Biochemistry 1994, 33, 14871–14878, doi:10.1021/bi00253a026. Read only from the phone photos in `photos/`. The source has no supporting information. Rules followed: CURATION.md and SCHEMA.md.

## Pages and photos

| page | photos | used for reading |
|---|---|---|
| 14871 | photo01 | photo01 (sharp): abstract, introduction |
| 14872 | photo02 | photo02 (sharp): materials, synthesis of the labelled substrates, start of noncompetitive methods |
| 14873 | photo03, photo15 | photo03 (sharp) for Tables 1 and 2 and the methods. Photo15 is blurrier and agrees on every number. |
| 14874 | photo04, photo05, photo14 | photo04 (sharp, top half only) for Table 3. The lower half of the page (eqs 2–4, the AH/AT and AD/AT values, footnotes 2 and 3) is from photo05, read through an enhanced crop in `ai1/tmp/`, and photo14. Both are blurry; they agree with each other and with the table. |
| 14875 | photo06 | photo06 (only photo, slightly soft but readable): Figs 1 and 2 with their legends, eqs 5–9, C = 0.6 discussion |
| 14876 | photo07, photo08, photo11 | photo07 (the sharpest) with a zoomed crop for the Fig. 3 legend and the right column. Photo08 shows only Fig. 3; photo11 is blurry and agrees. |
| 14877 | photo09, photo10 | photo09 (sharper). Photo10 agrees. |
| 14878 | photo12, photo13 | photo12 (sharp). Photo13 agrees. |

All eight pages were read. The originals were not modified. Crops are in `ai1/tmp/`, and the script that writes the CSVs is `ai1/scripts/build.py`.

## Rows produced

- enzymes: 1 (`MAOB_BOVIN_WT`)
- steps: 1 (`MAOB_BOVIN_WT_PMBA`)
- measurements: 46 (M0789–M0834)
  - Table 1 (pH 7.5): 12 rows (M0789–M0800)
  - Table 3 (pH 6.1): 28 rows (M0801–M0828)
  - Table 2 (noncompetitive H/D, 25 °C): 6 rows (M0829–M0834)
- temperature: 5 (T0207–T0211)
- rates: 0 (header only)

## Enzyme and step

- **Enzyme.** The source names it monoamine oxidase B (MAO-B), "the 8α-S-cysteinyl flavin adenine dinucleotide (FAD)-dependent enzyme". It was "isolated from bovine liver mitochondria as described by Salach (1979)" (p. 14872).
  - Organism: Bos taurus.
  - The source prints no EC number, UniProt accession or PDB entry. I looked up UniProt on the web (rest.uniprot.org): P56560, AOFB_BOVIN, which gives EC 1.4.3.21 and 1.4.3.4. These are entered in UniProt's order and the notes say they were looked up.
  - UniProt lists no PDB entry for the bovine protein, so `pdb` is empty.
- **Step.**
  - Substrate: p-methoxybenzylamine.
  - Donor: the C1 (benzylic, α-carbon) C–H.
  - Acceptor: "8α-S-cysteinyl FAD (acceptor atom not named in the source)".
- **`transfer` = H_atom — a decision for the curator to check.** The introduction says "The nature of the hydrogen abstraction step is not known". The Discussion (p. 14878) concludes: "the most straightforward mechanism which can be written for MAO-B involves a single-step hydrogen atom abstraction process". I entered H_atom from that conclusion, and the step notes quote both passages. A stricter reading would enter `unknown`.

## Measurements: what was entered

### Tables 1 and 3: competitive effects, 40 rows

Every printed value in the four isotope-effect columns of both tables was entered: 1° kH/kT, 1° kD/kT, 2° kH/kT and 2° kD/kT.

- **Rows and conditions.**
  - Table 1: 2.0, 25.0 and 43.2 °C, pH 7.5, 0.10 M HEPES.
  - Table 3: 10.0, 15.0, 25.0, 30.0, 35.0, 40.0 and 43.0 °C, pH 6.1, 0.10 M phosphate.
  - Temperatures are converted as °C + 273.15.
- **Isotopes.** H/T and D/T, with `value` as light over heavy, exactly as printed.
- **quantity = kcat/KM.** The source says: "All isotope effects are on the second order rate constant Vmax/KM, since tritium is a trace label in these experiments" (p. 14873).
- **method = competitive.** These are 3H/14C competitive experiments (eq 1).
- **kind = observed.** Both tables are titled "Observed Isotope Effects…". The text also says only that observed prefactor ratios "are expected to be only marginally altered from their intrinsic values", which is a hedge, so rule 5 keeps `observed`.
- **error_type = sd.**
  - Footnote a: "Reported numbers are the average of one experiment (5–7 timepoints), with standard deviation, unless otherwise stated."
  - Table 1, footnote c: "Average of all time points of five individual experiments."
  - Table 3, footnote c: "Average and standard deviation of all time points of two individual experiments."
  - Table 3, footnote d: the same wording for three experiments.
- **n_measurements counts experiments:** 1, or 5 / 2 / 3 where a footnote mark stands, as marked in the tables. The notes say the SD is over time points. This is a decision: "5–7 timepoints" is a range, not a whole number, so I counted experiments instead.
  - The footnote marks are entered as printed. In Table 1 at 25 °C, c stands only on the two primary values, not on the secondary ones.
- **labelled_position.**
  - kH/kT: [1,1-1H2-1-3H]-p-methoxybenzylamine ("randomly tritiated") against the [1,1-1H2-UL-14C] reference.
  - kD/kT: [1,1-2H2-1-3H] against [1,1-2H2-UL-14C] (p. 14872).
  - Primary rows put T at the transferred position; secondary rows put T at the non-transferred C1 position.
- **heavy_other.**
  - Primary H/T = 0: the remaining C1 hydrogen is H in both the light and the heavy reaction.
  - Primary D/T = 0: the remaining C1 hydrogen is D in both.
  - The 14C reporter is not counted (rule 13).
  - Secondary rows are left empty, as the schema requires.
  - **A point to check:** the "dideuterated counts 1" clause of rule 13 might seem to apply to D/T. Taken literally, though, no non-transferred position differs between the CD2 light reaction and the CDT heavy reaction, so I entered 0.
- **oxygen = air.** The methods say "using air-saturated buffers" (competitive section, p. 14873).
- **value_origin.**
  - kH/kT rows: `ratio`.
  - kD/kT rows (1° and 2°): `corrected`. The source says "Correction of isotope effects due to protium contamination in deuterated substrates was done as described by Grant and Klinman (1989), assuming a protium contamination in [1,1-2H2-UL-14C]-p-methoxybenzylamine of 3%". This is stated for the deuterated substrates in general, not value by value; the notes say so.
- **Conditions** include ~0.1–0.5 units MAO-B, 6500 units catalase, 0.5–1.0 mM substrate, T/14C ratio ~10, 5 mM semicarbazide in most experiments, and reduced Triton X-100 at ~25× its CMC. Triton is a detergent, not a cosolvent or viscogen, so `cosolvent` is empty.
- **Duplicate in the text.** "21.4 ± 0.8" at 25 °C, pH 7.5 (Results, p. 14873) repeats Table 1's 21.43 ± 0.81. It was not entered again; M0793's notes mention it.

### Table 2: noncompetitive H/D at 25.0 °C, 6 rows

Values are D(Vapp) and D(Vmax/KM) at pH 6.0, 7.5 and 9.0. Buffers were 0.10 M phosphate, HEPES and borate respectively, each with 5 mg/mL reduced Triton X-100.

- **quantity.** D(Vapp) → `kcat`, with a note that it is an apparent V at subsaturating O2. D(Vmax/KM) → `kcat/KM`.
- **oxygen = ~0.260.** Footnote a says "Reported numbers are for O2 concentrations of ~260 µM (air saturation)", and the methods repeat ~260 µM. The footnote's remarks that D(Vapp) may be lower than D(Vmax) and that Vmax/KM should not be affected are in the notes.
- **error_type = not_stated.** The footnote says only "hyperbolic fit of initial rate vs [S]". n_measurements is empty.
- **Labelling and value_origin.** [1,1-2H2] against [1,1-1H2], ">99% D in the benzyl position". heavy_other = 1 (dideuterated). value_origin = `ratio`; no correction is stated for these rows.

## Temperature series (5 rows)

All five series are fitted to the data of Table 3: pH 6.1, 10–43 °C, so T_min 283.15 K and T_max 316.15 K. n_temperatures = 7 is taken from the seven rows of the table, not counted from a figure. Conditions and oxygen (`air`) are as for Table 3.

- **The source's fit and sign convention.** The fit is eq 4 / the Fig. 1 legend: ln(kL/kT) = ln(AL/AT) − ΔEa/RT. Footnote 3 says reported parameters come from a nonlinear fit, and "linear and nonlinear fitting of our data gives the same results".
  - A positive slope therefore means Ea(T) > Ea(L).
  - This agrees with the source's own Ea(D) − Ea(H) = [Ea(D) − Ea(T)] − [Ea(H) − Ea(T)] = 9 kJ/mol, positive (p. 14876).
  - So dEa (heavy − light) is positive. That is the source's convention, checked by recomputing.
- **T0207, primary H/T.**
  - AH/AT = 0.13 ± 0.03 (p. 14874 text and abstract).
  - dEa = 3.054 kcal/mol. **This is a conversion I made:** slope 1536.7 K × R (1.9872 cal mol⁻¹ K⁻¹), from the Fig. 3 legend's observed least-squares fit, printed "ln(kH/kT) = 1536.7 − 2.036" with the /T missing in print. Its intercept gives 0.13.
  - The source prints no ΔEa in energy units and no slope error, so dEa_error is empty.
  - Check: 0.13·exp(3.054/RT) = 22.5 at 25 °C, against 21.98 ± 1.16 in Table 3.
- **T0208, primary D/T.**
  - AD/AT = 0.52 ± 0.05 (text and abstract). The Fig. 3 legend says 0.53 (observed) for the same fit; this is in the notes.
  - dEa = 489.85 K × R = 0.9734 kcal/mol.
  - Check: 0.52·exp(0.9734/RT) = 2.69 at 25 °C, against 2.690 in Table 3.
- **T0209 and T0210, secondary H/T and D/T.**
  - AH/AT = 0.77 ± 0.15 and AD/AT = 0.92 ± 0.04 (p. 14876). The text refers to "(Figure 1B)", but the secondary plot is Figure 2; this is in the notes.
  - No slope or ΔEa is printed, so dEa is empty.
- **T0211, primary H/D.**
  - dEa = 9 kJ/mol / 4.184 = 2.151 kcal/mol. The source prints it as Ea(D) − Ea(H), calculated from the slopes of Figure 1. It is entered under rule 4 (an effect for one isotope pair obtained from another) and marked as calculated.
  - No A ratio is printed, so AH_AX is empty. No error is printed.
  - heavy_other = 1, because the D reaction is that of the dideuterated substrate.
  - The notes point out that the difference assumes the same Ea(T) in both series.
- **Ea_light is empty in all five.** The source gives only activation *enthalpies*:
  - 63 kJ/mol for the dideuterated substrate, from noncompetitive initial rates at 10, 25 and 40 °C; the kinetic parameter is not stated.
  - 54 kJ/mol for the protonated substrate, estimated as 63 − 9.
  - Neither belongs to the competitive kcat/KM series. They are recorded in the notes. A curator may decide to put 54 kJ/mol (12.91 kcal/mol) into T0211.
- **Error type of the A ratios:** not stated in the source. temperature.csv has no field for it.

## Not entered, and why

- **Exponents** (1° exp, 2° exp, the averages 3.13 ± 0.04 and 2.36 ± 0.13, and the 2.57 / 1.20 / 3.08 / 2.14 quoted in the text): these are Swain–Schaad-type derived quantities (SCHEMA, rule 7).
- **kH/kD = 8.4** "from the Schwain–Schaad relationship": a relation estimate (rule 4).
- **The intrinsic values simulated with an assumed commitment C = 0.6:**
  - primary kH/kT 35.6 (also "estimated as 36") and secondary kH/kT 1.54 at 25 °C;
  - the Fig. 3 intrinsic fits ln(kH/kT) = 1561.3/T − 1.665 (AH/AT 0.19 calculated) and ln(kD/kT) = 466.02/T − 0.535 (AD/AT 0.59);
  - the exponents 3.44 / 3.31 / 3.10 / 2.34.
  
  These are hypothetical calculations under an assumed C, not effects the source reports for the step.
- **Semiclassical limits** (0.6 and 0.9), and Huskey's calculated exponent of 2.8: not measurements of this step.
- **"Previously determined value for kH/kD using stopped flow kinetics (Walker, 1987)"**: no number printed, and it is earlier work.
- **Values read off Figs 1–3**: none taken.
- **Rate constants**: none printed as numbers. The source says Vmax/KM falls about 20-fold from pH 7.5 to 6.0 ("data not shown") and gives rate-change factors (260-fold, 13-fold), but these are not rate constants. rates.csv is header only.

## Points for the curator / second reading

1. `transfer` = H_atom or `unknown`.
2. heavy_other = 0 for the primary D/T rows.
3. The dEa of T0207 and T0208 was converted from the printed slopes (slope × R) rather than printed as an energy.
4. Whether the H/D series T0211 should be kept, and whether 54 kJ/mol belongs in its Ea_light.
5. n_measurements counts experiments rather than time points.
6. `kcat` was used for D(Vapp) measured at air-saturating, not saturating, O2.
