# S079 — Francisco, Knapp, Blackburn and Klinman 2002, peptidylglycine α-hydroxylating monooxygenase — 9 December 2026

Source: Francisco, Knapp, Blackburn, Klinman, J. Am. Chem. Soc. 124 (2002) 8194–8195, doi:10.1021/ja025758s.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 9 December 2026; both
pages. The supporting information (input parameters of the tunnelling model) is not in hand.

- `S079_Francisco2002_JACS_photo01.jpg` (p. 8194), 639,536 bytes, SHA-256 ea5308c6a9cdb7f33505b2a0031724e990680babdd4f9c58ebfeac8a0816793a
- `S079_Francisco2002_JACS_photo02.jpg` (p. 8195), 789,057 bytes, SHA-256 5764490e0dd0f29b26c0e0668c4069341eed31d7caa5cf6ee31d993c5bafca98

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>` and the photo paths `<photo>`;
its values and decisions are as delivered. The rows entered are in `rows_entered_*.csv`.

## Comparison
- Agree in every value and field: intrinsic Dk on kcat/KM 10.4 ± 0.3 at 37 °C and 11.7 ± 0.7 at 15 °C (M0785, M0786;
  competitive, intrinsic, `combined`, standard error per footnote 8), Dkcat 1.37 ± 0.19 and 1.25 ± 0.23 (M0787, M0788;
  observed, method read as noncompetitive by both), the intrinsic temperature series T0206 (5–45 °C, AH/AD 5.9 ± 3.2,
  Ea(D) − Ea(H) 0.37 ± 0.33 kcal/mol, sign from the source's own equation), and kcat 34.4 ± 0.8 s−1 at 37 °C and
  4.33 ± 0.12 s−1 at 15 °C (R0462, R0463). Both readings set heavy_other nd (labelling not described) and oxygen nd
  on the competitive rows ("under an atmosphere of oxygen").
- Recomputed: 5.9 · exp(0.37 kcal mol−1 / RT) gives 10.8 at 37 °C and 11.3 at 15 °C against the printed 10.4 and 11.7.

## Settled outside the two readings
- Enzyme: reading 2 named the enzyme PHM_RAT_WT with UniProt P14925 from background knowledge, not from the source.
  Rule 6 excludes it: the pages read name neither organism nor construct (ref. 8 points to a cell line of Mains and
  Eipper, ref. 26). Reading 1 is used: PHM_WT, organism not stated, uniprot and pdb empty. The EC number 1.14.17.3
  is not printed in the source and is noted as such.
- Reading 2 entered the chemical rate estimates kchem 870 ± 60 s−1 (37 °C) and 180 ± 20 s−1 (15 °C) as rate
  constants. Not entered: the source calculates them from kcat, Dk and Dkcat (kchem = kcat(Dk − 1)/(Dkcat − 1),
  ref. 22) and calls them estimates; rule 4b takes printed rate constants, and nothing derived is stored as one.
  Reading 2 recomputed them (873.9 and 185.3), and they stand here.
- dEa written as printed (0.37 ± 0.33 kcal/mol; no conversion, so rule 10's four figures do not apply).

## Not entered (both readings)
- Values in Fig. 1A/1B other than the two Dk printed in the text (rule 4); "primary H/D IE of 10.5" (no temperature,
  rule 11); the averaged secondary effect 1.27 ± 0.09 (no temperature, rule 11); ΔH‡ ca. 13 kcal/mol (estimate);
  semiclassical limits, the exponent 1.442 and the model parameters λ and ωg.

Peptidylglycine α-hydroxylating monooxygenase belongs to the families set aside on 30 November 2026 as test material
for analyses of the collection; that designation is kept outside this repository and does not change any row.
