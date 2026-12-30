# Inconsistencies found in the primary sources

This list collects the inconsistencies inside the primary sources of MEG-NEN, and a few between sources, that were
found while the sources were read: in the two readings of every value and in the recomputations described in
`CURATION.md` (a printed isotope effect recomputed from the printed rate constants or Arrhenius parameters, a
difference recomputed from the two printed energies). The collection enters values as printed and does not choose
between two printed values of the same quantity; where a source prints a quantity twice, the record of the reading
says which place was entered and the other place is quoted in `notes`. An entry here describes what a source prints
and says nothing about the validity of the paper's conclusions. Each entry names the curation record in `curation/`
where the item is documented, and, where the record names them, the rows of `data/` that it concerns.

Row ids: `M` rows are in `data/measurements.csv`, `T` rows in `data/temperature.csv`. Every row id given here exists
in `data/`. Where a record is the second reader's report and the item is not repeated in the resolution of that
reading, this is said in the entry. Sources are named by id, first author and year as in
`sources/first_sources.csv`.

## A. Inconsistencies that bear on a number

### A1. Values printed differently, and values that do not follow from the source's own numbers

**S001 — Knapp et al. 2002**
- *Where:* Table 1, row Leu754→Ala. *Printed:* KIE 112 (11) at 30 °C; Arrhenius parameters AH/AD 3 (3), ΔEact 2.0 (0.5)
  kcal/mol. *Check:* the printed parameters give 83 at 30 °C; an AH/AD of 4 would give 111. Both readers re-read the
  digits on the page image. *MEG-NEN:* entered as printed (M0284, T0154). *Record:*
  `2026-11-10_second_reading_S001_S008_S010-S012/` (resolution, "Noted, nothing to decide"; report).
- *Where:* Introduction against Table 1, wild type. *Printed:* Eact 2.2 kcal/mol in the Introduction, 2.1 (0.2) in
  Table 1. *MEG-NEN:* the wild-type row carries a citation footnote and is not entered (rule 1). *Record:* as above.

**S002 — Meyer et al. 2008**
- *Where:* text p. 1147 against Table 1. *Printed:* "AH/AD (I553L and I553V) = 0.3 ± 0.30" in the text; Table 1 prints
  0.3 ± 0.2 (I553V) and 0.3 ± 0.4 (I553L). *MEG-NEN:* Table 1 values entered; the text value is in the notes of T0001
  and T0002. *Record:* `2026-11-06_second_reading/` (report).

**S006 — Basran et al. 2003**
- *Where:* p. 43978 against the Fig. 6 legend (oxidative half-reaction at 4 °C). *Printed:* 3.7 ± 0.3 in the text,
  3.7 ± 0.05 in the legend; the legend gives an aging time of 30 s for NAD2H, the text implies 10 s. *MEG-NEN:* text
  value entered (M0004); the legend value is in its notes. *Record:* `2026-11-06_second_reading/` (report).
- *Where:* Eyring analyses (p. 43976, p. 43977, Fig. 8). *Printed:* ΔΔH‡ errors of ±0.27, ±0.01, ±0.05 and ±0.05
  kJ/mol. *Check:* these are far smaller than the errors of the individual ΔH‡ values (±0.5 to 0.9 kJ/mol).
  *MEG-NEN:* entered as printed; notes of T0007–T0010 say so. *Record:* as above (resolution, point 5).
- *Where:* Fig. 8 legend. *Printed:* ln A′ of 2.3 (H2O) and 1.4 (2H2O) beside a solvent A′ ratio of 3.1. *Check:* the
  two ln A′ values correspond to about 2.5, not 3.1. *MEG-NEN:* the ratio is entered as printed (T0010); notes say so.
  *Record:* as above.

**S007 — Basran et al. 2001**
- *Where:* text p. 24585 against Table II (Y169F). *Printed:* ΔΔH‡ 3.02 ± 2.5 kJ/mol in the text, 3.0 ± 2.5 in Table II.
  *MEG-NEN:* Table II value entered (T0012); the text value is in its notes. *Record:* `2026-11-06_second_reading/`
  (report).

**S008 — Sikorski et al. 2004**
- *Where:* supporting information, Table 2, row 10 °C (intrinsic KIEs). *Printed:* H/T 5.91, H/D 3.72, D/T 1.75.
  *Check:* 3.72 × 1.75 = 6.51 against the printed 5.91; at the other five temperatures the three values agree within
  1.5 %. *MEG-NEN:* entered as printed, with a remark (M0451, M0452, M0453). *Record:*
  `2026-11-12_si_reading_S008/` (report; resolution, point 6).

**S009 — Wang et al. 2006 (DHFR G121V–M42W)**
- *Where:* Results against Methods. *Printed:* initial-velocity range 5–45 °C in the Results, 5–40 °C in the Methods.
  *MEG-NEN:* the series of this source carry no range (T0004–T0006). *Record:* `2026-11-06_second_reading/` (report).

**S011 — Agrawal et al. 2004**
- *Where:* Abstract against Results. *Printed:* the Abstract gives 5–45 °C; the Results name 5, 20, 30 and 40 °C and
  the axis of Fig. 2 prints 40, 30, 20 and 5. The Abstract gives AD/AT = 1.9 ± 0.25 and AH/AT = 6.8 ± 2.8, the Results
  1.90 ± 0.27 and 6.77 ± 2.78. *MEG-NEN:* 5–40 °C and four temperatures, Results values entered (T0165, T0166); notes
  record the Abstract. *Record:* `2026-11-10_second_reading_S001_S008_S010-S012/` (resolution, point 3; report).

**S012 — Cha et al. 1989**
- *Where:* Fig. 3 legend against p. 1329 (scanned pages). *Printed:* "ED − EH = 3/3 kJ/mol" in the legend, without ±;
  "3.3 ± 1.3 kJ/mol" in the text. *Check:* the series with 3.3 kJ/mol reproduces the ratio of the printed H/T and D/T
  averages (4.16 against 4.12 at 25 °C). *MEG-NEN:* text value entered (T0167); notes record the legend.
  *Record:* `2026-11-10_second_reading_S001_S008_S010-S012/` (resolution; report).
- *Where:* text against Table 3. *Printed:* secondary H/T average 1.35 ± 0.02 in the text, 1.35 ± 0.015 in the table.
  *MEG-NEN:* table value entered (M0297); notes quote the text. *Record:* as above (report).

**S013 — Wang et al. 2006 (DHFR G121V)**
- *Where:* Introduction against Table 1 (rates cited from refs. 11 and 30). *Printed:* 220 and 1.3 s⁻¹ in the
  Introduction, 228 ± 8 and 1.4 ± 0.2 s⁻¹ in Table 1. *MEG-NEN:* rates of other work, not entered. *Record:*
  `2026-11-07_second_reading_S013/` (report, Unclear 6).
- *Where:* P26 against P32. *Printed:* effect of the mutation on the activation parameters given twice: ΔΔH‡ 0.5 ± 0.5
  and TΔΔS‡ 3.5 ± 0.8 kcal/mol at 297 K, and ΔH‡ 0.5 ± 1.7 and TΔS‡ 3 ± 1 at 300 K. *MEG-NEN:* not isotope effects,
  not entered. *Record:* as above.
- *Where:* Methods against Results (noncompetitive KIE on kcat). *Printed:* pH 8.0 and 5–45 °C in the Methods; 20–45 °C
  at pH 9 for the initial-velocity Ea in the Results, followed by "under the same conditions" and a reference to pH 8.
  *MEG-NEN:* the value is not entered. *Record:* as above (Unclear 3).
- *Where:* article against supporting information Table 2S, 25 °C. *Printed:* intrinsic H/D 4.9 ± 0.2 in the article,
  4.91 ± 0.07 in the supporting table. *MEG-NEN:* article value entered (M0021); notes quote the table. *Record:*
  `2026-11-12_si_reading_S013_S019_S040_S041/` (resolution, point 1).

**S014 — Wang et al. 2006 (DHFR M42W), against S013**
- *Where:* S014, values for G121V taken from Wang et al. 2006. *Printed:* 6.7 ± 0.8, 3.8 ± 0.4 and 1.76 ± 0.07 (H/T,
  H/D, D/T). The published paper (S013, Table 1) prints 6.6 ± 1.3, 3.7 ± 0.5 and 1.8 ± 0.1. *MEG-NEN:* the published
  values stand (T0013–T0015); the S014 column is not entered. *Record:* `2026-11-07_second_reading_S014-S018/`
  (resolution).

