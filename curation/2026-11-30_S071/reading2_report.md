# Reading 2 (ai-2, blind) — S071 Carro et al. 2017, PCCP 19, 28666–28675, doi 10.1039/c7cp05904c

Read: whole article (pdftotext), pages 3, 5, 6, 7, 8 rendered at 300 dpi; every digit of Tables 1–4,
the Table footnotes, the stopped-flow method paragraph and the Dk2 ~ Dkred equation checked on the image.
SI (Tables S2–S7) not available: nothing from it entered.

## Entered

- enzymes: 4 (WT, Y92F, Y92L, Y92W). steps: 4 (one per enzyme, substrate p-methoxybenzyl alcohol,
  donor Cα pro-R H, acceptor FAD N5, transfer `hydride` — Scheme 1 and Table 1/4 captions say hydride).
- measurements: 20 — Table 2 (native, Dkcat and D(kcat/Km), 10–30 °C, [α-2H2]) and Table 3 (native,
  Dkred with [α-2H2] and (R)-[α-2H], 6–14 °C).
- temperature: 6 — Table 1 (native: kcat [α-2H2]; kred [α-2H2]; kred (R)-[α-2H]) and Table 4 (Y92F, Y92L, Y92W kred).
- rates: none (see below); no reading2_rates.csv created.

## Judgement calls

1. **kind = observed everywhere.** The Discussion writes "Dk2 ∼ Dkred, is the intrinsic isotope effect";
   the tilde is an approximate identification (hedged, rule 5) and does not say which of the two
   labels' Dkred is meant. The statement that kcat "is limited by the rate of HT, reflecting only this chemical
   step" is attributed to earlier work (ref. 10), so it is of earlier work, not of this measurement. D(kcat/Km)
   is explicitly called masked by commitment. A first reader could take Dkred as intrinsic; I did not.
2. **quantity:** kred (limiting rate of flavin reduction, stopped-flow, eqn 2) = `single_turnover`;
   D(kcat/Km) = `kcat/KM` (Km of the alcohol, Km(al)).
3. **heavy_other:** [α-2H2] = 1 (dideuterated centre); (R)-[α-2H] = 0.
4. **error_type = sd** for Tables 2 and 3 (footnotes: "value ± S.D."); n_measurements empty (not stated).
5. **Sign (rule 10):** the source defines ΔEa(D–H) = EaD − EaH (Results, p. 28669); EaD − EaH reproduces every
   printed ΔEa (kcat: 16.2 − 6.4 = 9.8 vs printed 9.9, rounding). Recomputation of the single KIEs from
   AH/AD and ΔEa: kcat 18.8 (10 °C) / 10.3 (20 °C) vs 15.6 / 9.1; kred d2 10.0 vs 9.6 (10 °C);
   kred d1 6.1 vs 6.0 (10 °C); Y92F 10.2, Y92L 8.9 (10 °C), Y92W 8.8 (20 °C) — the last three only against
   Fig. 4D by eye (not entered). All within the factor-3 check.
6. **T ranges and n_temperatures** from Methods/Table footnotes: native steady state 10, 15, 20, 25, 30 °C (n 5);
   native, Y92F, Y92L stopped-flow 6–14 °C every 2 °C (n 5); Y92W 12, 16, 20, 25 °C (n 4).
7. **AH_AX** of the native kcat series written as `4.3e-7` (printed 4.3 × 10^−7); check that the import accepts
   this notation. Ea_light_kcal filled from EaH; AH, AD and EaD in notes. No ± is printed for any Arrhenius parameter.
8. **as_printed** for series holds EaH, ΔEa(D–H) with unit, and AH/AD (≤ 15 words); the rest in notes.
9. **UniProt O94219** (unreviewed TrEMBL; EC 1.1.3.7; EMBL AF064069). The article prints GenBank "F064069" —
   apparently AF064069 with the "A" missing. **PDB** for WT: 3FIM (named in the article) and 5OC1 (deposited
   in this article); RCSB lists only these two entries for O94219, neither carries an engineered mutation.
   No PDB entries for the Tyr92 variants.
10. pH written 6.0 (Methods "pH 6.0"; footnotes "pH 6").

## Inconsistencies inside the source

