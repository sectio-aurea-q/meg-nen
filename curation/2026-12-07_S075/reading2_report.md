# S075: second reading (ai-2, blind)

Seymour, S. L.; Klinman, J. P. Biochemistry 2002, 41(27), 8747–8758, doi:10.1021/bi020054g.
Read from 17 phone photos of a paper copy (EXIF orientation 6, rotated with PIL into `photo_NN_rot.png`;
Tables 1 and 2 enlarged into `t1_p03.png`, `t2_p05.png`, `t2_p07.png`). I did not look at any first reading.

## Pages in hand

| page | photos |
|---|---|
| 8747 (title page, abstract, start of introduction) | **missing** |
| 8748 (introduction, Materials, start of Methods) | 02 |
| 8749 (Methods, eqs 1–4, start of Results) | 01 |
| 8750 (Table 1, Fig. 1, Fig. 2) | 03 |
| 8751 (Scheme 1, eq 5, kinetic complexity, AD/AT trend) | 04 |
| 8752 (Table 2, Fig. 3, footnote 2) | 05, 07 (the two readings of Table 2 agree number for number) |
| 8753 (Fig. 4, Discussion) | 06 |
| 8754 (Discussion) | 08 |
| 8755 (Discussion) | 09 |
| 8756 (Conclusions, Appendix) | 10, 13, 15 |
| 8757 (Appendix, refs 1–33) | 11, 12, 14, 16 |
| 8758 (refs 34–72) | 17 |

No supporting information in hand. The SI holds the per-temperature D/T KIEs ("The temperature dependencies of all the D/T KIEs are available in the Supporting Information", p. 8750) and kinetic parameters for several GOs (p. 8756). None of it is entered.

## Rows produced

- enzymes: 5 (`GOX_ASPNG_WT`, `GOX_ASPNG_REC320`, `GOX_ASPNG_DEGLY320`, `GOX_ASPNG_PEG350`, `GOX_ASPNG_PEG5000`)
- steps: 5 (`<enzyme_id>_2DG`, 2-deoxyglucose)
- measurements: 5 (M0762–M0766): D/T KIE at 33 °C, Table 1
- temperature: 9 (T0187–T0195): AD/AT from Table 2. Five use the full range (T0187–T0191); four use the 15–50 °C range (T0192–T0195)
- rates: 0 (header only)

I added these rows to a scratch copy of the repository and ran `tools/validate.py` on it. Every row passed. The copy has been deleted. No series row has dEa, so the sign check pairs none of them.

## Decisions

### Enzymes
- There are five forms in the present study (Table 1): Rec320 GO, Degly320 GO, PEG-350 GO, PEG-5000 GO and WT GO. Each gets one enzyme row.
- Rec205 GO and Degly205 GO appear only as earlier-study rows of Table 2, so they get no enzyme rows.
- `variant`: these forms are not mutants. Each is named as the source names it, with its construction from Table 1 and p. 8748.
- WT GO is commercial A. niger enzyme from Boehringer Mannheim. UniProt P13006 (GOX_ASPNG, reviewed, EC 1.1.3.4) was looked up on 7 Dec 2026.
- **Unverified:** the source treats the recombinant forms as surface variants of GO from A. niger. In the pages in hand it does not state the gene source of the yeast system (ref. 34, Frederick et al. 1990 JBC; the title is not printed). I took organism and accession over from the wild type, and the notes say so.
- `pdb` is empty. UniProt lists 1CF3, 1GAL, 3QVP, 3QVR, 5NIT, 5NIW and 9H7Z, and I did not check them one by one. Table 1 footnote c cites "the crystal structure of Degly GO" without an entry code.
- The source prints no EC number.

### Steps
- Donor: 2-deoxyglucose C1 (anomeric). Both labels sit at C1: [1-2H] and [1-3H] (p. 8748).
- `transfer = unknown`. In the pages in hand the source says only "C–H bond cleavage (k2)", "hydrogen transfer" and "C–H activation". It never says hydride, and it never names the acceptor atom, so the acceptor is written as "FAD (atom not named in the pages in hand)". Page 8747 may assign both; a reader with that page should check.

### measurements.csv (Table 1, p. 8750)
- The D/T KIE at 33 °C for each form:
  - Rec320 2.23 ± 0.07
  - Degly320 2.26 ± 0.05
  - PEG-350 2.22 ± 0.09
  - PEG-5000 2.25 ± 0.06
  - WT 2.24 ± 0.04
- 306.15 K, pH 9.0, 10 mM bis-tris-propane (footnote d).
- competitive, so `kcat/KM`: "competitive KIEs are always on kcat/KM", p. 8751.
- primary D/T, `heavy_other` 0. C1 carries one hydrogen, and the 14C reporter in [U-14C,1-2H] is not counted (rule 13).
- `kind = observed` (rule 5). The source treats the observed competitive KIE as attenuated by commitment (eq 5) and does not call these values intrinsic.
- `error_type = sd`, from the Methods on p. 8749: "All errors are one standard deviation."
- `n_measurements` is empty. The source gives 24 (WT) to 121 (Degly320) KIE measurements per form, but over the whole temperature range, not for the 33 °C value.
- `value_origin = nd` (a decision to be checked). Table 1 does not say whether the 33 °C value was measured at 33 °C or taken from the series. It also does not say whether the protium-contamination correction was applied: Table 2 footnote a states that correction for the Arrhenius data, and the Methods describe it in general terms. `ratio` would be the default reading under rule 14, and `corrected` is also possible.

### temperature.csv (Table 2, p. 8752)

