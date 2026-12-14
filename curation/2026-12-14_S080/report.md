# S080 — Jonsson, Edmondson and Klinman 1994, monoamine oxidase B — 14 December 2026

Source: Jonsson, Edmondson, Klinman, Biochemistry 33 (1994) 14871–14878, doi:10.1021/bi00253a026.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 9, 10 and 14 December 2026;
all eight pages, several of them twice (the sharper photo was read, the other compared). No supporting information
exists.

- `S080_Jonsson1994_Biochem_photo01.jpg` (p. 14871), 755,901 bytes, SHA-256 3b3ddb41d9b8ff79067415307d34d86f28c8c5f609b4aa640c29046f6ab60eff
- `S080_Jonsson1994_Biochem_photo02.jpg` (p. 14872), 815,423 bytes, SHA-256 58d627fd906f6b54626050fd2b5fa481dd68fdfb4eb33347ee8c7af4d1854c82
- `S080_Jonsson1994_Biochem_photo03.jpg` (p. 14873), 695,860 bytes, SHA-256 dfdeb3f8411c39720cb274086bdd9517df0e855f125c97665f62256ffa4654dc
- `S080_Jonsson1994_Biochem_photo04.jpg` (p. 14874), 1,062,453 bytes, SHA-256 adebb8d3cdc8f91d28c6b931c6e750095de01fd769eb6f4cc382778e382796b0
- `S080_Jonsson1994_Biochem_photo05.jpg` (p. 14874), 439,967 bytes, SHA-256 6d6f46712885cdd161eaad7d68c25fce0fe393032c2796bce2d36b96384d5ecf
- `S080_Jonsson1994_Biochem_photo06.jpg` (p. 14875), 433,351 bytes, SHA-256 77ac6da08f8a0a2340016b8de6a684ca1ac1ef117db085a91c1f55150ba91ebc
- `S080_Jonsson1994_Biochem_photo07.jpg` (p. 14876), 510,310 bytes, SHA-256 3408158ef366b5a954883e992aa1cbfc53bdabb1cb5d8994d0055bc40b56470e
- `S080_Jonsson1994_Biochem_photo08.jpg` (p. 14876, left half), 379,224 bytes, SHA-256 9176380eebd565f76ce05f49cd7649a1e8d2261f9feed82c15f71f4552584185
- `S080_Jonsson1994_Biochem_photo09.jpg` (p. 14876), 535,707 bytes, SHA-256 caa5d5d5f9430b55d32be78e516780b6fe42191c97b85300dd8deb3d23d80073
- `S080_Jonsson1994_Biochem_photo10.jpg` (p. 14877), 445,292 bytes, SHA-256 5afee3083ff9790ff077b5de0f0c597b073949a3fd42c19eb5e889083d7ca39e
- `S080_Jonsson1994_Biochem_photo11.jpg` (p. 14877), 484,225 bytes, SHA-256 6dfcb7497f6a3df0a5e61bc0c0d4c802fb11806a3716c8a88ae8a6905b56ff38
- `S080_Jonsson1994_Biochem_photo12.jpg` (p. 14878), 839,329 bytes, SHA-256 fb20874fb8672a6a16351a34bb3d8ea832aaadcfe565374d0091647e7a68fac9
- `S080_Jonsson1994_Biochem_photo13.jpg` (p. 14878), 1,029,862 bytes, SHA-256 7d5e13a5ed726d21368afc802c3321438427f1e13f98795653979360b4d399ab
- `S080_Jonsson1994_Biochem_photo14.jpg` (p. 14873), 393,308 bytes, SHA-256 fec4280740158fab1d46ed8da2bd481901c09eb4c55181c70bb1bc6b6cf1dc3a
- `S080_Jonsson1994_Biochem_photo15.jpg` (p. 14872), 426,994 bytes, SHA-256 5914eaca841a5736287a8d985f70a176aa78c561779c7dd1ea762fbe476eaf7c