**S016 — Sharma and Klinman 2008**
- *Where:* text against Table 1. *Printed:* kcat of the double mutant "one hundred fifty-fold" lower than WT and I553A;
  Table 1 gives about 130-fold. *Record:* `2026-11-07_second_reading_S014-S018/` (resolution).
- *Where:* supporting information Tables S1 and S2 against Table 1. *Printed:* the SI says that all data were
  "corrected to O2 saturation as needed" (Table S1: factors of 1.022 to 1.195 on the protio rate) and that the errors
  of kcat weight the fit. *Check:* both readers recomputed the fits; only the unweighted fit of the uncorrected values
  of Table S2 gives the Table 1 parameters, and kcat 2.21 (0.09) and Dkcat 128 (3) at 30 °C are the uncorrected values
  of Table S2 (with the factor 1.116 they would be 2.47 s⁻¹ and 143). The printed errors of the fitted quantities are
  met by no variant. *MEG-NEN:* entered as printed; notes of M0026 and T0021 say that they are the values without the
  O2 correction. *Record:* `2026-11-23_S016_supporting_information/`.

**S018 — Nagel et al. 2012**
- *Where:* text against Table 2 (wild type). *Printed:* Ea(D) − Ea(H) 0.1 kcal/mol in the text, with a reference to
  Table 2; Table 2 prints 0.2 (±0.2) and calls it Ea(T) − Ea(H) (footnote b); 0.1 stands only in SI Table S2.
  *MEG-NEN:* wild-type values are calculated from another paper and are not entered. *Record:*
  `2026-11-07_second_reading_S014-S018/` (resolution); `2026-11-23_S018_supporting_information/`.
- *Where:* text against Table 1. *Printed:* kcat said to fall 5- to 50-fold; Table 1 gives 3.2- to 58-fold. *Record:*
  `2026-11-07_second_reading_S014-S018/` (resolution).
- *Where:* Table 1 against SI Table S5. *Printed:* Table 1 is headed "at 30 °C"; for L176V and L176A, Table S5 has no
  row at 30 °C and Table 1 prints the values of the rows at 28.5 °C. *MEG-NEN:* M0029 and M0030 keep 30 °C as printed in
  the article; notes say so. *Record:* `2026-11-23_S018_supporting_information/`; `2026-11-23_si_values_S016_S018/`.
- *Where:* Table 1 against SI Table S5 (error of Dkcat). *Printed:* the same value carries different errors, e.g.
  L176Δ at 30 °C 4.4 ± 1.4 in Table 1 and 4.4 ± 0.3 in Table S5. *Check:* Table 1 prints the error propagated from the
  rate constants; the "Error" column of Table S5 matches the relative error. *MEG-NEN:* Table 1 values entered
  (M0029–M0033); for the values taken from Table S5 the error is propagated from the two rate constants, and
  `as_printed` keeps the printed pair (M0700–M0727). *Record:* `2026-11-23_si_values_S016_S018/` (decision 2).
- *Where:* SI Tables S1 and S2. *Printed:* Table S1, L176V: Ea values whose difference is 30.0 − 27.5 = 2.5, printed
  difference 2.4; Table S2, L176A: 17.2 − 15.9 = 1.3, printed 1.4 (as in Table 2 of the article). *MEG-NEN:* the
  printed difference is entered for L176A (T0023); the lower branch (Table S1) is not entered. *Record:*
  `2026-11-23_S018_supporting_information/`.

**S019 — Swanwick et al. 2006**
- *Where:* text against Fig. 3 and Fig. 4 legends. *Printed:* Ea(D) of the wild type 37.7 ± 0.7 kJ/mol in the text,
  ± 0.6 in the Fig. 3 legend; AH/AD 0.108 ± 0.04 (text) and 0.109 ± 0.043 (Fig. 4) for the wild type, 0.0025 ± 0.0007
  and 0.0024 ± 0.0004 for G121V. The text values come from separate Arrhenius fits of kH and kD, the legend values
  from the fit of the KIEs. *MEG-NEN:* the Fig. 4 legend fits entered (T0027, T0029); notes give the text values.
  *Record:* `2026-11-07_second_reading_S019-S023/` (resolution).
- *Where:* text against Fig. 3 legend. *Printed:* A_D 3.07 ± 0.81 against 3.07 ± 0.80 × 10⁸ s⁻¹. *Record:* as above
  (second reading report; not repeated in the resolution).
- *Where:* Fig. 4B legend against Methods and text. *Printed:* "pH 9.0 and 5.0" in the legend, pH 9.5 in the Methods
  and text. *MEG-NEN:* pH 9.5 entered (T0028); notes record the legend. *Record:* as above (resolution).
- *Where:* article against supporting information. *Printed:* 2.2 ± 0.2 at 40 °C and 2.72 ± 0.1 at 25 °C in the
  article; 2.2 ± 0.1 and 2.718 ± 0.073 in the supporting tables. *MEG-NEN:* article values entered (M0036, M0037);
  notes quote the tables. *Record:* `2026-11-12_si_reading_S013_S019_S040_S041/` (resolution, point 1).

**S020 — Hong et al. 2007**
- *Where:* text against Table 1. *Printed:* intrinsic H/T KIEs 3.25 ± 0.31 (wild type) and 3.17 ± 0.22 (Y94F) in the
  text, 3.2 ± 0.2 and 3.2 ± 0.3 in Table 1, so that the errors are exchanged. *MEG-NEN:* Table 1 values entered (M0041,
  M0047). *Record:* `2026-11-07_second_reading_S019-S023/` (resolution).
- *Where:* text against Table 2 (Y94F above 20 °C). *Printed:* E_T − E_H = −0.03 ± 0.30 kcal/mol in the text,
  0.03 ± 0.40 in Table 2. *MEG-NEN:* Table 2 entered (T0032). *Record:* as above.
- *Where:* footnote to Eq. 6 against text. *Printed:* KIE at zero CH2H4folate 1.8 ("see Figure 2") in the footnote,
  1.86 ± 0.10 (Figure 3) in the text. *MEG-NEN:* fitted values, not entered; named in the notes of M0044. *Record:* as
  above.
- *Where:* Fig. 1 legend against text and Fig. 4 legend. *Printed:* water 1.7 Å from Y94 in the Fig. 1 legend, 2.6 Å in
  the text and the Fig. 4 legend. *Record:* as above (second reading report; not repeated in the resolution).

**S021 — Yoon et al. 2010**
- *Where:* text against Fig. 5 caption. *Printed:* Arrhenius plot from −2.5 to 10.5 °C in the text, −2.5 to 10.0 °C in
  the caption. *MEG-NEN:* the fitted range −2.5 to 5.0 °C is entered (T0034). *Record:*
  `2026-11-07_second_reading_S019-S023/` (resolution).
- *Where:* Methods against Results. *Printed:* quench (aging) times 12–160 ms in the Methods, 10–120 ms in the Results.
  *Record:* as above.

**S024 — Valley and Fitzpatrick 2004**
- *Where:* text against Table 1 footnote b. *Printed:* rate enhancements of NAO given "at 25 °C", computed with
  kH = 4800 M⁻¹ s⁻¹, which footnote b places at 27 °C. *MEG-NEN:* the KIE is entered at 27 °C (M0079). *Record:*
  `2026-11-07_second_reading_S024-S028/` (resolution).

**S025 — Pavon and Fitzpatrick 2005**
- *Where:* Table 2 against Table 1 (PheH and Δ117PheH). *Printed:* Dk1 12.4 and 12.1 at 30 °C. *Check:* the Table 2
  Arrhenius parameters give about 9.7, within the errors of AH/AD. *MEG-NEN:* entered as printed (M0080, M0081, T0052,
  T0053). *Record:* `2026-11-07_second_reading_S024-S028/` (resolution).
- *Where:* note added after ASAP publication. *Printed:* corrections to paragraphs 4 and 5 and to Fig. 1. The PMC page
  that was read does not show whether it holds the corrected version. *Record:* as above.

**S026 — Bandaria et al. 2009**
- *Where:* supporting information Table S3, row 5 °C, intrinsic H/D. *Printed:* 3.14, where the other four
  temperatures have 3.38 to 3.43 and the H/T and D/T values of the same row are in line with their neighbours. *Check:*
  a weighted fit of the five printed values reproduces the article's parameters for H/T and D/T but not for H/D (5.2
  and −0.27 against the printed 3.5 and −0.02). *MEG-NEN:* entered as printed, with a note (M0313). *Record:*
  `2026-11-12_si_reading_S014_S026/` (resolution, point 5).

