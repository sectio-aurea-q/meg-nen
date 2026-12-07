# S076: second reading (ai-2, blind)

Fan, F.; Gadda, G. J. Am. Chem. Soc. 2005, 127(50), 17954–17961, doi:10.1021/ja0560377.
I read it from 14 phone photos of a paper copy. All photos have EXIF orientation 6 and were rotated with PIL into `r2/rot_photo_NN.jpg`. I enlarged Table 1 from photos 04 and 06 (`t1_a.png`, `t1_b.png`) and Table 3 from photos 08 and 10 (`t3_a.png`, `t3_b.png`). I did not look at any first reading.

## Pages in hand (all eight pages are present)

| page | content | photos |
|---|---|---|
| 17954 | title, abstract, introduction, refs 1–22 | 01 |
| 17955 | Schemes 1–2, introduction (E.C. 1.1.3.17, homodimer, ref. 27 structure) | 02 |
| 17956 | Experimental Procedures, eqs 1–6, start of Results | 03, 05 |
| 17957 | Fig. 1, **Table 1**, Results, footnotes 38–39 | 04, 06 |
| 17958 | Fig. 2, Table 2, Fig. 3, footnote 40 | 07, 09 |
| 17959 | Fig. 4, **Table 3**, Discussion, eqs 7–8 | 08, 10 |
| 17960 | Schemes 3–4, eq 9, Discussion, footnotes 45–48 | 11, 13 |
| 17961 | Discussion end, Conclusion, SI paragraph | 12, 14 |

Where a page was photographed twice, I compared the tables in both photos and they agree number for number. No supporting information is in hand. Tables S2 and S3 hold the per-pH and per-temperature rate constants and KIEs with their SDs; none of it is entered.

## Rows produced

- enzymes: 1 (`CHO_ARTGO_WT`, new, in the style of `CHO_ARTGO_H99N`)
- steps: 1 (`CHO_ARTGO_WT_CHOLINE`)
- measurements: 12 (M0767–M0778), from Table 1, p. 17957
- temperature: 2 (T0196 kcat/KM, T0197 kcat), from Table 3, p. 17959
- rates: 0 (header only)

## Decisions

### Enzyme and step
- The wild type is recombinant, from *A. globiformis* strain ATCC 8010, made from plasmid pET/codA1 (Materials, p. 17956). The source prints E.C. 1.1.3.17 (p. 17955), the same number UniProt gives.
- The source prints no accession. I looked up UniProt Q7X2H8 (CHOX_ARTGO, reviewed) on 7 Dec 2026. It lists 2JBV, 3LJP, 3NNE and 4MJW.
- RCSB shows no engineered mutation for 2JBV or 4MJW, so `pdb` = `2JBV;4MJW`. 3LJP (V464A) and 3NNE (S101A) are variants. 2JBV (1.86 Å) matches the unpublished 1.86 Å structure of ref. 27 in the source.
- I did not compare the sequences residue by residue.
- The step is the same as for S073: hydride from the α-carbon of the choline alkoxide to flavin N(5) (Discussion p. 17959, step 2 of Scheme 3; Conclusion), with `transfer = hydride`.

### measurements.csv: Table 1 (p. 17957)
- **Entered:** the rows [O2] = 0.97, 0.25 and 0.07 mM. Each has four columns: D(kcat/Km) YL, D(kcat/Km) YH, Dkcat YL and Dkcat YH. That makes 12 values.
- **Not entered:** the pKa columns, which are not isotope effects (rule 4).
- **Not entered:** the ∞ (saturating oxygen) row: 10.6 ± 0.6 / 10.6 ± 0.6 / n.a.; 7.5 ± 0.3 / 7.5 ± 0.3 / n.a. Footnote c says "Data are from ref 29" (rule 1).
- Row alignment: in print, the Dkcat columns sit about half a line higher than the D(kcat/Km) columns. I matched the rows by order: the n.a. entries belong to ∞, and the text's "~7.5 and ~6.0" pKa values fit. The reading is as follows.

