# S078 — Kohen, Jonsson and Klinman 1997, glucose oxidase glycoforms — 8 December 2026

Source: Kohen, Jonsson, Klinman, Biochemistry 36 (1997) 2603–2611, doi:10.1021/bi962492r.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 8 December 2026; all nine
pages, p. 2607 twice. No supporting information is mentioned.

- `S078_Kohen1997_Biochem_photo01.jpg` (p. 2603), 647,939 bytes, SHA-256 66e025909b77c9a7be537b6be85a7da9c02f15759d27f9809a32eac35b092f33
- `S078_Kohen1997_Biochem_photo02.jpg` (p. 2604), 805,064 bytes, SHA-256 60926646743b39c5b1615b2dab22091ed2cc3941237a140636c67c8db1241847
- `S078_Kohen1997_Biochem_photo03.jpg` (p. 2605), 767,576 bytes, SHA-256 f858cd87f7b7857dbb12e0fc4579c5e879f7740f15b631e233c04ccaf09db3e4
- `S078_Kohen1997_Biochem_photo04.jpg` (p. 2606), 716,990 bytes, SHA-256 997068ea796ed22d1e22654d81adcd26172434426c3a39d3df1d5efec9fd19c2
- `S078_Kohen1997_Biochem_photo05.jpg` (p. 2607), 701,870 bytes, SHA-256 0eb88f25d2b2379a356a9b78b695f08ebe25c508cb320a139febb06bdb84b170
- `S078_Kohen1997_Biochem_photo06.jpg` (p. 2608), 633,819 bytes, SHA-256 d2b52ff8fb66a952ba23d176c127d6a0a24a724c849e58579a5f6697346d68d7
- `S078_Kohen1997_Biochem_photo07.jpg` (p. 2607), 699,073 bytes, SHA-256 ad79d539ac3c3eaf8e02c1a0ea21c69d3483548cfc094e1842355d01f068d730
- `S078_Kohen1997_Biochem_photo08.jpg` (p. 2609), 832,023 bytes, SHA-256 11f325deddd09a33d3de3dc8c80b33161badb44a4f41f45bd68680a3c4f79314
- `S078_Kohen1997_Biochem_photo09.jpg` (p. 2610), 754,544 bytes, SHA-256 a19f6a9bfa207536b9451ba7c7716cbbcdd5fd5ac9cb9b9897606c1c7bca553c
- `S078_Kohen1997_Biochem_photo10.jpg` (p. 2611), 497,029 bytes, SHA-256 33a23bcd6a55e718765a469c720530cba31518729afbbbf6d987c6e3f04ffa0a

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>` and the photo paths `<photo>`;
its values and decisions are as delivered. The rows entered are in `rows_entered_*.csv`.

## Comparison
- 7 temperature series, all competitive, kcat/KM, observed, pH 9.0, heavy_other 0, oxygen empty: Table 2 AH/AT
  0.84 ± 0.34, 1.28 ± 0.18, 1.46 ± 0.20 and AD/AT 1.47 ± 0.09, 1.30 ± 0.10, 0.89 ± 0.04 for the 136, 155 and 205 kDa
  glycoforms (T0199–T0204, 0–45 °C), and AH/AT 5.7 ± 3.2 from the low-temperature region of the 136 kDa glycoform
  (T0205, range not stated). Values, errors, steps and fields agree; dEa, Ea_light and n_temperatures are empty in both.
- Enzymes: both readings reuse GOX_ASPNG_WT (Boehringer Mannheim wild type, as in S075) for the 155 kDa glycoform and
  create GOX_ASPNG_REC205 and GOX_ASPNG_DEGLY205 with their steps. No single isotope effects and no rate constants.

## Settled outside the two readings
- T0205: reading 2 set `T_break_K` nd and `branch` low, reading 1 left both empty. Empty is used: SCHEMA reserves
  these fields for a series the source fits as a broken (biphasic) plot; this source fits the full data set and,
  separately, a low-temperature subset of a curved plot. The subset is stated in `conditions` and `notes`.

## Not entered
- The enthalpies of activation for kcat with [1-2H]-2-deoxyglucose (8.1, 11.0, 13.7 kcal/mol): single-isotope
  parameters of the heavy substrate in a noncompetitive experiment; no field (they stand here).
- Table 1 (glucose, 25 °C only, rule 4b) and Table 3 (KM values); kcat only in Fig. 4; KIEs at each temperature
  only in Fig. 2 (rule 4); the kcat of 50 s−1 from Kriechbaum et al. (rule 1); Swain–Schaad exponents (derived);
  the commitment CH ≈ 0.5 (estimated); semiclassical limits; AD/AT of Jonsson 1994 in Fig. 5 (rule 1).
- Seymour and Klinman 2002 (S075) prints recalculated values of this study, corrected for protium contamination;
  they were not entered there (rule 1). This source's own values are entered here as printed.

## Noted inside the source
- The Discussion gives AD/AT 1.46 for the 136 kDa form against 1.47 in Table 2 and the abstract, and the enthalpies
  8.2 and 13.6 against 8.1 and 13.7 in the abstract.
- The Discussion calls both prefactor ratios of the 136 kDa form larger than unity, while Table 2 prints AH/AT 0.84.
- The AD/AT column of Table 2 is printed half a line out of step; the abstract settles the assignment.

Glucose oxidase belongs to the families set aside on 30 November 2026 as test material for analyses of the
collection; that designation is kept outside this repository and does not change any row.
