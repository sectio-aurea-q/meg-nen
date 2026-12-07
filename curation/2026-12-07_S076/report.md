# S076 — Fan and Gadda 2005, choline oxidase (wild type) — 7 December 2026

Source: Fan, Gadda, J. Am. Chem. Soc. 127 (2005) 17954–17961, doi:10.1021/ja0560377.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 7 December 2026; all eight
pages, several twice. No supporting information was in hand (Tables S1–S3 hold the individual rates and isotope
effects).

- `S076_Fan2005_JACS_photo01.jpg` (p. 17954), 632,062 bytes, SHA-256 ba63d87e1c54bd2097160c66a0239d434b76ccf9ed6d57bfaf4f5f14d40473ed
- `S076_Fan2005_JACS_photo02.jpg` (p. 17955), 520,108 bytes, SHA-256 68a0e529699f4129c508d5fd9f6e1c56993f2734f8914a33565182abfa561ff6
- `S076_Fan2005_JACS_photo03.jpg` (p. 17956), 738,707 bytes, SHA-256 db2dbfdab4f0a532fed1d886e6e0f74e24452d57c20fda5ebce825e8755905bf
- `S076_Fan2005_JACS_photo04.jpg` (p. 17957), 633,854 bytes, SHA-256 f6b6b9abcbea85e60f2d4ad2d7676e12cb45c574e2e4cd35bd1e9dae506535f7
- `S076_Fan2005_JACS_photo05.jpg` (p. 17956), 662,123 bytes, SHA-256 8e44485da6e93df0d0b626da95203bc93566a63ebee8f2e3e75b3431f8445ae5
- `S076_Fan2005_JACS_photo06.jpg` (p. 17957), 617,056 bytes, SHA-256 b71dbd68de15054a27d5a9fdfeca8dd6e19dab4826c33c94c6625fa0806f5f48
- `S076_Fan2005_JACS_photo07.jpg` (p. 17958), 446,118 bytes, SHA-256 bc031018d2f23b0a571760090647b87a11ce6e8a5e8ecb066c85bbd0f5a7d543
- `S076_Fan2005_JACS_photo08.jpg` (p. 17959), 649,350 bytes, SHA-256 dd4d46ff7e693f178cf3ca7e17aa10958094dcb877b6868477ea484bfc8d9ae1
- `S076_Fan2005_JACS_photo09.jpg` (p. 17958), 437,283 bytes, SHA-256 d60954aef95771561988022b9b28c4e2bb1387fbd6ef378b5d472682c3c0a60d
- `S076_Fan2005_JACS_photo10.jpg` (p. 17959), 619,807 bytes, SHA-256 ba61c855c67a0e2f224a65765f278610303cc2546ac872f8c790e54cd3f68aa7
- `S076_Fan2005_JACS_photo11.jpg` (p. 17960), 653,004 bytes, SHA-256 45199447ce1cdbd03cd27f5cad6ddca8948a2c627b5368bd970073e7cb1ec32d
- `S076_Fan2005_JACS_photo12.jpg` (p. 17961), 596,100 bytes, SHA-256 c5931627849e404e0a2751afc3d87d672075c30c982ad0d3af1d228d293b7c70
- `S076_Fan2005_JACS_photo13.jpg` (p. 17960), 752,871 bytes, SHA-256 be3558b7ede67c4cfec98384b96031e636d23faed986975db7268655463280ec
- `S076_Fan2005_JACS_photo14.jpg` (p. 17961), 391,909 bytes, SHA-256 bfdcd2df15d2cdb892f823d000727077c62060cbc12da489f2591d5c1b053348

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>`; its values and decisions are
as delivered.

## Comparison
- 12 isotope effects (Table 1: limiting values at low and high pH of D(kcat/Km) and Dkcat at 0.97, 0.25 and 0.07 mM
  oxygen, 25 °C): value, error, error type, temperature, quantity, method, kind, heavy_other and value_origin agree;
  both left pH empty (limits of the pH profile, as for S073).
- 2 temperature series (Table 3, saturating oxygen, pH 8, 10–45 °C): AH′/AD′ 14 ± 3 and 12 ± 3; ΔEa 0.4 ± 4.2 and
  2 ± 3 kJ mol−1, converted to 0.09560 ± 1.004 and 0.4780 ± 0.7170 kcal/mol, heavy minus light. Values agree; the
  readings differed only in the written precision of the conversion (four significant figures are used, rule 10) and
  in writing pH 8 or 8.0.
- Enzyme (CHO_ARTGO_WT, UniProt Q7X2H8, PDB 2JBV;4MJW) and step (hydride from the α-carbon of the choline alkoxide to
  FAD N5) agree.

## Settled outside the two readings
- The validator paired the two series (saturating oxygen) with the Table 1 values at 0.07–0.97 mM oxygen and reported
  eight mismatches. Rule 15 was added (`curation/2026-12-07_rule15_oxygen/`): the Table 1 rows carry their oxygen
  concentration, the series `saturating`, and they are no longer compared.
- value_origin of the pH limits: both readings `ratio`; reading 2 named `combined` and `nd` as alternatives. `ratio` is
  kept: the limits are fitted asymptotes of measured ratios, as for the pH-independent values of S073.

## Not entered
- The row [O2] ∞ of Table 1, the KIE row of Table 3 and the abstract's 10.6 ± 0.6: data from ref. 29 of the source
  (Fan and Gadda, J. Am. Chem. Soc. 127 (2005) 2067–2074), which is on order (rule 1).
- The primary effect of about 8 in footnote 39, calculated from the ref. 29 value with assumed secondary effects.
- Table 2 (kcat/Km, kcat and pKa at 25 °C only; rule 4b), pKa values, single-isotope activation parameters (they stand
  in the notes of the series), Scheme 4 rate constants (from ref. 29), values in Figs. 1–4 (rule 4).

## Noted inside the source
- Eq 6 is printed ln(KIE) = ln[AH/AD] − [Ea(D) − Ea(H)/RT]; the Data Analysis text names [Ea(D) − Ea(H)] the isotope
  effect on the activation energy, and the printed ΔH‡ for kcat (32 and 34) agree with heavy minus light. As in S073.
- AH′/AD′ comes from the Eyring intercepts, ΔEa from the Arrhenius fit of the isotope effects: two fits.
- For kcat, AH′/AD′ = 12 does not follow from the printed −TΔS‡ (30 and 33 kJ mol−1, about 3.4), and 12 · exp(ΔEa/RT)
  gives about 27 at 25 °C against the 7.5 of ref. 29. For kcat/Km, 14 · exp(0.4 kJ/RT) gives 16.4 against 10.6.
- Table 2 footnote c names ref. 29 for the saturating-oxygen data; the Fig. 2 legend and the Results name ref. 30.
- The text gives the kcat pKa range as 6 to 7.2; Table 2 prints 6.0 to 7.1.

Choline oxidase belongs to the families set aside on 30 November 2026 as test material for analyses of the
collection; that designation is kept outside this repository and does not change any row.