| [O2] mM | D(kcat/Km) YL | YH | Dkcat YL | YH |
|---|---|---|---|---|
| 0.97 | 10.3 ± 0.4 | 5.6 ± 0.4 | 7.2 ± 1.0 | 5.5 ± 0.3 |
| 0.25 | 10.5 ± 0.4 | 3.7 ± 0.4 | 7.3 ± 0.3 | 3.2 ± 0.2 |
| 0.07 | 10.1 ± 0.2 | 2.6 ± 0.2 | 7.5 ± 0.6 | 1.8 ± 0.1 |

- **Temperature:** 25 °C (footnote a), so 298.15 K.
- **pH:** left empty. YL and YH are the limits at low and high pH of the fit to eq 4 (footnote b) over pH 5 to 10, not values at one pH. This follows the S073 precedent for pH-independent values.
- **Fields:** method noncompetitive (separate measurements, "alternating substrate isotopomers"). Labelled position as in S073. `heavy_other` 3 (1,2-[2H4]choline).
- **error_type:** not_stated. The Fig. 1 legend says the per-pH data have SDs in Table S2. It says nothing about the ± of the fitted limits. `n_measurements` is empty.
- **kind:** observed. These values are measured at fixed, non-saturating oxygen. The source explains the fall of YH by a reverse commitment (eqs 7–8) and calls none of them intrinsic.
- **value_origin `ratio` (uncertain):** each KIE is a ratio of steady-state parameters, and YL and YH are asymptotes of a fit of the KIE pH profile. Rule 14 has no category for a fitted pH limit. I followed the S073 pH-independent values (`ratio`). `combined` or `nd` are defensible alternatives, and a curator should decide this.
- **kcat rows:** kcat covers both chemical steps (footnotes 39 and 47). As in S073, these rows are entered under the choline step, and the notes say so.

### temperature.csv: Table 3 (p. 17959)
- **Series:** one for kcat/KM, one for kcat. Saturating oxygen, pH 8, 50 mM sodium pyrophosphate, 10–45 °C (283.15–318.15 K).
- **Not printed:** `n_temperatures`. Figures 3 and 4 each show 8 points, but I did not count them into the field.
- **AH_AX:** AH′/AD′ is 14 ± 3 and 12 ± 3. It is the ratio of the Eyring y-intercepts (footnote d; footnote 40).
- **dEa_kcal:** taken from ΔEa, 0.4 ± 4.2 and 2 ± 3 kJ/mol. ΔEa has no footnote. The Results take it from the Arrhenius analysis of the KIEs (Fig. 4, eq 6), so AH_AX and dEa come from two different fits, and the notes say so.
- **Conversions:** 0.4/4.184 = 0.09560; 4.2/4.184 = 1.004; 2/4.184 = 0.4780; 3/4.184 = 0.7170.
- **Sign (rule 10), heavy minus light:**
  - The Data Analysis section (p. 17956) defines "[Ea(D) − Ea(H)] is the isotope effect on the energy of activation".
  - The Eyring ΔH‡ for kcat agree (H 32, D 34 kJ/mol, difference +2 = ΔEa). For kcat/Km the difference is 18 − 18 = 0, which cannot decide 0.4.
  - Eq 6 is printed `ln(KIE) = ln[AH/AD] − [Ea(D) − Ea(H)/RT]`. The bracket is misplaced, and the sign contradicts the definition in the text, so it is a misprint.
- **Ea_light:** left empty (only ΔH‡ is printed). ΔH‡, −TΔS‡ and ΔG‡ are not entered.
- **Not entered:** the KIE row of Table 3 (10.6 ± 0.6; 7.5 ± 0.6). Footnote e says "kinetic isotope effects from ref 29" (rule 1).

