# S075 — Seymour and Klinman 2002, glucose oxidase surface variants — 7 December 2026

Source: Seymour, Klinman, Biochemistry 41 (2002) 8747–8758, doi:10.1021/bi020054g.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 7 December 2026. All twelve
pages are covered (pp. 8752, 8756 and 8757 photographed more than once); p. 8747 was photographed last and reached the
second reading only after it was finished (see below). No supporting information was in hand.

- `S075_Seymour2002_Biochem_photo01.jpg` (p. 8749), 562,725 bytes, SHA-256 333ee7be32841b1891bf38a7a937d39c02d875658d4a18845beb67acd62db6ff
- `S075_Seymour2002_Biochem_photo02.jpg` (p. 8748), 587,869 bytes, SHA-256 e367561b83c485e6d9c18068abf371672a0a5ab1e8e9322f301fe19ce79dcec0
- `S075_Seymour2002_Biochem_photo03.jpg` (p. 8750), 592,704 bytes, SHA-256 7d8aa6e73ace9a887f50ae602fab52ef7beb9c8179f97cbac845b346fee51678
- `S075_Seymour2002_Biochem_photo04.jpg` (p. 8751), 562,860 bytes, SHA-256 b01cc743aea6a6d0fe15d2f6aed14ba359d60400ab14e772d71244c880e2ab46
- `S075_Seymour2002_Biochem_photo05.jpg` (p. 8752), 579,858 bytes, SHA-256 843d573dbbf45115420f432a959c3d5e35fc524e8d09c5b2f62f63f5bc2e0caa
- `S075_Seymour2002_Biochem_photo06.jpg` (p. 8753), 563,553 bytes, SHA-256 fe80460d12276c901d823e44c6b71f1e77b194f71f1459a94aeb15e121b4336b
- `S075_Seymour2002_Biochem_photo07.jpg` (p. 8752), 558,328 bytes, SHA-256 7720bd053c051af8cf8820499bc8c44a95e46da928c363f5af07f56c1dff663b
- `S075_Seymour2002_Biochem_photo08.jpg` (p. 8754), 628,920 bytes, SHA-256 c25d462707deba4106a926940219cb5228250bcfd0ad8556f6d28d8b9873e3fd
- `S075_Seymour2002_Biochem_photo09.jpg` (p. 8755), 600,463 bytes, SHA-256 bc58b704668c4ca43233bd398de51e4ebc7c34f97be4f2ac92f4b3b2cff8a024
- `S075_Seymour2002_Biochem_photo10.jpg` (p. 8756), 619,320 bytes, SHA-256 9e822dc508e54cfbcaee27621c56c08f6b8ec9c1bb8a7be321ac23e260be6e35
- `S075_Seymour2002_Biochem_photo11.jpg` (p. 8757), 450,132 bytes, SHA-256 229884f58469a056996ac513ada903fcde643d2a7a667d0871c8648b372a2f01
- `S075_Seymour2002_Biochem_photo12.jpg` (p. 8757), 406,676 bytes, SHA-256 c8156d6f7bb6288cfae4f6d2dc354e02d1cf800351aac3568ae90b18e81e1fea
- `S075_Seymour2002_Biochem_photo13.jpg` (p. 8756), 565,811 bytes, SHA-256 75187b29cfd6606c2f5bb358146965c0f854495b72745289cee61036bd2e56c3
- `S075_Seymour2002_Biochem_photo14.jpg` (p. 8757), 443,408 bytes, SHA-256 19b05f95873b85e5588f9ae728d5271a7f816c586ad557ec836d3c52ee6782a0
- `S075_Seymour2002_Biochem_photo15.jpg` (p. 8756), 508,155 bytes, SHA-256 ff1fa19c7d38d24ef9e536098c9a160195d35b83dd1146a3d98e8754a3a1e854
- `S075_Seymour2002_Biochem_photo16.jpg` (p. 8757), 451,646 bytes, SHA-256 b2ad6cb67486aaf8806ea995ef6e74e1505b1767e81fbf2aad98bd5bdf67d6ac
- `S075_Seymour2002_Biochem_photo17.jpg` (p. 8758), 438,486 bytes, SHA-256 98ba76060e4aa8dbde65c69db6f77934188ddff4cf8f0f43313dc4d87730bda9
- `S075_Seymour2002_Biochem_photo18.jpg` (p. 8747), 577,185 bytes, SHA-256 09449862bc26824c535e92d714870cba9ca9855f97bed708864807bc53ed3f06

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>`; its values and decisions are
as delivered.

## Comparison
- 5 isotope effects (Table 1, competitive D/T at 33 °C, pH 9.0, one per enzyme form): value, error, error type
  (one standard deviation, Experimental Procedures), temperature, quantity, method, kind and heavy_other agree.
- 9 temperature series (Table 2, AD/AT of the present study: the full range 0–50 °C for all five forms, and the
  15–50 °C "int. est." column for the four modified forms; WT GO once, because Table 2 prints the same value in both
  columns, the full range having been used for it): values, errors, ranges and kind agree. The two readings numbered the
  series in a different order; the numbering of reading 1 is used.
- Both readings: no rate constants (kcat with [1-2H]-2-deoxyglucose is printed at 33 °C only, rule 4b); dEa empty
  (no difference in activation energy printed); the earlier-study rows of Table 2 not entered; `transfer` unknown.

## Differences and how they were settled
1. `value_origin` of M0762–M0766: `ratio` (reading 1) and `nd` (reading 2). `nd` is used: Table 1 does not say
   whether the 33 °C values were measured at that temperature or read from the temperature fits, nor whether they
   carry the correction for protium contamination that footnote a of Table 2 names for the AD/AT data.
2. `pH` of the series: empty (reading 1) and 9.0 (reading 2, from footnote d of Table 1). Empty is used: Table 2 and
   the text give no pH for the temperature studies; the notes give the pH of the Table 1 values.
3. `kind` of the "int. est." series: both readings entered `observed`. Footnote b calls the column the best estimate of
   the intrinsic value; this is an estimate from a restricted range, a hedged identification under rule 5.
4. Wording only: `name` of the enzymes from reading 2 (glucose oxidase with the source's label), `variant` from
   reading 1 (the source's label alone), `donor` and `labelled_position` from reading 2, `location` and `as_printed`
   (the number alone) from reading 1.

## Not entered
- Table 2 rows of earlier studies (data sets "1" and "40": WT GO, Degly205 GO, Rec205), recalculated by the source with
  a correction for protium contamination (rule 1). The text names these studies Kohen et al. (ref. 1) and Jonsson
  (ref. 56), while the data-set column prints 40 (Grant and Klinman 1989).
- ΔH‡ on kcat/KM with [1-3H]-2-deoxyglucose and ΔH‡ on kcat with [1-2H]-2-deoxyglucose (Table 2): single-isotope
  parameters with no field; they stand in the notes of the series.
- kcat at 33 °C (Table 1, one temperature, rule 4b); Swain–Schaad exponents (derived, "data not shown"); Tm, masses,
  correlation coefficients; values in Figs. 2–4 only (rule 4).
- The supporting information, which holds the D/T isotope effects at each temperature (rule 4a once in hand).

## Page 8747
The first page (title, abstract, start of the introduction) was photographed after both readings were finished. The
curator read it: the abstract gives AD/AT = 0.55–0.62 for the two PEG variants and the hyperglycosylated variant, which
is the range of the entered "int. est." series, and it names no value not in the tables and no hydride or atom of the
acceptor. No row changes.

## Noted inside the source
- Typographical slips: "PE-5000 GO" (p. 8753), "fraternal conversion" (Appendix).

Glucose oxidase belongs to the families set aside on 30 November 2026 as test material for analyses of the
collection; that designation is kept outside this repository and does not change any row.