Two readings, the second blind (rule 2): `reading1_*.csv` with `reading1_report.md` (ai-1) and `reading2_*.csv` with
`reading2_report.md` (ai-2). The two were made in parallel and neither reader saw the other's files. In the repository
copies the working directory is written `<workdir>`. The rows entered are in `rows_entered_*.csv`.

## Comparison
- Agree in every value, error, error type, n_measurements, temperature, pH, quantity, method, kind, value_origin and
  heavy_other of the 46 single values: Table 1 (pH 7.5; 2.0, 25.0, 43.2 °C) and Table 3 (pH 6.1; 10–43 °C), the
  competitive 1° and 2° kH/kT and kD/kT on kcat/KM, observed, sd (M0789–M0828; kD/kT `corrected` for the 3 % protium
  in the deuterated substrate, kH/kT `ratio`); Table 2 (25 °C), the noncompetitive D(Vapp) and D(Vmax/KM) at pH 6.0,
  7.5 and 9.0 (M0829–M0834; dideuterated substrate, heavy_other 1, error type not stated).
- Agree in the five temperature series (pH 6.1, 10–43 °C, 7 temperatures of Table 3): primary AH/AT 0.13 ± 0.03 and
  AD/AT 0.52 ± 0.05 (T0207, T0208), secondary AH/AT 0.77 ± 0.15 and AD/AT 0.92 ± 0.04 (T0209, T0210), and the H/D
  difference Ea(D) − Ea(H) = 9 kJ/mol that the source calculates from the H/T and D/T slopes (T0211).
- dEa of T0207 and T0208 is not printed as an energy: both readers took the slopes of the observed fits printed in
  the Fig. 3 legend (1536.7 K and 489.85 K) times R, giving 3.054 and 0.9734 kcal/mol, heavy minus light. The sign
  agrees with the source's own Ea(D) − Ea(H) = +9 kJ/mol. Recomputed: the two fits give 22.5 and 2.69 at 25 °C against
  the printed 21.98 and 2.690, and their difference, 2.08 kcal/mol, against the printed 9 kJ/mol (2.151 kcal/mol).
- Both left out the exponents (derived quantities), the Swain–Schaad estimate kH/kD 8.4, the text value 21.4 ± 0.8
  (Table 1 rounded), the values simulated with an assumed commitment C = 0.6 (intrinsic 35.6 or 36 and 1.54, AH/AT 0.19,
  AD/AT 0.59) and the activation enthalpies 63 and 54 kJ/mol (from a graph not shown, with no stated quantity).
- The source prints AD/AT as 0.52 in the text and abstract and 0.53 in the Fig. 3 legend for the same fit; 0.52 is
  entered, the other is noted.

## Differences and how they were settled
- Enzyme id: `MAOB_BOVIN_WT` (ai-1) against `AOFB_BOVIN_WT` (ai-2, the UniProt mnemonic). The collection names
  enzymes by the common abbreviation and the organism code (`DHFR_ECOLI`, `YADH_YEAST`); `MAOB_BOVIN_WT` is entered.
- Acceptor: same content in different words; ai-2's wording is entered.
- Oxygen of the Table 2 rows: `~0.260` (ai-1) against `~0.26` (ai-2) for the printed "~260 µM"; `~0.260` keeps the
  printed digits.
- heavy_other of T0211: 1 (ai-1) against 0 (ai-2). The H/D difference compares the [1,1-1H2] substrate of the H/T
  series with the [1,1-2H2] substrate of the D/T series, so the non-transferred position also changes from H to D;
  by the rule of 18 November 2026 (a dideuterated substrate in a primary row counts 1) the count is 1.
- `transfer` is `H_atom` in both readings, from the Discussion's "single-step hydrogen atom abstraction" as the most
  straightforward mechanism; the introduction calls the nature of the step not known. Both notes say so.
- Wording of `labelled_position`, `conditions`, `location` and `notes` differs; ai-1's wording is entered.