### Rates
- **None entered.** Table 2 prints kcat/Km and kcat limits (Y) only at 25 °C, one temperature (rule 4b). Its ∞ rows also come from ref. 29.
- **Rates at other temperatures:** only in Fig. 3 (a plot) and Table S3 (not in hand).
- **Scheme 4 rate constants:** from ref. 29 (rule 1).

## Left out, with the rule
- Table 1 ∞ row and Table 3 KIE row: ref. 29 (rule 1).
- The abstract's "D(kcat/Km) was 10.6 ± 0.6" is the same ref-29 value (rule 1).
- Footnote 39, "a primary isotope effect of ~8": this is calculated from the ~10.6 of ref. 29 by dividing out an α-secondary effect of 1.24 and two β-secondary effects of 1.05. It is printed only as an approximation, inside a footnote that develops ref. 29's mechanism. **Borderline:** it could be read as a calculated isotope effect of the step under rule 4. I left it out under rule 1, because the input value is attributed to ref. 29 and "~8" is not an exact printed number.
- Footnote 46: "KIE of ~10 determined for k3" is attributed to earlier work. The estimates k4 = 6 to 17 s−1 and below 2 s−1 for D are ranges and estimates, not measured rate constants, at one temperature only (rules 1, 4b).
- pKa values (Tables 1 and 2), ΔH‡, ΔS‡ and ΔG‡: not isotope effects (rule 4).
- Everything else in Figures 1–4: plot values only (rule 4).

## Inconsistencies inside the source
1. **Eq 6** has the opposite sign and a misplaced bracket compared with the text's definition of [Ea(D) − Ea(H)] (see Sign).
2. **Table 3, AH′/AD′ for kcat is 12 ± 3.** Table 3's own −TΔS‡ values for kcat (30 ± 5 H, 33 ± 5 D) imply an intercept ratio of only exp(3/RT) ≈ 3.4. For kcat/Km, 24 and 30 give ≈ 11, against the printed 14. ΔG‡ = ΔH‡ − TΔS‡ is consistent in all four columns. ΔG‡ 62/67 gives KIE ≈ 7.5 and 42/48 gives ≈ 11.
3. **Recomputing the 25 °C KIE from Table 3:**
   - kcat/Km: 14·exp(0.4 kJ/RT) = 16.4 (11.9 with the other sign), against 10.6.
   - kcat: 12·exp(2 kJ/RT) = 26.9 (5.4 with the other sign), against 7.5.
   - The kcat check fails by a factor of 3.6 with the defined sign.
4. **Source of the saturating-oxygen data in Table 2:** footnote c of Table 2 attributes it to ref. 29. The Fig. 2 legend and the Results text (p. 17957) say ref. 30 (Ghanem et al.).
5. **kcat pKa range:** the text says the kcat pKa values span "from 6 to 7.2". Table 2 prints 6.0 to 7.1.

## Validator
I appended the rows to a scratch copy of the repository and ran `tools/validate.py`; the copy was then deleted. The schema checks pass. The sign check reports **8 problems**: T0196 against M0772 and M0776, and T0197 against M0769, M0770, M0773, M0774, M0777 and M0778. There are two reasons:
- **Different oxygen conditions.** The validator's MATCH key has no field for oxygen, so it pairs the saturating-oxygen series (Table 3) with the non-saturating Table 1 limits, which the source says are lowered by a reverse commitment.
- **Inconsistency 2/3 above** for kcat.

With the opposite sign, 2 problems would remain (kcat/Km YH at 0.25 and 0.07 mM), so the sign does not resolve this. I kept the sign the source defines. A curator needs to decide how these pairs should be handled. I did not move or bend any value to pass.

## Uncertain readings
- **All printed digits are clear** in both photos of each table, and the two photos agree. The only uncertainty is the row alignment of Table 1, described above, which I consider safe.
- **value_origin of the Table 1 limits:** `ratio`, versus `combined` or `nd`.
- **Footnote 39 "~8":** left out, borderline.
- **ΔEa sign for kcat/Km (0.4):** set by the definition. ΔH‡ gives no support either way.
