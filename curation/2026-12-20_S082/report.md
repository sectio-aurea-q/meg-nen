# S082 — Sánchez-Azqueta et al. 2014, plant-type ferredoxin-NADP+ reductases — 20 December 2026

Source: Sánchez-Azqueta, Catalano-Dupuy, López-Rivero, Tondo, Orellano, Ceccarelli, Medina, Biochim. Biophys. Acta
1837 (2014) 1730–1738, doi:10.1016/j.bbabio.2014.06.003.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 20 December 2026; all nine
pages. Page 1731 is out of focus and nothing was taken from it; Table 2 was photographed a second time as a close-up.
The supporting information (Figs. SM2A–C, Table SM1) is not in hand.

- `S082_SanchezAzqueta2014_BBA_p1730_title.jpg`, 377,740 bytes, SHA-256 b651fef72da2865a325f5871067b6e0479d8e3742f84266ff1d0562539e9d8f9
- `S082_SanchezAzqueta2014_BBA_p1731_blurred.jpg`, 413,067 bytes, SHA-256 7a09ae5dd68f4b0c5e02b221101dceec7264e3fcc51865dc72c87f3b5aeded57
- `S082_SanchezAzqueta2014_BBA_p1732_methods.jpg`, 854,029 bytes, SHA-256 441548d8a869a7d44f9389a55cb16a9bc41a082632c2be8ad1f110d50cb8dd04
- `S082_SanchezAzqueta2014_BBA_p1733_table1.jpg`, 718,290 bytes, SHA-256 a83dd0c1eaf4dfc84cff0aa73a7c514a2ddc99240844c0a190be0107ef255159
- `S082_SanchezAzqueta2014_BBA_p1733_table1_b.jpg`, 798,994 bytes, SHA-256 c12325b98b47d1b88a41310b76571b89c920bb34b3ee4041ea28af0fbabbe23b
- `S082_SanchezAzqueta2014_BBA_p1734_fullpage.jpg`, 758,325 bytes, SHA-256 63b1276b5a4cd87046a591c41183ce3ddd5f44b607163c2c23e8c2929d963a41
- `S082_SanchezAzqueta2014_BBA_p1734_table2_closeup.jpg`, 729,252 bytes, SHA-256 58bf24074703c8fdac26add0a6206eb3bd555524bb5a876d74b4f0c1492919a1
- `S082_SanchezAzqueta2014_BBA_p1735_figs3_4.jpg`, 752,034 bytes, SHA-256 000e6758018a55dbb96860de8d180a23b198266dbcd8eda6ec5d51b0857408b0
- `S082_SanchezAzqueta2014_BBA_p1736.jpg`, 783,509 bytes, SHA-256 b13bc604cb19af3f945778d9ac4bd954b78fcbe0dfb1bd5af1b60df0ac482219
- `S082_SanchezAzqueta2014_BBA_p1737.jpg`, 762,128 bytes, SHA-256 a3af4fe47ab2c62edb9f6ed82fa1252975ed98c5807687fac1d0c4233ccd3624
- `S082_SanchezAzqueta2014_BBA_p1738.jpg`, 608,812 bytes, SHA-256 67f8600c2daefb6a8677e5c10095abcd09a18bbc77c64b017eca07c290572c31

