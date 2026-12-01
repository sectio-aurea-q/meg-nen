# Reading 2 (ai-2): S072, Basran, Patel, Sutcliffe, Scrutton, J. Biol. Chem. 276, 6234–6242 (2001)

DOI 10.1074/jbc.M008141200. I read the whole article with `pdftotext -layout`. I rendered pp. 6235–6239 and 6241 at 300 dpi and checked against the images: Table I, the legends of Figs. 2, 3, 4 and 6, the ΔΔH‡ sentence on p. 6236 and the deuterated substrate formulas in the Methods. Reading 2 is blind: I did not consult any other reading.

## Rows written
- `reading2_enzymes.csv`: AADH_ALCFA_WT (aromatic amine dehydrogenase, *Alcaligenes faecalis* IFO 14479). MADH is reused as `MADH_METME_WT`, from the same strain, *M. methylotrophus* sp. W3A1, so it gets no new row.
- `reading2_steps.csv`: AADH with dopamine, tryptamine and benzylamine, plus MADH with ethanolamine. All four have `transfer` = proton, based on p. 6234: "An active site base that abstracts a proton from the substrate initiates bond cleavage". That sentence is said of both enzymes. This matches the existing MADH_METME_WT_MA step.
- `reading2_measurements.csv`: four single-temperature KIEs (R2-M01–M04), taken from Table I.
- `reading2_temperature.csv`: three Eyring series (R2-T01 dopamine, R2-T02 benzylamine, R2-T03 ethanolamine).
- No `reading2_rates.csv`. Rule 4b requires the source to print rate constants of the same step at two or more temperatures. Here klim is printed at one temperature per substrate only: 25 °C, or 4 °C for tryptamine. The temperature series appear only as plots and fitted parameters.

## Judgement calls
1. **Quantity, method, kind.** I coded `quantity` = single_turnover: the values are stopped-flow limiting rates (k3, klim) of TTQ reduction in the reductive half-reaction. I coded `method` = noncompetitive and `kind` = observed. On p. 6238 the source speaks of "the variation in intrinsic KIE with different substrates", but this is a general argument and is not said of a particular measurement. The legends also call the rate constants "observed rate constants". Under rule 5 the rows therefore stay `observed`.
2. **value_origin.** All four KIEs are `ratio`: each is the ratio of klim(C-H) to klim(C-D), both fitted from the source's own data. The source applies no correction for the 94.4 % enrichment of the deuterated dopamine. Instead it omitted the first 30 ms of each transient and argues that the enrichment is sufficient.
3. **error_type and n_measurements.** `error_type` is `not_stated`. `n_measurements` is left empty: "at least five replica measurements" refers to each kobs at each concentration, not to the KIE.
4. **heavy_other (rule 13).**
   - Dopamine, CD2: 1.
   - Tryptamine, β,β-d2: 1.
   - Benzylamine, C6D5CD2NH2: 6. All seven C-bound H are labelled; the transferred one is not counted.
   - Ethanolamine, 1,1,2,2-d4: 3.
5. **Tryptamine label.** The source names its compound "tryptamine-β,β-d2" and treats it as C–D cleavage. In the phenethylamine convention, β is the carbon next to the ring, which is not the carbon whose C–H is broken. In a ring-based convention, β is the amine-bearing carbon. I entered the source's name unchanged, kept `primary`, and recorded the ambiguity in `notes`. A person should check this.
6. **Temperature of the ethanolamine KIE.** Table I footnote a (25 °C) is attached to the AADH rows only. I took 25 °C for ethanolamine from the abstract ("14.7 ± 0.2 at 25 °C") and from the Fig. 6 legend.
7. **Eyring results.** A′H:A′D goes into AH_AX and ΔΔH‡ into dEa_kcal, as SCHEMA.md requires, and `notes` say so. Ea_light is empty in all three series: the source prints only ΔH‡(C-H), and ΔH‡ is not an Arrhenius Ea. The ΔH‡ values are in `notes` and `as_printed`.
8. **Sign (rule 10).** Dopamine ΔΔH‡ is printed as "ΔH‡D − ΔH‡H = 0.7 ± 1.5 kJ mol−1", which is heavy minus light by the source's own definition. Recomputation check: 9.4·exp(0.7 kJ/RT) at 298.15 K = 12.5, against 12.9; the opposite sign gives 7.1.
9. **kJ to kcal conversion.** 0.7/4.184 = 0.1673 and 1.5/4.184 = 0.3585.
10. **Series with ΔH‡(C-H) and ΔH‡(C-D) printed but no difference (benzylamine, ethanolamine).** The decision: the row is entered with A′H:A′D, dEa_kcal and dEa_error stay empty, and both ΔH‡ values with their ± go into `as_printed` and `notes`. The reasons:
    - Rule 4 says nothing is computed in curating.
    - Existing row T0169 set the precedent: the curators did not convert printed ln A′ values into a ratio.
    - The error of a difference needs an assumption. This source's own ± for dopamine (1.5) matches neither the quadrature (0.99) nor the sum (1.4) of the two ± 0.7.
    - A difference formed by the curator could not be checked for sign against the source's convention. For benzylamine it would also carry the internal inconsistency described below.

    If the curator wants the difference, the values are −1.0 kJ/mol for benzylamine and +8.4 kJ/mol for ethanolamine. They should be marked as formed by the curator.