**S027 — Carr and Klinman 2014**
- *Where:* Table 1, I219A. *Printed:* positive ΔEa (1.1 ± 0.5 kcal/mol), which means a KIE that falls with temperature,
  and an extrapolated 30 °C KIE of 164 ± 26 above the 20 °C value of 155 ± 7 (within its error). *MEG-NEN:* the 20 °C
  value and the series entered (M0097, T0060); extrapolated values not entered. *Record:*
  `2026-11-07_second_reading_S024-S028/` (resolution).

**S030 — Anandarajah et al. 2013**
- *Where:* Abstract against Results and Fig. 2 legend. *Printed:* temperature range 25–55 °C in the Abstract,
  15–40 °C in the Results and the legend. *MEG-NEN:* 15–40 °C entered (T0064); notes give the Abstract's range.
  *Record:* `2026-11-07_second_reading_S029-S033/` (resolution, point 2).
- *Where:* Abstract against Introduction. *Printed:* optimal growth "around 35 °C" and "in the neighborhood of 30 °C".
  *Record:* as above (resolution).
- *Where:* Kinetic measurements against Table 1 footnote a. *Printed:* enzyme 50–60 nM against 1.32–3.68 µM.
  *Record:* as above.
- *Where:* two passages on the same 5 kJ/mol difference. *Printed:* "7 to 8-fold" and "the reciprocal of 8–9".
  *Record:* as above.
- *Where:* text. *Printed:* "βo is less than KMβ/15,000"; this does not hold for 10 µM glucose and KMβ = 15 mM.
  *Record:* as above.

**S031 — Nagel et al. 2013**
- *Where:* Table 1 against Table 3, ht-Y25A at 30 °C. *Printed:* kcat 14.0 (±1.0) and KIE 2.9 (±0.2) in Table 1,
  13.0 ± 1.0 and 2.7 ± 0.1 in Table 3. *MEG-NEN:* both entered and flagged (M0109, M0124). *Record:*
  `2026-11-07_second_reading_S029-S033/` (resolution).
- *Where:* Table 1 against Table 3, ps-A25Y. *Printed:* "30 °C" in Table 1, 29 °C in Table 3, kcat errors ±0.2 and
  0.3. *MEG-NEN:* entered once, at 29 °C (M0119). *Record:* as above.
- *Where:* ht-W87A range. *Printed:* 12–52 °C (Table 2), 12.5–52 °C (Table 3), 10–52 °C (Fig. 1 caption).
  *MEG-NEN:* range from the Table 2 heading (T0065). *Record:* as above.
- *Where:* ps-A25Y above its break. *Printed:* "between 20 and 52 °C" (Results), "between 20 and 50 °C" (Discussion).
  *Record:* as above.
- *Where:* W87A preincubation. *Printed:* 100 µM (Experimental Procedures), 200 µM (Results). *Record:* as above.

**S032 — Ranasinghe et al. 2017**
- *Where:* Methods against Table 3. *Printed:* the Km values for NAD⁺ and formate are exchanged between the two places.
  *Record:* `2026-11-07_second_reading_S029-S033/` (second reading report; not repeated in the resolution).
- *Where:* Fig. 1 legend. *Printed:* ν = (1/27π)(k/μ)^1/2, where 1/2π is meant. *Record:* as above (resolution;
  report).

**S033 — Kockler et al. 2026**
- *Where:* Fig. 3 legend against Table 2 footnote b. *Printed:* the Arrhenius plots are with perdeuterated D31-LA
  (legend), while the D rows of Table 2, whose Ea(D) reproduce the ΔEa quoted from Fig. 3 (3.1 − 2.2 = 0.9;
  6.9 − 7.2 = −0.3), are labelled 11,11-D2-LA; the Methods name both substrates. *MEG-NEN:* the ΔEa values entered as
  printed; `heavy_other` set to `nd` and `labelled_position` names both statements (T0069, T0070). *Record:*
  `2026-11-07_second_reading_S029-S033/`; `2026-11-19_source_reading_open_point_3/`.
- *Where:* Methods against Discussion. *Printed:* enzyme concentration with D-LA "10- to 20-fold higher" in the
  Methods, 90–120 nM against 2–4 nM in the Discussion. *Record:* `2026-11-07_second_reading_S029-S033/`.
- *Where:* Methods against Table 2 and Fig. 2 legend. *Printed:* borate 50 mM and 100 mM. *Record:* as above.

**S034 — Singh et al. 2014**
- *Where:* kwt/kmut of W133F. *Printed:* 3 ± 0.1. *Check:* 228/88 = 2.6. *MEG-NEN:* not an isotope effect, not entered.
  *Record:* `2026-11-07_second_reading_S034-S038/` (resolution).

**S038 — Hu et al. 2019**
- *Where:* Results against the competitive assays. *Printed:* measuring range 10–45 °C; the competitive assays ran
  from 10 to 40 °C. *Record:* `2026-11-07_second_reading_S034-S038/` (resolution).
- *Where:* text against Table 1. *Printed:* "180- and 2000-fold" reductions of kcat for L546A and L754A; Table 1 gives
  about 119 and 1400 at 10 °C. *Record:* as above.
- *Where:* Table 3 against Table 1. *Printed:* k_off 0.16 for L754A, while Table 1 gives 0.162/0.69 = 0.23; for I839A
  the commitment from Eq 1 is 0.39 against 0.45 printed. *MEG-NEN:* commitments are not entered. *Record:* as above
  (second reading report; not repeated in the resolution).
- *Where:* text (Trend III). *Printed:* a "2–4-fold" decrease of kcat, which is about 1.3-fold for V750A and W500F.
  *Record:* as above (second reading report; not repeated in the resolution).

**S039 and S040 — Wang et al. 2012 and Wang et al. 2013**
- *Where:* S040, text against Table 1. *Printed:* Mg²⁺ "reduces the activation free energy and entropy of
  activation", while −TΔS‡ falls from 13.9 to 12.8 kcal/mol, so that ΔS‡ rises. *Record:*
  `2026-11-08_second_reading_S039-S040/` (resolution).

**S041 to S045 — between the papers on thymidylate synthase**
- *Where:* S044 and S045, values cited from S041. *Printed:* the wild-type proton-abstraction values cited from S041
  carry other errors there (±0.16 kcal/mol in S044; ±1.3 × 10⁻⁶ in S045, against ±1.0 × 10⁻⁶ in S041). *MEG-NEN:*
  cited values are not entered. *Record:* `2026-11-08_second_reading_S041-S045/` (resolution).

**S043 — Abeysinghe and Kohen 2015**
- *Where:* Table 1, Y209W proton abstraction. *Printed:* A_H/A_T 1.4 × 10⁻⁶ and ΔEa 7.70 kcal/mol. *Check:* these give a
  KIE of about 0.6 at 25 °C (1.57 at 5 °C, 0.40 at 35 °C), while the text calls the KIEs of WT and Y209W similar and the
  WT parameters give about 6; an A_H/A_T of 1.4 × 10⁻⁵ would give 6.17. *MEG-NEN:* entered as printed (T0085).
  *Record:* `2026-11-08_second_reading_S041-S045/` (resolution; report).

**S045 — Islam et al. 2018**
- *Where:* Table 3 against Table 2. *Printed:* the Table 3 parameters of the human hydride transfer give an intrinsic
  KIE of about 5 at 25 °C (5.44 at 5 °C, 4.98 at 35 °C), while Table 2 prints intrinsic H/T KIEs of 11.0 and 11.6 and
  the text calls the human KIEs larger than the E. coli ones (about 7.8 from the cited parameters). *MEG-NEN:* the
  Table 3 series entered as printed (T0087); the Table 2 values state no temperature and are not entered. *Record:*
  `2026-11-08_second_reading_S041-S045/` (resolution; report).

**S048 — Wang et al. 2014**
- *Where:* Table 3 and Table 2 at 25 °C. *Printed:* the 5–25 °C and the 25–45 °C fits of Table 3 meet at 25 °C. *Check:*
  the 5–25 °C parameters give a KIE of about 10, the 25–45 °C parameters about 6.6, and Dkhyd 3.88 by the Swain–Schaad
  relation of the Methods about 7. *MEG-NEN:* entered as printed (T0092, T0093, M0200). *Record:*
  `2026-11-08_second_reading_S046-S050/` (resolution).
- *Where:* Table 3. *Printed:* a DAD error of ± 0.0008 Å, which the readers take for a misprint. *MEG-NEN:* DADs are not
  entered. *Record:* as above.