#### What goes in the fields
- `AH_AX` holds AD/AT, light over heavy for D/T.
- Eq 1 (p. 8749) defines ΔΔH‡(T−L) as heavy minus light. Table 2 prints no ΔΔH‡ or ΔEa, so `dEa_kcal` is empty. The precedents are T0005/T0006 and T0159–T0162.

#### Full-range rows (T0187–T0191)
- Column AD/AT(full T range), present-study rows: WT 0.98 ± 0.18, Degly320 0.90 ± 0.05, Rec320 0.83 ± 0.05, PEG-5000 0.73 ± 0.04, PEG-350 0.76 ± 0.04.
- Range 0–50 °C (273.15–323.15 K), from p. 8751: "using the full temperature range (0–50 °C)".
- Temperatures with thermal denaturation were excluded from the fit (p. 8749), so the effective upper end may be lower for some forms.

#### 15–50 °C rows (T0192–T0195)
- Column AD/AT(int. est.): Degly320 0.81 ± 0.08, Rec320 0.62 ± 0.07, PEG-5000 0.55 ± 0.05, PEG-350 0.55 ± 0.05.
- Range 15–50 °C (288.15–323.15 K), from footnote b and p. 8751.
- WT GO: footnote b says the full range was used for WT, so its int. est. column repeats 0.98 ± 0.18. I entered one row only (T0187) and say so in its notes.

#### `kind` of the int. est. column (main decision, to be settled)
I entered these rows as **observed**. Footnote b says "the best estimate of the intrinsic value of AD/AT based on interpretation of the change in kinetic complexity". The text says "we use the estimates of the intrinsic AD/AT" and "the high-temperature region of the competitive KIE data approximates k2" (p. 8751).

I read "estimate" and "approximates" as a hedged identification (rule 5). The value is also obtained by restricting the range, not by a commitment correction. A reader could defensibly enter `intrinsic` instead.

#### Other fields
- These rows are not a branch of a broken fit, because no lower branch is fitted. `T_break_K` and `branch` are empty.
- `n_temperatures` is not printed.
- pH 9.0 is carried over from Table 1 footnote d, which describes the competitive KIE experiments. Table 2 itself states no pH. This should be checked.
- `Ea_light_kcal` is empty. The table's ΔH‡(kcat/KM,T) is for the tritiated substrate, which is the heavy isotope here. ΔH‡(kcat,D) is for [1-2H]-2-deoxyglucose on kcat, a different quantity. Neither is Ea of the light isotope of this series, and both are ΔH‡ rather than Ea. Both are named in the notes.
- The ± is one SD (Methods). `temperature.csv` has no `error_type` field.

### Left out
- **Table 2 earlier-study rows** (data sets "40" and "1"): WT 0.97 ± 0.07 and 1.25 ± 0.04; Degly205 1.13 ± 0.05 and 1.04 ± 0.08; Rec205 0.63 ± 0.05 / 0.57 ± 0.06 and 0.89 ± 0.04 / 0.81 ± 0.08. These are attributed to other work and left out under rule 1. The source has re-corrected them for H contamination (p. 8751), but they remain earlier-study data.
- **Table 1 kcat at 33 °C** (6.1, 5.9, 6.3, 5.5, 5.2 ± 0.3 s−1, measured with [1-2H]-2-deoxyglucose, footnote e): one temperature only, so rule 4b fails. kcat at eight temperatures from 4 to 45 °C (p. 8749) is not printed, only its ΔH‡.
- **ΔH‡ values in Table 2** (ΔH‡(kcat/KM,T) and ΔH‡(kcat,D)): activation enthalpies of a single isotope have no field (rule 4). They are named in the notes only.
- **Fig. 3 kcat/KM values and Fig. 2 KIEs**: plot only (rule 4).
- **Swain–Schaad exponents** (3.31 at 45 °C, 3.20 at 0 °C, Rec320, "data not shown", p. 8751): derived quantities, and the source prints no H/T KIE (rules 4 and 7). The H/T data are discussed (a break in the Degly320 H/T KIEs, p. 8751) but no number is printed.
- **TM, MW, correlation coefficients R, KM ≈ 17 mM at 5 °C, KM(O2) 20–300 µM**: not isotope effects.

## Inconsistencies and uncertain points in the source
1. On p. 8751 the text calls the two earlier studies "Jonsson (56)" and "Kohen et al. (1)". The data-set column of Table 2 gives "40" and "1", and ref. 40 is Grant & Klinman 1989, not Jonsson's 1995 thesis (ref. 56). This does not affect the rows entered.
2. p. 8753 has "PE-5000 GO", a typo for PEG-5000 GO.
3. In Table 2 the WT columns are identical, which footnote b explains. The 15–50 °C value is equal for PEG-5000 and PEG-350 (0.55 ± 0.05 both); both photos show the same.
4. The Appendix calls the expression for "fraternal conversion", a typo for fractional. It is not relevant to the data.
5. Readings: all Table 1 and Table 2 digits are clear on enlargement, and photos 05 and 07 agree for Table 2. The least sharp entries are the Table 1 ± values for PEG-350 ("0.09") and WT ("0.04"); I read them as printed and consider them certain.
6. Page 8747 is missing. The abstract may repeat or round some of these numbers, may state the transfer type, and may give further conditions. These are not checked.

## Points for whoever settles the readings
- `kind` of T0192–T0195 (observed vs intrinsic; rule 5, hedging).
- `value_origin` of M0762–M0766 (`nd` vs `ratio`/`corrected`).
- pH 9.0 in the temperature rows (taken from Table 1 footnote d).
- Organism and accession of the recombinant forms (gene source in ref. 34, not stated in the pages in hand).
- `transfer` and acceptor atom (page 8747 needed).
