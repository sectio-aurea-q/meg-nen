# S077: second reading (ai-2, blind)

Whittaker, M. M.; Ballou, D. P.; Whittaker, J. W. Biochemistry 1998, 37(23), 8426–8436, doi:10.1021/bi980328t.
I read it from 13 phone photos of a paper copy. Tables 1 and 2 were cropped and enlarged after EXIF rotation (`img/t1.png`, `img/t2.png`). I did not look at any first reading.

## Pages in hand (all eleven pages are present)

| page | content | photo |
|---|---|---|
| 8426 | title, abstract, introduction | f87b6192 |
| 8427 | Fig. 1, introduction, Materials and Methods (E.C. 1.1.3.9, *Dactylium dendroides*, substrate synthesis) | fd9dacac |
| 8428 | Methods (stopped flow at 4 °C, oxygraph), Fig. 2, start of Results | a63cbb5c |
| 8429 | Figs. 3–5, **Table 1**, Results (solvent KIE, enzyme-monitored turnover) | 7c2187b0 |
| 8430 | Figs. 6–7, Results (steady-state KIEs, temperature dependence), start of Discussion | 4561747a |
| 8431 | Discussion (Kd, kred of ref 29, eq 3–4) | f3959aed |
| 8432 | **Table 2**, eqs 5–9, Discussion | fed0d774 |
| 8433 | eqs 10–12, Fig. 8, Discussion | 52193821, 878c3923 (same page twice, they agree) |
| 8434 | Fig. 9, Discussion (temperature dependence, Ea(D) − Ea(H), AH/AD) | 051ef17a |
| 8435 | Discussion end, Conclusions, references 1–32 | 45ca3805, 17f50ca8 (same page twice) |
| 8436 | references 33–42 | ff574f3e |

The paper has no supporting information.

## Rows produced

- enzymes: 1 (`GAO_GIBZA_WT`)
- steps: 2 (`GAO_GIBZA_WT_MEGALP`, which is substrate C–H abstraction by the Tyr272 radical, and `GAO_GIBZA_WT_O2`, which is the O2 half-reaction)
- measurements: 11 (M0779–M0789)
- temperature: 1 (T0198)
- rates: 0 (header only)