**S050 — Li et al. 2021**
- *Where:* Table 2, F32L. *Printed:* A_H/A_T 0.1 ± 0.1, ΔEa 6.5 ± 0.3 kcal/mol. *Check:* together they give a KIE of
  about 6 × 10³ at 25 °C, so one of the two is misprinted. *MEG-NEN:* entered as printed; notes say so (T0098).
  *Record:* `2026-11-08_second_reading_S046-S050/` (resolution).
- *Where:* text against Table 2, triple mutant. *Printed:* ΔEa −0.01 ± 0.05 kcal/mol and a DAD of 3.09 Å in the text,
  ± 0.2 and 3.10 Å in Table 2. *MEG-NEN:* the Table 2 value entered (T0099). *Record:* as above.
- *Where:* text against Table 1. *Printed:* the F32M form dated to about 797 million years ago in the text, the F32 event
  to about 499 in Table 1. *Record:* as above.

**S051 — Loveridge et al. 2011**
- *Where:* supporting information, pH 9, 20 °C. *Printed:* Table S2 kH 2.46 ± 0.19 s⁻¹ and KIE 2.46 ± 0.13; Table S7
  KIE 2.46 ± 0.24; Table S9 ("Buffer alone") kcat 3.05 ± 0.12 and KIE(kcat) 2.43 ± 0.09. At pH 7, 5 °C: Table S1 kH
  267.6 ± 14.4, Table S6 195.4 ± 47.1. *MEG-NEN:* the values of these tables are not entered. *Record:*
  `2026-11-19_si_reading_open_point_3/`.

**S053 — Andrews and Dyer 2022**
- *Where:* Table 3 and Table 5. *Printed:* KIEs that differ from the ratios of the printed rates: 3.01, 3.20 and 2.97
  against the printed 3.02, 3.19 and 2.96 (Table 3); 2.79 against 2.9 at 15 °C and 1.33 against 1.4 at 45 °C (Table 5);
  the report names averaging per trial as a possible cause. *MEG-NEN:* entered as printed (M0210–M0219). *Record:*
  `2026-11-09_second_reading_S051-S055/` (resolution).
- *Where:* Table 3 against Table 2. *Printed:* E. coli rate at 25 °C and pH 9 of 30.0 s⁻¹ (Table 3) and 25 ± 1 s⁻¹ at
  pH 8.99 (Table 2). *Record:* as above.

**S054 — Guo et al. 2016, against S026**
- *Where:* S054, values quoted from S026. *Printed:* AH/AT 6.1 ± 0.5 and ΔEa −0.02 ± 0.05 kcal/mol; S026 prints ± 0.8 and
  ± 0.08. *MEG-NEN:* S026 values entered (T0056). *Record:* `2026-11-09_second_reading_S051-S055/` (resolution).

**S054 — Guo et al. 2016, as quoted by S032 (Ranasinghe et al. 2017)**
- *Where:* S032, value quoted from S054. *Printed:* ΔEa of the light recombinant enzyme 0.05 ± 0.10 kcal/mol; S054 prints
  0.01 ± 0.2. *MEG-NEN:* recorded in the notes of T0067. *Record:* `2026-11-09_second_reading_S051-S055/` (resolution,
  "Across sources").

**S057 and S059 — Offenbacher et al. 2017 and Zaragoza et al. 2023**
- *Where:* S059 Table 1 footnote †, wild type "recollected using the enzyme preparation of the present study".
  *Printed:* kcat 359 (7) s⁻¹, Dkcat 57 (2), Ea 2.4 (0.2), ΔEa 1.1 (0.1) kcal/mol, identical to the wild-type row of S057
  Table 1. *MEG-NEN:* entered once, from S057 (M0239, T0115); notes of M0245, M0246, T0133 and T0134 say so. *Record:*
  `2026-11-09_second_reading_S056-S060/` (resolution, point 1).
- *Where:* S059 supporting information. *Printed:* WT kcat "297 (10)" with Ref. 37 in Table S1 and "297(12)" with "data
  from Ref (3)" in Table S4. *MEG-NEN:* cited values, not entered. *Record:* `2026-11-19_si_reading_open_point_3/`.
- *Where:* S057, SI Table S7 against Table 1, Y317S. *Printed:* kcat(H) 83 s⁻¹ at 30 °C in Table S7, 330 s⁻¹ in Table 1.
  Table S7 is not corrected for iron content and Table 1 is; the source gives no reason for a factor of four (1.1 to 1.3
  for the other variants). *Record:* `2026-11-23_n_temperatures_round2/` (remarks of the readers).

**S058 — Hu et al. 2016**
- *Where:* Table 1, L754A. *Printed:* lower temperature "208" K where the other rows have 288 K. *MEG-NEN:* L754A gets no
  row from this source. *Record:* `2026-11-09_second_reading_S056-S060/` (resolution).
- *Where:* text. *Printed:* "at 1.034 bar" for 1034 bar. *Record:* as above.
- *Where:* supporting information Table S5, L546A, 293 K. *Printed:* Dkcat 124 (3) at 1 bar and 116 (2) at 344 bar.
  *Check:* the printed rate constants of the same cells give 7.17 / 0.0557 = 128.7 and 7.07 / 0.0660 = 107.1; all other
  105 isotope effects of Tables S3–S5 agree with the ratio within 3 %. *MEG-NEN:* entered as printed, with a note
  (M0562, M0567). *Record:* `2026-11-19_si_values_S057_S058/`; `2026-11-19_si_reading_S058/`.
- *Where:* supporting information Table S1 against Tables S3 and S6, 1034 bar. *Printed:* S(kcat-D) 2.10 (0.11) for WT at
  308 K, where 12.10 / 6.02 = 2.01; S(kcat-H) 4.24 (0.24) for L754A at 288 K, where 9.94 / 2.20 = 4.52. *MEG-NEN:* the
  pressure ratios of Table S1 are not isotope effects and are not entered. *Record:* `2026-11-19_si_reading_S058/`.

**S060 — Whittington et al. 2024**
- *Where:* text against Table 1, GLN. *Printed:* Ea "12 ± 0.7" in the text, 12.1 ± 0.7 in Table 1. *MEG-NEN:* the table
  value entered (T0136). *Record:* `2026-11-09_second_reading_S056-S060/` (resolution).

**S061 — Anoz-Carbonell et al. 2020**
- *Where:* Table 1 against Table 2. *Printed:* the deuterated rate constant k_obs(B→C) 6.3 ± 0.2 s⁻¹ in Table 1 and
  5.3 ± 0.2 s⁻¹ in Table 2. *Check:* the printed KIE of 1.8 follows the Table 2 value (8.9/5.3 = 1.68 against
  8.9/6.3 = 1.41). *MEG-NEN:* KIE entered as printed (M0250); notes record both rate constants. *Record:*
  `2026-11-09_second_reading_S061-S065/` (resolution; report).

**S064 — Hong et al. 2018**
- *Where:* text against Table 1. *Printed:* the solution reaction gives "a value of 4.9 at 298 K"; row B of Table 1, the
  non-enzymatic reaction, is 4.6 ± 0.1, and 4.9 ± 0.2 is the tabulated value of R1. Either the text quotes row B
  differently, or the kH/kD column is at 298 K and not 303 K. *MEG-NEN:* the column is entered at 303.15 K; both readings
  stand in the notes of M0259–M0264. *Record:* `2026-11-09_second_reading_S061-S065/` (resolution).
- *Where:* Table 1 footnote a against Methods. *Printed:* substrate range 0.1–1.2 mM and 0.01–1.1 mM. *Record:* as
  above.

**S065 — Rapp and Nidetzky 2022**
- *Where:* Abstract against Table 1. *Printed:* 2.1 (20 °C) and 3.3 (80 °C) in the Abstract, 2.20 ± 0.75 and
  3.34 ± 0.09 in Table 1. *MEG-NEN:* Table 1 values entered (M0265, M0269). *Record:*
  `2026-11-09_second_reading_S061-S065/` (resolution; report).
- *Where:* Table 1 against supporting information Table S1. *Printed:* the article describes Table 1 (global fit) and
  Table S1 (one saturating concentration) as two procedures, yet both print the same value and error at 20 and 80 °C.
  *MEG-NEN:* the Table S1 values at 20 and 80 °C are not entered a second time; notes of M0265 and M0269 say so.
  *Record:* `2026-11-21_si_values_S052_S065/`.

**S066 — Rickert and Klinman 1999**
- *Where:* Table 1 against text p. 12223, wild type, secondary effect with H in the primary position. *Printed:*
  1.1 ± 0.1 in the table, 1.1 ± 0.06 in the text. *MEG-NEN:* table value entered (M0466); notes quote the text.
  *Record:* `2026-11-16_fernleihe_S003-S005_S066-S070/` (resolution, point 3).