1. **Table 4 caption vs text (labels).** Caption: "oxidation of [α-H2] and (R)-[α-2H]-p-methoxybenzyl alcohols by
   Tyr92 variants". Results ("analysed by using α-protiated and [α-2H2]-p-methoxybenzyl alcohols"), Discussion
   (Y92F "with [α-H2] and [α-2H2]") and the Fig. 4 legend (all panels "[α-2H2]") say dideuterated. Fig. 4D values
   (ln Dkred ≈ 2.2–2.3, KIE ≈ 9–10) and the text's "virtually identical to native (ΔEa ≈ 1.5, AH/AD ≈ 0.6)"
   match the native [α-2H2] series, not the (R)-[α-2H] one. Methods list all three substrates for native, Y92F and
   Y92L, which leaves open whether the variants were also measured with (R)-[α-2H]. I entered [α-2H2] (heavy_other 1)
   for R2-T04..T06 and flagged it; a settlement could also justify `heavy_other = nd`.
2. **Y92F AH/AD.** 3.1 × 10^8 / 4.8 × 10^8 = 0.646, outside the rounding range of the printed 0.591 (0.629–0.663).
   Entered as printed (0.591). Y92W: 7.7e7/1.5e7 = 5.13 vs 5.260, within rounding.
3. **Native kcat ΔEa:** 16.2 − 6.4 = 9.8 vs printed 9.9 (rounding of the Ea values, acceptable).
4. **D(kcat/Km) average.** Text: "temperature independent (average 4.3 ± 1.3)". The mean of the five Table 2
   values is 4.3, but their SD is ~0.6; the ± 1.3 is not explained. Not entered (no single temperature; average).
5. **Fig. 3 symbols:** legend A gives (R)-[α-2H] = open circles, [α-2H2] = triangles; legend B gives
   (R)-[α-2H] = triangles, [α-2H2] = open circles. The plotted values agree with Table 3 under both legends
   (lower Arrhenius line = slower = d2 in A; upper KIE line = d2 in B), so the legends are internally consistent
   only by panel; no effect on entered values.
6. **Y92 text:** "The Y92F and Y92L variants showed similar reduction rates and affinity to those reported for
   native AAO, while Y92L showed 2-fold lower affinity" — Y92L appears on both sides (one is presumably Y92F or the
   first should be Y92F only). Not relevant to entered values.
7. **Y92W efficiency:** Results "7- and 200-fold lower reduction rate and affinity"; Discussion "HT efficiency …
   reduced by almost 100-fold". Not entered.
8. Results paragraph on native kred: "the KIE estimated with the monodeuterated substrate is more temperature-dependent
   … (3.9 and 1.5 kcal/mol for ΔEa(D–H)), opposite to the pattern of primary Dkred (Table S4)" — confusingly worded
   (it presumably means the secondary KIE pattern); no effect on values.
9. Table 4 kred values (Y92F 108.4 ± 0.8 / 12.3 ± 0.1 s−1 etc.) carry no stated temperature.

## Not entered, and why

- **Table 4 kred (H and D) for Y92F/Y92L/Y92W**: no temperature stated, only one value per isotope → fails rule 4b
  (≥ 2 temperatures, stated T) and rule 11. The KIE that would follow from their ratio (≈ 8.8, 8.2, 9.3) is not
  printed → not entered.
- **Rate constants** of native (kcat, kred at each T): only in SI Tables S2/S3 (not available) or plots → none.
- **Text average D(kcat/Km) 4.3 ± 1.3** (10–30 °C average, no single temperature).
- **"KIE ∼ 4 between 0.05–1.3 mM O2 at 20 °C"** (D(kcat/Km(al)), Discussion): approximate ("∼"), no error; the same
  quantity at 20 °C is already in Table 2 (4.3 ± 0.7). Not entered; a first reader might enter it as value 4.
- **Secondary KIE D2kred**: only in SI Table S4; not entered (ratio of Table 3 columns is not printed by the source).
- **Equilibrium isotope effect DEq = 1.24**: taken from ref. 37, an input to the equation, not a measured KIE.
- **Arrhenius parameters of kcat/Km** (Fig. 2C has fit lines): no numbers printed.
- **SI values**: not available.
