# S071 — Carro et al. 2017, aryl-alcohol oxidase — 30 November 2026

Source: Carro, Martínez-Júlvez, Medina, Martínez, Ferreira, Phys. Chem. Chem. Phys. 19 (2017) 28666–28675,
doi:10.1039/C7CP05904C. File read: the publisher PDF as held in the repository of the Centro de Investigaciones
Biológicas (CIB-CSIC), SHA-256 1e405801c6e9f677f9cec01bd6e3233c438039dad5ce8267590bdac5f08d6379. The supporting
information (Tables S2–S7) was not in hand; nothing from it is entered.

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). Digits were checked on page images at 300 dpi in both readings.

## Comparison
- 20 isotope effects (Table 2: Dkcat and D(kcat/Km), 10–30 °C; Table 3: Dkred with [α-2H2] and (R)-[α-2H], 6–14 °C):
  value, error, error type (S.D.), temperature, quantity, heavy_other, kind and value_origin agree in every row.
- 6 temperature series (Table 1, native; Table 4, Y92F/Y92L/Y92W): range, number of temperatures, AH/AD, ΔEa and
  EaH agree in every row. Reading 2 wrote 4.3e-7, reading 1 0.00000043; entered as 0.00000043.
- Sign: the source labels the row ΔEa(D–H); recomputing the single effects of Table 3 from Table 1 gives 10.0 against
  9.6 (dideuterated, 10 °C) and 6.1 against 6.0 (monodeuterated, 10 °C).

## Differences and how they were settled
1. `pdb` of the native enzyme: reading 2 gave 3FIM;5OC1, reading 1 only 5OC1. The source names both (5OC1 solved
   here, 3FIM used as search model); both are wild-type P. eryngii AAO. Settled: 3FIM;5OC1.
2. `heavy_other` and `labelled_position` of the Tyr92 variants (T0179–T0181): reading 2 entered [α-2H2] (1),
   reading 1 left it open (nd). The source contradicts itself: the Table 4 caption names (R)-[α-2H]-p-methoxybenzyl
   alcohol, while the text (p. 28671) and the Fig. 4 legend name [α-2H2]. Settled for nd; the series stay in the
   collection with the contradiction in `notes`.

## Not entered
kred of the variants in Table 4 (no temperature stated, rule 11); the average D(kcat/Km) 4.3 ± 1.3 (an average of
rows already entered); "KIE ~4 at 20 °C" from the discussion; the equilibrium isotope effect 1.24 (from ref. 37);
all SI values.

## Noted inside the source
Y92F: the printed AH and AD give 0.646, the table prints 0.591. Native kcat: EaD − EaH from the printed Ea is 9.8,
the table prints ΔEa 9.9. Both printed values are entered as printed.

These rows belong to the families set aside on 30 November 2026 as test material for analyses of the collection;
that designation is kept outside this repository and does not change any row.