The photographs are the copies as received for the reading (1353 × 2576 pixels each), as kept with the author;
sizes and checksums are those of the kept files; in the readings they are named
without the middle part of the file name (`S082_p1730_title.jpg` and so on).

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>`, the photo folder `<photo>`
and the copy of the rules `<repo>`; its values and decisions are as delivered. The rows entered are in
`rows_entered_*.csv`.

Before the two readings recorded here, Table 2 had been transcribed twice from the softer full-page photograph
(first by ai-1, then blind); the two transcriptions differed in one cell of the row AnFNR (EaH 12.8 against
"13.8 ?"), a row that is not entered. The close-up settles it as 12.8 ± 0.3.

## Comparison
- Both readings produced the same rows: 6 enzymes, 6 steps, 6 isotope effects, 6 temperature series, 2 rate constants.
- Agree in every value and coded field: the observed H/D effects on the pre-steady-state rate of reduction by
  NADPH/NADPD at 5.3 °C (278.45 K), pH 8.0 (M0851–M0856: PsFNR 4.1 ± 0.7, XaFPR 4.7 ± 0.2, EcFPR 4.1 ± 0.1,
  PsFNR L268V 6.2 ± 0.5, C266A 7.9 ± 0.7, C266A/L268A 4.3 ± 1.0; `single_turnover`, noncompetitive, observed,
  `ratio`, `not_stated`, heavy_other 0, oxygen empty) and the six temperature series T0216–T0221 (5.3–17.3 °C;
  AH/AD, ΔEa and EaH as printed in Table 2; n_temperatures empty).
- Sign (rule 10): the column is headed "ΔEa EaD − EaH", heavy minus light; entered with the printed sign.
  Recomputed (AH/AD)·exp(ΔEa/RT) at 5.3 °C: 3.7, 4.9, 3.4, 6.6, 8.4, 2.9 against the printed 4.1, 4.7, 4.1, 6.2, 7.9,
  4.3. The opposite sign is off by a factor of 4 and more.
- Rate constants (rule 4b): both readings entered only the limiting kHT of XaFPR, 48.7 s−1 at 6 °C and 105 s−1 at
  25 °C (R0464, R0465; Table 1 and p. 1732), and neither entered kobsHT and kobsDT of Table 2, which are printed for
  one temperature; they are quoted in the notes of the isotope effects.

## Settled outside the two readings
- ec, uniprot, pdb: reading 2 left them empty because the source prints none. Entered as in reading 1, with the
  origin in `notes`: PsFNR P10933 and EcFPR P28861 looked up on UniProt on 20 December 2026; the isoform of the pea
  enzyme is not stated in the pages read; for XaFPR the search did not identify the entry with certainty, so uniprot
  and pdb are empty. The EC numbers are not printed in the source.
- Wording of enzyme names and of the donor: as in reading 1. Enzyme and step ids were the same in both readings.
- `labelled_position` of the two rate constants: written "NADPH C4, A-face hydrogen (unlabelled NADPH)", following
  reading 2, since these rows concern the light isotope only.
- Rule 4b was read as asking for the same quantity at two temperatures (open point 2 of reading 2): kobsHT of Table 2
  (single wavelength, 5.3 °C) and kHT of Table 1 (global analysis, 6 or 25 °C) are different determinations and are
  not combined into a pair. So EcFPR (kobsHT 7.8 s−1 at 5.3 °C; apparent limiting kobsHT 64.0 s−1 at 25 °C) has no
  rate row.
- `as_printed` of the six series was shortened to the three printed numbers with their unit ("AH/AD 0.04 ± 0.01; ΔEa 2.5 ± 0.2;
  EaH 6.0 ± 0.2 kcal/mol"), because `tools/validate.py` limits the field to 15 words; reading 1 carries the longer form.
- The two variants whose rate constants the source calls less accurate (C266A, C266A/L268A; p. 1734) are entered as
  `verified` like the others; the source's caveat is quoted in their `notes`.

## Not entered (both readings)
- Row AnFNR of Table 2: footnote b, "Data from [22]" (rule 1). Ref. 22 is Peregrina et al., Biochim. Biophys. Acta
  1797 (2010) 1638–1646; it is not yet a source of the collection.
- Rows PsC266L and PsC266M: no reduction by NADPD (KIE, ΔEa and AH/AD "n.d."), so no isotope effect; their kobsHT is
  printed for one temperature.
- Table 1 values other than the two for XaFPR: attributed to refs. 22 and 57, or printed for one temperature.
- The column "Gating contribution" (rule 7; quoted in `notes` of the series). Points of Figs. 3 and 4 (rule 4).
  Anything from the supporting information (not in hand).

## Inconsistencies of the source (also in `SOURCE_INCONSISTENCIES.md`)
- EcFPR: the printed AH (2.4 × 10^13) and AD (1.3 × 10^11) give AH/AD = 185; printed 150 ± 47 (Table 2 and text,
  p. 1733). Entered as printed (T0218).
- C266A: EaD − EaH from the printed energies is 1.3; printed ΔEa 1.4 ± 0.04 (T0220).
- C266A/L268A: the printed Arrhenius parameters give a KIE of 2.9 at 5.3 °C against the printed 4.3 ± 1.0
  (M0856, T0221).
- The printed errors of ΔEa (0.02–0.2 kcal/mol) are smaller than those of EaH and EaD (0.2–1.7); not explained.
- The methods give the errors of kobsHT and kobsDT as "estimated below ±10%"; Table 2 prints 38.6 ± 5.9 s−1 (15 %)
  for PsFNR kobsDT and 0.38 ± 0.06 s−1 (16 %) for the double mutant.
- XaFPR: kHT 48.7 s−1 at 6 °C (Table 1) against kobsHT 37.6 ± 1.2 s−1 at 5.3 °C (Table 2); different analyses.
- Spelling: section 2.1 writes "C266AL268V" once for the double mutant C266AL268A.

Ferredoxin-NADP+ reductase is one of the families assigned on 15 December 2026, before any of its values was read,
to the part of the collection open to analyses; that designation is kept outside this repository and does not change
any row.