11. **Tryptamine temperature series (Fig. 3B).** Only the deuterated substrate was measured, so the source prints no isotope effect on the Arrhenius or Eyring parameters. I did not enter it; the collection has no field for a one-isotope ΔH‡. The values are ln A′D = 19.8 ± 0.5 and ΔH‡(C–D) = 53.5 ± 1.2 kJ mol−1.

## Not entered
- **MADH with methylamine** (Table I, column Methylamine: klim 175/10.4, KIE 16.8 ± 0.5, A′H:A′D 13.3, ΔH‡ 44.6/45.0). Footnote c says "Data taken from Ref. 8", so rule 1 applies. The collection already holds these values from S004.
- **Kd values and the "(k2 + k3)/k1" difference** (about 17 vs about 12 µM). These are effects on binding constants, not on rate constants.
- **Footnote 2, predicted upper secondary KIE of 1.15.** It is a prediction attributed to ref. 43.
- **"132 µM" Kd** from ref. 5.
- **Rate constants (klim, k3).** Rule 4b is not met; see above.

## Inconsistencies inside the source
- **Dopamine KIE.** It is printed as 12.9 ± 0.2 in the abstract, on p. 6236, in Table I and on p. 6238, but as "12.8 ± 0.2" on p. 6237. The ratio of the printed klim, 132/10.3, is 12.8. I entered 12.9 (Table I).
- **Dopamine klim(C-D).** Table I prints 10.3 ± 0.07 s−1; the Fig. 2 legend prints k3 = 10.3 ± 0.1 s−1. klim(C-H) is printed as 132 ± 1.0 in the table and 132 ± 1 in the legend.
- **Tryptamine KIE.** The printed klim give 503/9.25 = 54.4, against the printed 54.7.
- **Benzylamine.**
  - e^(21.8−20.6) = 3.3, against the printed A′H:A′D of 3.7.
  - With the printed ΔH‡ labels (C-H 68.1, C-D 67.1), the Eyring parameters predict a KIE at 298 K of about 2.2–2.5, against the measured 4.8.
  - With the two ΔH‡ values swapped, they give about 5.0–5.5. The labels in Table I and in the Fig. 4 legend may be swapped. The text only says ΔH‡H = ΔH‡D. Nothing was corrected.
- **Ethanolamine.**
  - The Fig. 6 legend says the fits are to Eq. 3, while the Methods say the MADH ethanolamine data were fitted with Eq. 2 (Hiromi).
  - The legend's buffer reads "10 mM Bis potassium phosphate"; the Methods say 10 mM potassium phosphate.
  - The printed ln A′H = 20.2 with ΔH‡ = 43.5 kJ/mol reproduces klim (about 14 s−1) only as an intercept of ln k. Eq. 5 defines a plot of ln(k/T), and the dopamine and tryptamine parameters are consistent with ln(k/T). The ratio A′H:A′D is unaffected.
  - e^(20.2−20.7) = 0.61, against the printed 0.57 ± 1.71.
- **Dopamine ΔΔH‡ error.** The printed ± 1.5 cannot be reproduced from the two ± 0.7.

## Not stated in the source
- Fitted temperature ranges and number of temperatures; the figures show only 1/T axes. T_min, T_max and n_temperatures are therefore empty.
- The meaning of ±.
- EC number, UniProt accession and PDB entries for AADH; to be looked up.