**S067 — Higgins et al. 1998**
- *Where:* Table 1 against Table 3, CYP2B1 with the Cl substrate. *Printed:* 8.1 (1) in Table 1, 8.06 ± 0.12 in Table 3
  ("propagated errors"). *MEG-NEN:* Table 1 value entered with `error_type` `conflicting` (M0485); Table 3 not entered
  a second time. *Record:* `2026-11-16_fernleihe_S003-S005_S066-S070/` (report; resolution, point 6).

**S070 — Gelb et al. 1982**
- *Where:* correction notice (Biochemistry 21, 1982; Crossref: p. 3036, doi 10.1021/bi00541a607). *Printed:* new
  equations for the correction of incomplete labelling (page 374), ending "None of the conclusions in the paper are
  affected." The curator found that the equations of page 374 are consistent among themselves and that the notice
  changes how the label fractions enter. *MEG-NEN:* no row from this source. *Record:*
  `2026-11-18_S070_page375_and_correction/`.

**S071 — Carro et al. 2017**
- *Where:* Table 4 caption against text (p. 28671) and Fig. 4 legend. *Printed:* the caption names
  (R)-[α-2H]-p-methoxybenzyl alcohol for the Tyr92 variants; the text and the Fig. 4 legend name [α-2H2]. *MEG-NEN:* the
  series are entered with `heavy_other` `nd` and the contradiction in `notes` (T0179–T0181). *Record:*
  `2026-11-30_S071/`.
- *Where:* Table 4, Y92F. *Printed:* AH/AD 0.591. *Check:* the printed AH and AD give 3.1 × 10⁸ / 4.8 × 10⁸ = 0.646,
  outside the rounding range of the printed value. *MEG-NEN:* entered as printed (T0179). *Record:* as above.
- *Where:* text. *Printed:* D(kcat/Km) "temperature independent (average 4.3 ± 1.3)". *Check:* the mean of the five
  Table 2 values is 4.3, their standard deviation about 0.6. *MEG-NEN:* the average is not entered. *Record:* as above
  (reading2_report).
- *Where:* Results against Discussion, Y92W. *Printed:* "7- and 200-fold lower reduction rate and affinity" and
  efficiency "reduced by almost 100-fold". *Record:* as above (reading2_report).

**S072 — Basran et al. 2001**
- *Where:* abstract, p. 6236, Table I and p. 6238 against p. 6237. *Printed:* dopamine KIE 12.9 ± 0.2, and "12.8 ± 0.2"
  on p. 6237; the ratio of the printed klim, 132/10.3, is 12.8. *MEG-NEN:* Table I value entered (M0748). *Record:*
  `2026-12-01_S072/`.
- *Where:* Table I against Fig. 2 legend. *Printed:* klim(C-D) of dopamine 10.3 ± 0.07 s⁻¹ and 10.3 ± 0.1 s⁻¹.
  *Record:* as above.
- *Where:* Table I, tryptamine. *Printed:* KIE 54.7. *Check:* the printed klim give 503/9.25 = 54.4. *MEG-NEN:* entered
  as printed (M0750). *Record:* as above (reading2_report).
- *Where:* Table I, benzylamine. *Printed:* A′H:A′D 3.7. *Check:* e^(21.8−20.6) = 3.3. *MEG-NEN:* entered as printed
  (T0183). *Record:* as above (reading2_report).
- *Where:* Table I, ethanolamine. *Printed:* A′H:A′D 0.57 ± 1.71. *Check:* e^(20.2−20.7) = 0.61. *MEG-NEN:* entered as
  printed (T0184). *Record:* as above (reading2_report).
- *Where:* p. 6236, dopamine. *Printed:* ΔΔH‡ = 0.7 ± 1.5 kJ/mol. *Check:* the ± 1.5 cannot be reproduced from the two
  ± 0.7 of the single ΔH‡. *MEG-NEN:* entered as printed (T0182). *Record:* as above (reading2_report).

**S073 — Quaye et al. 2009**
- *Where:* text against Fig. 4 legend. *Printed:* 16 °C in the text, 16.1 °C in the legend; the report notes that the
  temperatures of the running text, 10 and 28 °C included, may be nominal. *MEG-NEN:* the 10 and 28 °C values entered
  at those temperatures (M0754, M0755). *Record:* `2026-12-01_S073/`.

**S074 — Chowdhury and Banerjee 2000**
- *Where:* text against the series. *Printed:* ΔH‡D − ΔH‡H = 5.9 kcal/mol in the text, Ea(D) − Ea(H) = 3.41 ± 0.07
  kcal/mol for the series; the two should be equal. *Check:* separate slopes of the Table 1 rate constants give about
  3.8 kcal/mol; 5.9 cannot be reproduced from anything printed. *MEG-NEN:* the series entered (T0186); 5.9 stands in
  its notes. *Record:* `2026-12-07_S074/`.
- *Where:* Table 1, row 10 °C. *Printed:* k+2H/k+2D 43.1. *Check:* 64.6 / 1.4 = 46.1; no k+2D that rounds to 1.4 gives
  43.1. *MEG-NEN:* entered as printed; notes say so (M0757). *Record:* as above.
- *Where:* series against Table 1. *Printed:* AH/AD 0.078 ± 0.009 and Ea(D) − Ea(H) 3.41 ± 0.07 kcal/mol. *Check:* these
  give 37.3 at 5 °C and 27.2 at 20 °C against the printed 49.9 and 35.6, about 25 % lower. *MEG-NEN:* entered as printed
  (T0186, M0756, M0761). *Record:* as above.

**S076 — Fan and Gadda 2005**
- *Where:* Table 3, kcat. *Printed:* AH′/AD′ 12 ± 3. *Check:* the −TΔS‡ values of the same table (30 and 33 kJ/mol)
  imply about 3.4; for kcat/Km, 24 and 30 give about 11 against the printed 14. *MEG-NEN:* entered as printed (T0197,
  T0196). *Record:* `2026-12-07_S076/`.
- *Where:* Table 3 against the 25 °C values of ref. 29 that the source prints. *Check:* 14 · exp(0.4 kJ/RT) = 16.4
  against 10.6 (kcat/Km); 12 · exp(2 kJ/RT) = 26.9 against 7.5 (kcat). *MEG-NEN:* the ref. 29 values are not entered
  (rule 1); the series are entered as printed. *Record:* as above.
- *Where:* text against Table 2. *Printed:* kcat pKa values "from 6 to 7.2" in the text, 6.0 to 7.1 in Table 2.
  *Record:* as above.

**S077 — Whittaker et al. 1998**
- *Where:* oxygen half-reaction. *Printed:* (kH/kD)ox and kox,H with different numbers in four places: Fig. 6 legend 8.5
  and 5.1 × 10⁶; Discussion 8 and 7 × 10⁶; Abstract 8 ± 1 and 8 × 10⁶; Table 2 7.8 and 7.99 × 10⁶. *MEG-NEN:* not
  entered; the source states that it cannot distinguish a KIE on the oxygen reaction from similar limiting rates of the
  two half-reactions. *Record:* `2026-12-08_S077/`.

**S078 — Kohen et al. 1997**
- *Where:* Discussion p. 2608 against Table 2 and the abstract. *Printed:* AD/AT of the 136 kDa form 1.46 in the
  Discussion, 1.47 (±0.09) in Table 2 and the abstract. *MEG-NEN:* 1.47 entered (T0202). *Record:* `2026-12-08_S078/`.
- *Where:* Discussion p. 2608 against Table 2. *Printed:* both prefactor ratios of the 136 kDa form said to be
  "significantly larger than unity", while Table 2 prints AH/AT 0.84 (±0.34). *MEG-NEN:* Table 2 value entered (T0199).
  *Record:* as above.
- *Where:* abstract against Discussion p. 2609. *Printed:* enthalpies of activation 8.1 and 13.7 kcal/mol, and 8.2 and
  13.6. *MEG-NEN:* not entered. *Record:* as above.

**S080 — Jonsson et al. 1994**
- *Where:* text and abstract against Fig. 3 legend. *Printed:* primary AD/AT 0.52 ± 0.05 in the text and abstract,
  0.53 in the legend for the same fit. *MEG-NEN:* 0.52 entered; notes record 0.53 (T0208). *Record:*
  `2026-12-14_S080/`.