## Enzyme and steps
- Galactose oxidase, E.C. 1.1.3.9 as printed (p. 8427). It was purified from *Dactylium dendroides* ATCC 46032, "identical to the *Fusarium* spp. strain NRRL 2903", and activated with ferricyanide (AGO).
- The source prints no accession. I took UniProt **P0CS93** from RCSB for PDB 1GOG (looked up 8 Dec 2026). The source bases its Fig. 1 on 1GOG, and RCSB lists no mutation for it. `pdb` = `1GOG`. I did not check other wild-type entries such as 1GOF, and I did not re-check the EC number in UniProt.
- **Step 1:** 1-O-methyl-α-D-galactopyranoside, C6 pro-S H → oxygen of the Tyr272 (Cys-Tyr) phenoxyl radical, `H_atom`. Sources for this: the abstract ("hydrogen atom radical abstraction by the active site tyrosine radical"), Fig. 9, and the Discussion on pp. 8433–8434.
- **Step 2:** H on the Tyr272 phenol (originally the substrate's pro-S H) → O2. Pages 8432 and 8433 and the Conclusions assign hydrogen atom transfer to both half-reactions. **The source hedges this:** on p. 8433 it says it "cannot distinguish whether our results are due to a KIE on the oxygen reaction or to a serendipitous similarity" of Kox and Kred. The step notes say so. A curator might set `transfer = unknown`, or leave the O2 rows out altogether.
- Label: 1-O-methyl-6,6′-di-[²H]-α-D-galactopyranoside. `heavy_other` = 1 (dideuterated centre, rule 13).

## measurements.csv

| id | step | value ± | T (K) | location | quantity / origin / O2 / solvent |
|---|---|---|---|---|---|
| M0779 | MEGALP | 21.1 | 277.15 | Table 1, H2O row, kH/kD | single_turnover / ratio / anaerobic |
| M0780 | MEGALP | 21.3 ± 2.5 | 277.15 | Table 1, D2O row; ± from Results p. 8429 | single_turnover / ratio / anaerobic / D2O |
| M0781 | MEGALP (solvent KIE) | 0.99 ± 0.05 | 277.15 | Results p. 8429 | single_turnover / ratio / anaerobic |
| M0782 | MEGALP | 24.1 | 277.15 | Results p. 8429 (turnover durations, Fig. 5) | other / ratio / nd / D2O |
| M0783 | MEGALP | 23.8 | 277.15 | Results p. 8430 top left | other / ratio / nd |
| M0784 | MEGALP | 24.3 | 277.15 | Table 2, kred, KIE | other / ratio / nd / D2O |
| M0785 | O2 | 7.8 | 277.15 | Table 2, kox, KIE | other / ratio / nd / D2O |
| M0786 | MEGALP | 22 | 277.15 | Fig. 6 legend, (kH/kD)red | other / combined / nd |
| M0787 | O2 | 8.5 | 277.15 | Fig. 6 legend, (kH/kD)ox | other / combined / nd |
| M0788 | MEGALP | 22.5 ± 2 | 277.15 | Results p. 8430 (temperature section); ± from Abstract | other / ratio / air |
| M0789 | MEGALP | 13 | 318.15 | Results p. 8430 ("approximately 13"); Abstract ("13") | other / ratio / air |

### Field decisions
- **pH 7:** All buffers are 50 mM sodium phosphate at pH 7 (Methods; Fig. 3 and Fig. 7 legends; Fig. 6 legend says pH 7.0).
  - The Fig. 5 legend (D2O turnover) states no pH. I used the pH 7 of the Methods, which says the buffers were prepared by weight in H2O or D2O.
  - I applied no pD correction.
- **4 °C** is 277.15 K. All stopped-flow work was at 4 °C (Methods p. 8428).
- **Quantity:**
  - Table 1 values are second-order constants of the anaerobic single-turnover reduction (pre-steady-state), so `single_turnover`.
  - Table 2 kred and kox, the Fig. 6 fit parameters and the oxygraph KIEs at 1 mM substrate are steady-state constants or rates. The source does not name them kcat/KM, so I used `other`. kred is the V/K for galactose in the ping-pong scheme; a curator may decide on kcat/KM.
- **Oxygen (rule 15):**
  - Table 1: `anaerobic`.
  - Enzyme-monitored turnover: O2 starts at 0.58 mM after mixing and is consumed to exhaustion, so `nd`.
  - Fig. 6 fits: fitted jointly at 360 and 88 µM, so `nd`.
  - Fig. 7 / temperature section: "solutions equilibrated with atmosphere", so `air`.
- **heavy_solvent:**
  - D2O for M0780 (Table 1 D2O row).
  - D2O for M0782, M0784 and M0785 (Fig. 5 legend: "buffer with D2O as solvent").
  - M0781 is a solvent effect, so the field is empty.
- **error_type:** `not_stated` for 21.3 ± 2.5, 0.99 ± 0.05 and 22.5 ± 2. The paper never says what its ± means. All other rows have `none`. `n_measurements` is empty everywhere.
- **kind:** observed throughout. The paper calls none of these values intrinsic.
- **value_origin:**
  - Table 1 and Table 2 KIEs: `ratio` (ratios of fitted rate constants).
  - Turnover-duration ratios: `ratio`, although the text says "corrected for AGO concentration". That correction only normalises each rate to its enzyme concentration and is not in the rule-14 list. `corrected` is the alternative.
  - Fig. 6 legend fit parameters: `combined`, because they come from fitting eq 9 to the measured KIEs. `nd` is the alternative.

## temperature.csv
**T0198** comes from the Fig. 7 series: oxygraph at 1 mM substrate, air, pH 7, 4–45 °C (277.15–318.15 K).
- **dEa:** `(Ea(D) − Ea(H)) = 10.4 kJ/mol` (p. 8434). 10.4/4.184 = **2.486** kcal/mol.
- **AH_AX:** `(AH/AD = 0.25)` (p. 8434).
- **Sign:** defined by the source, which says the slope of Fig. 7 is "equal to (Ea(D) − Ea(H))/R". The recompute below agrees.
- **Errors:** none printed for dEa or AH/AD.
- **n_temperatures:** not printed. Fig. 7 shows about 9 points; per the rules I did not enter them.
- **Ea_light:** not printed.
- **Range:** 4–45 °C is printed in the Results (p. 8430).

## Rates
None entered. Every rate constant in the paper is at one temperature (4 °C), so rule 4b excludes them:
- Table 1 kH/kD: 1.58/1.60 × 10⁴ and 7.49/7.52 × 10² M⁻¹ s⁻¹.
- Table 2 kred and kox.
- Fig. 6 legend kred,H and kox,H.
- kH⁻¹ = 0.0125 s and kD⁻¹ = 0.266 s (p. 8431).
- Abstract kred and kox.

The temperature series in Fig. 7 gives only KIEs and is a plot.

## Not entered, with the rule
- **Abstract:**
  - kred 1.59 × 10⁴ and 7.50 × 10² M⁻¹ s⁻¹ with "a KIE of 21.2". These are the means of the H2O and D2O rows of Table 1 (21.1, 21.3). The two rows are different conditions (`heavy_solvent`), not replicates, so I entered the rows and not the pooled average. Rule 4's average clause applies to replicate experiments.
  - "kH/kD = 8 ± 1 for the reduction of O2 to H2O2", with kox = 8 × 10⁶. This summarises the oxygraph fit, which the Fig. 6 legend prints as 8.5 and 5.1 × 10⁶ and the Discussion as 8 and 7 × 10⁶. I entered only the legend value (M0787). **Curator decision:** the abstract value is the only one with an error. See Inconsistencies.
  - "kred = 1.5 × 10⁴ ... kox = 8 × 10⁶": single-temperature rate constants (rule 4b).
  - "no detectable solvent isotope effect (<5%)": a bound, not a value.
- **Introduction (p. 8427):** kH/kD 7.7 (ref 10), 8.7 (ref 11), 3.1–3.9 (ref 12) and kH2O/kD2O = 1.55 (ref 13) are other workers' values (rule 1).
- **p. 8430:** "decreases significantly to a value near 8" (Fig. 6), "KIE (≈8) remains" and "the KIE of 22": approximate restatements that belong to the Fig. 6 fit, which is entered as M0786/M0787.
- **p. 8432:** "(18 s)/(0.76 s) gives an apparent full KIE (kH/kD = 24)": the uncorrected restatement of M0782 (18/0.76 = 23.7). Also the predicted durations 0.67 s and 14 s (predictions, rule 4).
- **p. 8433:** "kox,H = 7 × 10⁶ ... and (kH/kD)ox = 8": the same fit as the Fig. 6 legend, but with different numbers. Not entered as a duplicate; flagged.
- **p. 8433–8434, theoretical or hypothetical numbers:**
  - "KIE half that observed" (eq 12 argument).
  - Fractionation factor 0.8.
  - kH/kD = 9 (semiclassical limit).
  - 15–20 (bending modes, ref 36).
  - Secondary effects below 1.4.
  - H-atom KIE "between 7 and 10".
  - 5.8 kJ/mol upper limit (ref 38) and AH/AD limit 0.7–0.9 (ref 39).
- **p. 8431:** kred = 1.2 × 10⁴ M⁻¹ s⁻¹ (25 °C), the revised 4 × 10⁴ and the expected 6 × 10⁴ refer to the work of ref 29 (rule 1). kox = 1 × 10⁷ (p. 8435) is also ref 29.
- **Not isotope effects (rule 4):**
  - Kd = 180 ± 20 mM.
  - Km = 175 mM (ref 32).
  - Extinction coefficients.
  - k1 = 0.004 h⁻¹ decay.
  - Turnover durations 0.76 s and 18.0 s, and the turnover count of 53.
- **Conclusions:** "22-fold KIE" and "KIE of about 8" are restatements.
- **Plot-only values (rule 4):** Figs. 3, 4, 6 and 7 data points.

## Arithmetic checks
| check | result |
|---|---|
| Table 1 H2O: 1.58e4/7.49e2 | 21.09 (printed 21.1) |
| Table 1 D2O: 1.60e4/7.52e2 | 21.28 (printed 21.3) |
| Solvent effect, protio substrate: 1.58/1.60 | 0.9875 (printed 0.99); deutero 7.49/7.52 = 0.996 |
| Table 2 kred: 1.53e4/6.3e2 | 24.29 (printed 24.3) |
| Table 2 kox: 7.99e6/1.02e6 | 7.83 (printed 7.8) |
| Turnover: 18.0 × 11.2 / (0.76 × 11) | 24.11 (printed 24.1); uncorrected 18/0.76 = 23.68 ("24") |
| p. 8431: 0.266/0.0125 | 21.3 |
| Fig. 7 at 277.15 K: 0.25·exp(10400/(8.314·277.15)) | 22.8 (printed 22.5) |
| Fig. 7 at 318.15 K | 12.7 (printed "approximately 13") |
| Abstract means: (1.58 + 1.60)/2; (7.49 + 7.52)/2 | 1.59; 7.505 ("7.50"); 21.2 = mean of 21.1 and 21.3 |
| 10.4/4.184 | 2.4857, so 2.486 |

## Inconsistencies in the source
1. **O2 half-reaction KIE and kox,H appear with three sets of numbers:**
   - Fig. 6 legend: (kH/kD)ox = 8.5, kox,H = 5.1 × 10⁶.
   - Discussion (pp. 8432–8433), "fitting the experimental data to eq 9": 8 and 7 × 10⁶.
   - Abstract: 8 ± 1 and kox = 8 × 10⁶.
   - Table 2 (turnover, D2O) adds a fourth: 7.8 and 7.99 × 10⁶.
2. **kred,D differs between methods:** 7.49–7.52 × 10² (Table 1, stopped flow) against 6.3 × 10² (Table 2, turnover fit). The KIEs differ accordingly, 21.1–21.3 against 24.3. These are different methods, not misprints.
3. **Oxygen concentration in the turnover experiment:** "0.58 mM O2 after mixing" (p. 8429) against "585 µM O2" (p. 8432). These agree to within rounding.
4. **Atmospheric O2:** "20.9%" in the Fig. 6 legend, "approximately 21%" on p. 8432, both with 360 µM. Consistent.
5. **Solvent isotope effect:** the text gives 0.99 ± 0.05 without naming the substrate. It matches the protio-substrate ratio in Table 1.
6. **Sources of uncertainty, not errors:**
   - The abstract's 22.5 ± 2 carries an error that the Results text does not print.
   - The Results print the 45 °C value as "approximately 13"; the abstract prints it as plain "13".

## Uncertain readings and decisions for a curator
- All printed digits in Tables 1 and 2 are clear in the enlargements.
- Whether to enter step 2 (O2 half-reaction, M0785, M0787) at all, given the source's own hedge on p. 8433.
- `quantity` for the steady-state rows (`other` against `kcat/KM`).
- `value_origin` of M0782 (`ratio` against `corrected`) and of M0786/M0787 (`combined` against `nd`).
- M0789 ("approximately 13") may have been read off the Fig. 7 line.
- Whether the abstract's 8 ± 1 should replace the legend's 8.5.
- UniProt P0CS93 was taken from RCSB, not from the source.
