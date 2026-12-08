# S077 — Whittaker, Ballou and Whittaker 1998, galactose oxidase — 8 December 2026

Source: Whittaker, Ballou, Whittaker, Biochemistry 37 (1998) 8426–8436, doi:10.1021/bi980328t.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 8 December 2026; all eleven
pages, pp. 8433 and 8435 twice. The article has no supporting information.

- `S077_Whittaker1998_Biochem_photo01.jpg` (p. 8426), 675,451 bytes, SHA-256 3a59bbacbc68170f07c381404106beea03711941bd20e3180a2c96d7e4c5c773
- `S077_Whittaker1998_Biochem_photo02.jpg` (p. 8427), 808,657 bytes, SHA-256 07afeaedac61df201f7eb7440c1ba2ec946ca850dba2e62a25f82a9d8d8a10b5
- `S077_Whittaker1998_Biochem_photo03.jpg` (p. 8428), 732,183 bytes, SHA-256 eea196d1b1000773528c20e3905784c3747c61c8bdcd006629aba2123ce23bcb
- `S077_Whittaker1998_Biochem_photo04.jpg` (p. 8429), 660,631 bytes, SHA-256 4d75525d104945a2da2c7125cc8467d8f3a45cc48d0649dfe554bf776eacfaef
- `S077_Whittaker1998_Biochem_photo05.jpg` (p. 8430), 666,695 bytes, SHA-256 0a6d5978cc16cf227dbe6e99421025a287b823b69c96b5fc656e63ffc3794956
- `S077_Whittaker1998_Biochem_photo06.jpg` (p. 8431), 802,956 bytes, SHA-256 5ac51b48aa88a5fca7179c0b16ca491cac2aba3ba09b7e3c3e162e23a2a164cb
- `S077_Whittaker1998_Biochem_photo07.jpg` (p. 8432), 726,133 bytes, SHA-256 e3191e70ff927935cb00c0c1edfa7280d4e8e9aafcac1ed67a0c207beffb0ed7
- `S077_Whittaker1998_Biochem_photo08.jpg` (p. 8433), 742,547 bytes, SHA-256 89dceaf8ac04c2d6610c32decb25117c3b09e239a2c3bada1e085434ade8b75a
- `S077_Whittaker1998_Biochem_photo09.jpg` (p. 8434), 664,002 bytes, SHA-256 4cedacd92922910b77eab785a3a94f415227f05132375122cb265babbdbfb7ff
- `S077_Whittaker1998_Biochem_photo10.jpg` (p. 8433), 727,683 bytes, SHA-256 96067b4fb6188b9d6f6065bdb2b0f3eb78eeb6ea5e0c31ca1c63ac0b73a3e4f3
- `S077_Whittaker1998_Biochem_photo11.jpg` (p. 8435), 698,565 bytes, SHA-256 bebf5ee7d1ef8724aa993208a8c786fde98c6ad1d8eb26177aadbdda2f5710f8
- `S077_Whittaker1998_Biochem_photo12.jpg` (p. 8436), 313,128 bytes, SHA-256 e4dee100d18f1fb465b53569ee38ae9b651550f145a57a30b41e3bacc0e4ef5b
- `S077_Whittaker1998_Biochem_photo13.jpg` (p. 8435), 615,760 bytes, SHA-256 2487755bcf5515d646b6ab4fe9727bc40ceca1f919eef01b2c60fd26a99f0070

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>` and the photo paths `<photo>`;
its values and decisions are as delivered. The rows entered are in `rows_entered_*.csv`.

## Comparison
- Agree in value, error, error type, temperature, quantity, method, kind, heavy_other, heavy_solvent, oxygen and
  value_origin: Table 1 kH/kD 21.1 (H2O, M0779) and 21.3 ± 2.5 (D2O, M0780), the solvent effect 0.99 ± 0.05 (M0781),
  the steady-state value 22.5 ± 2 at 4 °C (M0782), and the temperature series T0198 (4–45 °C, AH/AD 0.25,
  Ea(D) − Ea(H) 10.4 kJ/mol = 2.486 kcal/mol, heavy minus light by the source's own definition of the slope of Fig. 7).
  Both readings set quantity `other` for the steady-state rows (the source does not call them kcat/KM) and left
  n_temperatures empty (Fig. 7 shows about nine points; points counted in a figure are not entered).
- Enzyme and step agree in substance (galactose oxidase, EC 1.1.3.9, PDB 1GOG; pro-S C6 hydrogen to the Tyr272
  phenoxyl, hydrogen atom). Reading 2 looked up UniProt P0CS93 through 1GOG; checked against UniProt and kept, with a
  note that the entry is filed under Gibberella zeae and the source names Dactylium dendroides.

## Settled outside the two readings
Reading 2 entered seven values that reading 1 had not. The curator decided:
- Entered: the turnover-time ratios 24.1 (D2O, M0783) and 23.8 (H2O, M0784), measured values printed in the text;
  quantity `other`, value_origin `ratio` (the "correction" is the normalisation to enzyme concentration, as reading 2
  argues), oxygen `nd` (0.58 mM after mixing, consumed during the measurement; reading 1 had not entered these rows,
  reading 2 coded `nd`).
- Not entered: Table 2 kred KIE 24.3 (fit of the same traces as M0783) and the Fig. 6 fit parameter
  (kH/kD)red = 22 (fit of the same oxygen-uptake data whose low-substrate value is M0782): second estimates of the
  same measurements.
- Not entered: the oxygen half-reaction (Table 2 7.8, Fig. 6 legend 8.5, abstract 8 ± 1, p. 8433 8) and its step:
  the source states on p. 8433 that it cannot distinguish a KIE on the oxygen reaction from similar limiting rates
  of the two half-reactions. The four places also print different numbers (noted by reading 2).
- Not entered: "approximately 13" at 45 °C (approximate, the upper end of the series T0198).

## Not entered (both readings)
- The abstract's 21.2 (1.59 × 10^4 / 7.50 × 10^2), the mean of the two Table 1 rows.
- All rate constants: printed at 4 °C only (rule 4b).
- Values of other papers in the introduction (7.7, 8.7, 3.1–3.9, 1.55) and on p. 8431 (ref. 29); semiclassical
  limits; Kd and Km.

## Noted inside the source
- kred,D differs between Table 1 (7.49–7.52 × 10^2) and Table 2 (6.3 × 10^2 M−1 s−1), different methods.
- Recomputed 0.25 · exp(10.4 kJ mol−1 / RT) gives 22.8 at 4 °C and 12.7–12.8 at 45 °C against the printed 22.5 and
  about 13.
- The substrate is dideuterated at C6 and only the pro-S hydrogen is transferred: every primary row carries
  heavy_other 1.

Galactose oxidase belongs to the families set aside on 30 November 2026 as test material for analyses of the
collection; that designation is kept outside this repository and does not change any row.