**S081 — Grant and Klinman 1989**
- *Where:* p. 6601 against p. 6604. *Printed:* the H/D difference Ea(D) − Ea(H), calculated by the source from Table III,
  as 10.6 kJ/mol (p. 6601) and 9.7 kJ/mol (p. 6604); Table III gives 14.2 − 4.51 = 9.69. *MEG-NEN:* not entered, since
  the collection does not choose between two printed values of the same quantity; the difference can be taken from
  T0212 and T0213. *Record:* `2026-12-14_S081/`.

### A2. Differences the records attribute to rounding

Listed for completeness; in each case the collection holds the unrounded or the tabulated number as printed.

| source | where | printed | MEG-NEN | record |
|---|---|---|---|---|
| S008 Sikorski et al. 2004 | article against SI Table 2, intrinsic H/D at 25 °C | 3.5 ± 0.2 and 3.55 ± 0.17 | article value entered (M0286); notes quote the table | `2026-11-12_si_reading_S008/` |
| S023 Howe and van der Donk 2019 | Results against Table 3 and Abstract, A_H/A_D of 17X | 1.60 ± 0.09 and 1.6 (0.1) | unrounded value entered (T0047), rule 4 | `2026-11-07_second_reading_S019-S023/` |
| S027 Carr and Klinman 2014 | text against Table 1, wild type | Ea(D) − Ea(H) from the text 11.6 − 12.4 = −0.8; Table 1 −0.7 | table value entered (T0059) | `2026-11-07_second_reading_S024-S028/` |
| S028 Hu et al. 2017 | Table 1 | Dkcat recomputed from the printed kcat 631 and 758 at 5 and 15 °C; printed 630 and 760 | entered as printed (M0098, M0100) | `2026-11-07_second_reading_S024-S028/` |
| S051 Loveridge et al. 2011 | Table 1 | ΔEa 6.6 ± 3.4 kJ/mol; Ea D − Ea H = 28.1 − 21.6 = 6.5 | entered as printed (T0102) | `2026-11-09_second_reading_S051-S055/` |
| S061 Anoz-Carbonell et al. 2020 | text against Tables | "close to the unity" for 1.3 ± 0.6, "about 10" for 13 ± 6, "nearly 0" for ΔEa, "~1.8" for the KIEs | table values entered | `2026-11-09_second_reading_S061-S065/` |
| S062 Panay and Fitzpatrick 2008 | Abstract against Table 2 | D(kcat) 1.2, 1.4 and 0.9 | table values entered | `2026-11-09_second_reading_S061-S065/` |
| S065 Rapp and Nidetzky 2022 | Discussion against Table 2 | −37 and +13 kJ/mol | table values entered (T0150, T0151) | `2026-11-09_second_reading_S061-S065/` |
| S065 Rapp and Nidetzky 2022 | Table 1 against SI Table S1, 60 °C | 4.30 ± 0.30 and 4.29 ± 0.28 | Table 1 value entered (M0267) | `2026-11-21_si_values_S052_S065/` |
| S071 Carro et al. 2017 | Table 1, native kcat | EaD − EaH from the printed Ea 16.2 − 6.4 = 9.8; ΔEa printed 9.9 | entered as printed (T0176) | `2026-11-30_S071/` |
| S080 Jonsson et al. 1994 | Results against Table 1, 25 °C | "21.4 ± 0.8" and 21.43 ± 0.81 | table value entered (M0793) | `2026-12-14_S080/` |
| S082 Sánchez-Azqueta et al. 2014 | Table 2, row EcFPR | AH/AD from the printed prefactors 2.4 × 10^13 / 1.3 × 10^11 = 185; printed 150 ± 47 (also 150 in the text) | entered as printed (T0218) | `2026-12-20_S082/` |
| S082 | Table 2, row PsC266A | EaD − EaH from the printed Ea 10.6 − 9.3 = 1.3; ΔEa printed 1.4 ± 0.04 | entered as printed (T0220) | as above |
| S082 | Table 2, row PsC266AL268A | the printed AH/AD 0.99 and ΔEa 0.6 give a KIE of 2.9 at 5.3 °C; printed 4.3 ± 1.0 | entered as printed (M0856, T0221) | as above |
| S082 | Methods against Table 2 | errors of kobsHT and kobsDT "estimated below ±10%"; Table 2 prints 38.6 ± 5.9 s−1 and 0.38 ± 0.06 s−1 | error_type not_stated (M0851–M0856) | as above |
| S083 Lans et al. 2010 | section 4.3 | H/D effect "∼10" at 279 K and 11.6 for 278.35–290.35 K, a range that contains 279 K | "∼10" entered at 279 K (M0857); 11.6 quoted in notes of T0222 | `2026-12-20_S083/` |
| S083 | section 4.3 | AH/AD from the printed prefactors 4.40 × 10^10 / 3.51 × 10^9 = 12.54; printed 12.51 | entered as printed (T0222) | as above |
| S085 Nickbarg and Knowles 1988 | Table IV footnote a against the table | "p/x is 0.46 ± 0.003"; the cells give 0.0074/0.161 = 0.046 | not entered | `2026-12-30_S085/` |
| S085 | Table III footnotes against Table V | A8′ 0.47 and 0.54 in the footnotes; A8′ = 0.71 ± 0.01 in Table V | not entered | as above |
| S085 | p. 5940 against Table II footnote c | activity assay at pH 7.6; steady-state parameters and all later experiments at pH 7.5 | pH 7.5 entered (M0858, M0859) | as above |
| S084 Malaisse et al. 1990 | Table 2 against Table 1 and methods | 0.23 for the tritiated ester stands under "Vmax (relative)"; it comes from velocities at one substrate concentration (10 µM; Km 0.44 mM) | not entered | `2026-12-30_S084/` |
| S084 | pp. 158, 163, 164 | tritium loss to water in H2O given as 48.9 % (from 51.1 %), "49%" and "at least 47%" | not entered | as above |
| S087 Leadlay et al. 1976 | Results text (p. 5618) against Table I | kcatH/kcatD for dihydroxyacetone phosphate is 2.9 ± 0.1 in the text and 3.0 ± 0.5 (A4/A2) in the table; both are called means of two determinations | Table I entered, the text value quoted in `notes` | `2026-12-30_S087/` |
| S087 | Table I footnote a against the text | the footnote says the data of Figures 1 and 2 were treated; the text says each figure shows one determination and the table gives means of two sets | n = 2 entered, as the text says | as above |

## B. Labels, notation and sign conventions

Items that do not change a value: a label, definition, equation, cross-reference or attribution that contradicts the
numbers or another place in the same source.

| source | where | what is printed | MEG-NEN | record |
|---|---|---|---|---|
| S002 Meyer et al. 2008 | p. 1146 against Table 1 | WT Ea and ΔEa cited to ref. 8 in the text, to ref. 15 in Table 1 | cited values not entered | `2026-11-06_second_reading/` |
| S007 Basran et al. 2001 | Fig. 1C legend against text | the legend calls the KIEs "observed"; the text states that the intrinsic isotope effect is realized at pH 9.5 and above | pH 9.5–11.0 values entered as intrinsic; notes of M0017–M0020 and T0011 record the legend | `2026-11-06_second_reading/` |
| S009 Wang et al. 2006 | text against Table 1 and Figs. 3, 4 | reference numbers of the comparison enzymes differ (G121V ref. 40 and 41, M42W ref. 41 and 44, WT ref. 35 and 37) | columns of other work not entered | `2026-11-06_second_reading/` |
| S013 Wang et al. 2006 | Table 1 against Methods | rows labelled "ΔEa H-T", "ΔEa H-D", "ΔEa D-T"; the Methods define ΔEa I-L (heavy minus light) | entered as Ea(heavy) − Ea(light), confirmed by recomputation (T0013–T0015) | `2026-11-07_second_reading_S013/` |
| S013 | Fig. 1 caption against text | the caption names Equation 2 (the fractional-conversion formula) for the fit; the text uses Eq. 4 | notes of T0013–T0015 | as above |
| S013 | Results | the commitments are called "reported above" but do not appear earlier in the main text | notes of M0025 | as above |
| S013 | synthesis paragraphs | one labelled reference compound, R-[Ad-14C,4-2H]-NADPH, described by two routes (glucose/GluDH and isopropanol/tbADH) | notes of M0023 | as above |
| S013 | supporting information | the introduction calls the errors of the tables standard errors; the text after Table 3S calls the ± of 9.44 ± 0.29 (45 °C, H/T) a 95 % confidence interval | `error_type` `conflicting` (M0358–M0371) | `2026-11-12_si_reading_S013_S019_S040_S041/`; `2026-11-12_error_type_coding/` |
| S014 Wang et al. 2006 | text against Fig. 2 caption; endnote 1 | the text says Fig. 2 shows G121V, the caption says M42W; endnote 1 names equation (2.1) for (2.3) | no value affected | `2026-11-07_second_reading_S014-S018/` |
| S015 Stojković et al. 2012 | footnote e, Fig. 3 caption, Table 1 | WT parameters attributed to ref. 47 (a synthesis paper) in footnote e and to ref. 38 in the Fig. 3 caption; the text says the single-turnover rates were measured for WT, Table 1 cites WT k_H to ref. 58 | WT columns not entered | as above |
| S016 Sharma and Klinman 2008 | footnote d | "ΔEa = Ea(D) − ΔEa(H)" | read as Ea(D) − Ea(H) (T0021) | as above |
| S016 | text against Table 1 | L546A data cited to ref. 4 in the text, to ref. 10a in Table 1 | cited rows not entered | as above |
| S017 Hu et al. 2014 | Table 1, footnote d | the 35 °C single-turnover value stands in the Dkcat column beside parameters at 30 °C, and only footnote d says so; the protio rate at 35 °C is not printed | entered as `single_turnover` at 308.15 K (M0028) | as above |
| S018 Nagel et al. 2012 | Table 2 footnote b; Discussion; SI | WT value called Ea(T) − Ea(H) in footnote b while the text calls it Ea(D) − Ea(H); the Discussion cites Table 1 where Table 2 is meant; supporting tables named S2–S5 in one place and S1 and S2 in another | WT values not entered | as above |
| S019 Swanwick et al. 2006 | text against Fig. 4 legend, G121V | the text defines ΔEA as EA(H) − EA(D) = −15.7 kJ/mol; the legend prints 15.83 ± 0.44 | legend value entered as Ea(D) − Ea(H) (T0029); notes give the text | `2026-11-07_second_reading_S019-S023/` |
| S020 Hong et al. 2007 | Table 3 | the caption says T kcat, the column head and the text Dkcat | entered as H/D (M0052–M0054) | as above |
| S023 Howe and van der Donk 2019 | text | refers to Figure 5 for the mutants' temperature dependence, which Figure 6 shows | no value affected | as above |
| S024 Valley and Fitzpatrick 2004 | Fig. 2 legend against Table 1 | ln(KIE) = ln(AH/AD) − ΔEa/RT, which with the positive ΔEa of Table 1 would give a KIE of 0.09 instead of about 9 | entered as Ea(D) − Ea(H), against the legend (T0051) | `2026-11-07_second_reading_S024-S028/` |
| S027 Carr and Klinman 2014 | Table 1 footnote b | speaks of an Eyring fit; the table gives Arrhenius parameters | entered as Arrhenius parameters (T0059, T0060) | as above |
| S028 Hu et al. 2017 | Fig. 4 legend | cites ref. 1, an alcohol dehydrogenase paper, for the WT data | WT data not entered | as above |
| S029 Hay et al. 2007 | Table 1 | the NADH value of ln A′ at 1 bar (11.4 ± 0.6) stands in the heading row; the text speaks of dΔΔV‡/dp where the table has dΔΔV‡/dT; the row dΔΔS‡/dT carries the units J·mol⁻¹·K⁻¹·kbar⁻¹; the KIE column gives ΔΔV‡ as H − D but ΔΔH‡ and ΔΔS‡ as D − H | ΔΔH‡ entered as ΔH‡D − ΔH‡H (T0062, T0063) | `2026-11-07_second_reading_S029-S033/` |
| S030 Anandarajah et al. 2013 | Discussion | refers to Figure 1 for the Eyring plots of Figure 2 | no value affected | as above |
| S031 Nagel et al. 2013 | Results against Discussion | x-ray structures of ps-ADH in the Results, homology modelling in the Discussion | no value affected | as above |
| S032 Ranasinghe et al. 2017 | text | cites Table 1 for the kobs of Table 2, Table 2 for the steady-state parameters of Table 3, Scheme 1 for the mechanism of Scheme 2, and Fig. 3B where Fig. 1B is meant | no value affected | as above |
| S033 Kockler et al. 2026 | Discussion | the inline definition of Dkcat/Km writes the ratio as D over H, while the value 24 is H over D | entered as H/D (M0131) | as above |
| S033 | Table 2 | two cells print "+" for "±" (10.5 + 0.4, 35 + 2) | no value affected | as above |
| S033 | Results against Figure S2 legend | the text cites "Figure S2a" for the deuterated substrates; the legend puts them in panel (c) | no value affected | `2026-11-19_source_reading_open_point_3/` |
| S036 Francis et al. 2013 | text against Table 1 footnote c | "we measured the intrinsic KIEs at pH 9.0 and 7.0", while footnote c gives the pH 9.0 data to ref. 12; the text discusses pH 8.0, for which Table 1 has no row; Fig. 4 cited for the Arrhenius plot of Fig. 3 and Fig. 5 for the commitments of Fig. 4 | pH 9.0 rows not entered | `2026-11-07_second_reading_S034-S038/` |
| S036 | Fig. 3 legend | "WT (red)" and "ecDHFR (red)" listed as two series | no value affected | as above (second reading report only) |
| S038 Hu et al. 2019 | Methods and Results lists of variants | the Methods list competitive KIEs for "WT SLO, I552V, V750A, I538A, I839A, and W500F" (five variants of Table 1 missing); the Results list I553A twice and omit R707A; the Methods list solvent effects for WT, I552A and L546A, Table 2 also has V750A; the Methods heading speaks of double mutants, all variants are single mutants | no value affected | as above |
| S039 Wang et al. 2012 | Experimental Section | places the new water molecule in "Figure 4.B"; it is shown in Fig. 3B | no value affected | `2026-11-08_second_reading_S039-S040/` |
| S039, S040 | between the papers | the wild-type ΔEa(H−T) of ref. 39 of S039 and ref. 26 of S040, the same paper (S011), is printed −0.02 ± 0.25 in S039 and 0.02 ± 0.25 in S040, with the same equation | not entered | as above |
| S039, S040 | S039 Table 3 | the wild-type Eyring row, which names no source, equals the row with 50 mM MgCl2 of S040 Table 1, not the row without Mg²⁺ (ref. 26) | notes of T0080 | as above |
| S041–S045 | between the papers | the wild-type hydride-transfer ΔEa of S011 is printed as −0.02 (S039, S043) and +0.02 (S040, S041, S044) under the papers' own definitions | not entered | `2026-11-08_second_reading_S041-S045/` |
| S042 Ghosh et al. 2015 | Introduction against Fig. 4 | the Introduction calls 2FTO the wild type and 1TYS the mutant, Fig. 4 the reverse (RCSB: 2FTO is Y94F) | no value affected | as above |
| S042 | Table 1 against caption and text | row labelled ΔEa,H/T with a negative value; caption and text say ΔEa,T/H | sign by the paper's Eq. 10, rule 10 (T0084); notes record the label | as above |
| S043 Abeysinghe and Kohen 2015 | text against Table 1 | the text says Table 1 gives H/T and D/T parameters; it gives H/T only | no value affected | as above |
| S044 Islam et al. 2015 | Eq. 5 against Table 1 | the column is headed ΔEa,T/H with positive values; Eq. 5 as printed, exp(−ΔEa(T−H)/RT), would invert them | entered as Ea(T) − Ea(H) (T0086); only this direction gives a normal KIE with A_H/A_T far below 1 | as above |
| S044 | Chemicals; synthesis paragraph | [6-3H]dUMP listed, the experiments use [5-3H]dUMP; the synthesis paragraph has C146 attack C5 of dUMP, elsewhere C6 | no value affected | as above |
| S045 Islam et al. 2018 | Eq. 4 against Table 3 | column headed ΔEa,T-H with positive values; Eq. 4 as printed would invert them | entered as Ea(T) − Ea(H) (T0087, T0088) | as above |
| S046 Gurevic et al. 2018 | Table 2 against Eq. 2 and text | the row reads ΔEa,H-T, Eq. 2 and the text ΔEa,T-H | entered as Ea(T) − Ea(H) (T0089, T0090) | `2026-11-08_second_reading_S046-S050/` |
| S048 Wang et al. 2014 | Eq. 2; Table 2 title | Eq. 2 as printed, exp(−ΔEa/RT), would invert the sign; the title of Table 2 says pH 7 for the Dkhyd column, whose values come from experiments at pH 9 | sign as Ea(T) − Ea(H) (T0092, T0093); Dkhyd entered at pH 9 (M0200) | as above |
| S049 Li et al. 2019 | text against Fig. 2 legend | the text says the wild type was measured in this study, the legend cites ref. 44; text and legend name the panels the other way round | WT row not entered (same as T0078) | as above |
| S050 Li et al. 2021 | text; Introduction | the text cites Table 1 for values of Table 2; the Introduction speaks of deleting 26PP while the variant is named Δ26-PPLR | no value affected | as above |
| S050 | Eq. 2 | as printed, exp(−ΔEa/RT), would invert the sign | entered as Ea(T) − Ea(H) (T0097–T0101) | as above |
| S051 Loveridge et al. 2011 | Table 1 against Fig. 1 legend | EcDHFR data credited to ref. 36 and to ref. 37 | EcDHFR columns not entered | `2026-11-09_second_reading_S051-S055/` |
| S051 | supporting information | Table S2 (pH 9) captioned as hydride and deuteride transfer kH, kD; Tables S8, S9 and Figs. S3–S6 call the pH 9 quantity kcat | values of the tables not entered | `2026-11-19_si_reading_open_point_3/` |
| S055 Pagano et al. 2019 | Table 1, WT row; Methods | the WT row is marked "From Ref 29" (S026), but its values (AH/AT 7 ± 2, ΔE 0.0 ± 0.2 kcal/mol) are those of the recombinant enzyme of S054 (6.8 ± 2.0, 0.01 ± 0.2); the Methods also cite ref. 29 for the purification | WT row not entered; notes of T0112, T0113 corrected | `2026-11-09_second_reading_S051-S055/` |
| S056 Sharma and Klinman 2015 | text against Table 1 footnote | WT Dkcat (81) credited to ref. 13 in the text, to ref. 19 in the footnote | WT row not entered | `2026-11-09_second_reading_S056-S060/` |
| S058 Hu et al. 2016 | supporting information | Section 1.4 names Table S1 for the compressibility factors, Section 2.1 Table S2 (which holds them); Section 1.4 calls the Arrhenius Ea the "enthalpy of activation" | no value affected | `2026-11-19_si_reading_S058/` |
| S059 Zaragoza et al. 2023 | Table 1 footnotes | footnote * says the temperature-dependent data of I552A and V750A were reported in ref. 35 and only now analysed; the row is marked "This work"; footnote † gives kcat and Dkcat from this work | entered (T0133, T0134, M0245, M0246); notes say so | `2026-11-09_second_reading_S056-S060/`; `2026-11-19_source_reading_open_point_3/` |
| S060 Whittington et al. 2024 | footnote c against Discussion | footnote c defines ΔEa = Ea(D) − Ea(H); the Discussion once writes Ea(H) − Ea(D) | footnote followed (T0135, T0136) | `2026-11-09_second_reading_S056-S060/` |
| S060 | Table 1 against text | the WT row carries no source footnote, while the text credits the WT Dkcat ≈ 70 and Ea 9–10 kcal/mol to ref. 26 | entered and flagged (M0247, T0135) | as above |
| S065 Rapp and Nidetzky 2022 | Methods | solvent isotope effects listed only at 60 and 20 °C, while Table 3 also reports 80 °C (0.84 ± 0.03); the k_cat/K_M isotope effects cross-referenced to Table 2 where Table 1 is meant | 80 °C value entered (M0276) | `2026-11-09_second_reading_S061-S065/` |
| S071 Carro et al. 2017 | Fig. 3 legends | legend A gives (R)-[α-2H] open circles and [α-2H2] triangles, legend B the reverse; the plotted values agree with Table 3 under each panel's own legend | no value affected | `2026-11-30_S071/` (reading2_report) |
| S072 Basran et al. 2001 | Table I and Fig. 4 legend, benzylamine | ΔH‡ C-H 68.1 and C-D 67.1 kJ/mol; with these labels the Eyring parameters predict a KIE of about 2.2–2.5 at 298 K against the measured 4.8, with the labels exchanged about 5.0–5.5 | entered as printed; dEa left empty (T0183) | `2026-12-01_S072/` |
| S072 | Fig. 6 legend against Methods, ethanolamine | fits to Eq. 3 in the legend, Eq. 2 in the Methods; buffer "10 mM Bis potassium phosphate" against 10 mM potassium phosphate; the printed ln A′H = 20.2 with ΔH‡ 43.5 kJ/mol reproduces klim only as an intercept of ln k, while Eq. 5 defines a plot of ln(k/T) | A′H:A′D unaffected (T0184) | as above |
| S073 Quaye et al. 2009 | Data Analysis, Eq. 6, Results, Discussion | the Data Analysis names [Ea(D) − Ea(H)] for Eq. 6; the Results and Discussion write ΔEa = (Ea)H − (Ea)D; Eq. 6 is printed with a minus sign; Table 3 prints 6 ± 1 kJ/mol without sign | sign established by rule 10 from the printed isotope effects: +6 kJ/mol, heavy minus light (T0185) | `2026-12-01_S073/` |
| S073 | Table 3 | −TΔS‡ printed as 44 ± 4 and 44 ± 3 kJ/mol and ΔS‡ as 0.15 ± 0.01 kJ K⁻¹ mol⁻¹ without a sign; the printed ΔG‡ fit the positive −TΔS‡, so the ΔS‡ rows lack a minus sign | not entered | as above |
| S073 | Fig. 4 legend against Data Analysis and Results | fits named Equations 5 and 6 in the legend, Equations 3 and 4 in the Data Analysis and Results | no value affected | as above |
| S073 | Table 2 caption against footnote b | the caption gives pH 10; footnote b marks the isotope-effect rows as pH-independent values (pH 6.5 to 10.5) | pH left empty (M0752, M0753) | as above |
| S073 | Table 3 footnote e against Results | AH′/AD′ called the ratio of the y-intercepts of the Eyring fits in the footnote and the isotope effect on the pre-exponential factors in the Results | entered as the ratio of the pre-exponential factors (T0185) | as above |
| S073 | text against Table 2; Enzyme Assays against Table 1 caption | WT kcat/KO2 attributed to ref. 34 in the text and to ref. 52 in Table 2; buffer 50 mM sodium phosphate or pyrophosphate in the Enzyme Assays, 50 mM potassium phosphate in the Table 1 caption | WT values not entered | as above (reading2_report) |
| S074 Chowdhury and Banerjee 2000 | Results against Fig. 2 legend and Table 1 footnote b | the Results read as if both isotopes were measured in this study; the legend and footnote assign the protio data to ref. 6a | k+2H not entered; credit in notes of M0756–M0761 | `2026-12-07_S074/` |
| S075 Seymour and Klinman 2002 | p. 8751 against Table 2 | the text names the two earlier studies "Jonsson (56)" and "Kohen et al. (1)"; the data-set column of Table 2 gives 40 and 1, and ref. 40 is Grant and Klinman 1989 | earlier-study rows not entered | `2026-12-07_S075/` |
| S076 Fan and Gadda 2005 | Eq. 6 against Data Analysis text | Eq. 6 printed ln(KIE) = ln[AH/AD] − [Ea(D) − Ea(H)/RT], opposite in sign and with a misplaced bracket compared with the text's definition | sign as defined in the text, heavy minus light (T0196, T0197) | `2026-12-07_S076/` |
| S076 | Table 2 footnote c against Fig. 2 legend and Results | saturating-oxygen data attributed to ref. 29 in the footnote, to ref. 30 in the legend and the Results | not entered | as above |
| S078 Kohen et al. 1997 | Table 2 | the AD/AT column is printed half a line out of step; the abstract settles the assignment | entered by the abstract's assignment (T0202–T0204) | `2026-12-08_S078/` |
| S080 Jonsson et al. 1994 | Fig. 3 legend | the observed fit is printed "ln(kH/kT) = 1536.7 − 2.036", without "/T", which the other three equations of the legend carry | read as 1536.7/T (T0207) | `2026-12-14_S080/` |
| S080 | text | refers to "(Figure 1B)" for the secondary prefactor ratios; the secondary plot is Figure 2 | notes of T0209, T0210 | as above |

## C. Spelling slips

Slips that affect neither a number nor a convention (misspelled variant or organism names, residue numbers in prose,
unbalanced brackets, duplicated or misdated references, stray manuscript sentences) are recorded in the individual
reports and are not listed here; neither are differences between a source and external databases (UniProt, RCSB).

Status: compiled on 14 December 2026 from the curation records up to S081; S082 and S083 added on 20 December 2026, S084, S085 and S087 on 30 December 2026.
