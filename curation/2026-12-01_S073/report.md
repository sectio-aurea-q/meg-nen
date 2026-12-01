# S073 — Quaye et al. 2009, choline oxidase H99N — 1 December 2026

Source: Quaye, Cowins, Gadda, J. Biol. Chem. 284 (2009) 16990–16997, doi:10.1074/jbc.M109.003715.
File read: the article page of PubMed Central (PMC2719336, publisher version; `S073_Quaye2009_JBC_PMC.html`,
225,608 bytes, SHA-256 8d0c4201d9ca738daa2948a456824b89cccdf3e481f7f1fd952b4de434e496e0), obtained on 1 December 2026
from https://pmc.ncbi.nlm.nih.gov/articles/PMC2719336/, and PubMed Central's metadata record of the same article
(`S073_Quaye2009_JBC_PMC.xml`, 9,451 bytes, SHA-256 d4d8043f7dcdca6fa068e985ccba862af9005a470648d7a8c236610dd1aad736;
the publisher does not allow the full text in XML). Tables are text there; equations, schemes and figures are images
and were not read, with the one exception named below. The supporting information (Figs. S1–S3 and Tables S1–S3, one
Word file) was not in hand; nothing from it is entered.

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the quotations are shortened and the working directory is written
`<workdir>`; its values and decisions are as delivered.

## Comparison
- 4 isotope effects with 1,2-[2H4]choline (Table 2: D(kcat/Km) and Dkcat at 25 °C; Results: Dkred at 10 and 28 °C):
  value, error, error type, temperature, pH, quantity, method, kind, value_origin and heavy_other agree in every row.
- 1 temperature series (Table 3, column CHO-H99N): AH′/AD′ and ΔEa with their errors, the conversion to kcal/mol, the
  sign, the range 10–28 °C and the empty fields (number of temperatures, Ea of the light isotope) agree.
- Both readings left `pH` empty for the two steady-state values: footnote b of Table 2 marks them as pH-independent
  values (pH 6.5 to 10.5), while the caption of the table (pH 10) describes its other rows.
- Enzyme and step: same enzyme id, donor, acceptor and transfer.

## Differences and how they were settled
None in a value or a coded field. Spelling only:
1. Step id: `CHO_ARTGO_H99N_CHOL` (reading 1) and `CHO_ARTGO_H99N_CHOLINE` (reading 2). Reading 2's is used, because
   CHOL can be read as another compound.
2. `labelled_position`: "all four C–H" (reading 2) is used, as in M0751.
3. `as_printed` of the two Table 2 values: the number alone (reading 1), as in the other rows of the collection.

## Looked up by the curator (outside the two readings, rule 3)
- Equation 6, read from its image on the PubMed Central page: ln(KIE) = ln[AH/AD] − [Ea(D) − Ea(H)/RT]. As printed
  it has a minus sign before the bracket and RT inside it. Together with the two definitions in the text (see below)
  the source gives no consistent direction for ΔEa; both readings took the direction from the printed numbers.
- EC number, accession and structures (UniProt and RCSB, 1 December 2026): UniProt Q7X2H8 (CHOX_ARTGO, reviewed,
  EC 1.1.3.17) is the accession RCSB lists for 2JBV, the wild-type structure shown in Fig. 1 of the source. The PDB
  entries UniProt lists for Q7X2H8 are 2JBV and 4MJW (wild type), 3LJP (V464A) and 3NNE (S101A); none is H99N, so
  `pdb` stays empty. The organism code ARTGO in the ids, which reading 2 had marked as unchecked, is UniProt's.
- DOI, volume and pages agree between the PubMed Central record and Crossref.

## Not entered
- The wild-type columns of Tables 1–3 (data from refs. 12, 52 and 34 of the source; rule 1). The source attributes
  the wild-type isotope effects of Table 2 to Fan and Gadda, J. Am. Chem. Soc. 127 (2005) 2067–2074,
  doi:10.1021/ja044541q (ref. 52), and the wild-type activation parameters of Table 3 to Fan and Gadda, J. Am. Chem.
  Soc. 127 (2005) 17954–17961, doi:10.1021/ja0560377 (ref. 34); bibliographic data from Crossref, neither read yet. The wild-type column of Table 1
  (ref. 12) holds kinetic parameters, not isotope effects.
- Rate constants: kcat and kcat/Km are printed for 25 °C only, kred not at all (rule 4b).
- Activation parameters of the single isotopes (ΔH‡, −TΔS‡, ΔS‡, ΔG‡): no field; the two ΔH‡ stand in the notes of
  T0185.
- Fit constants in the legends of Figs. 2 and 3, and values that stand only in plots (rule 4).
- Supporting information. The article says that Table S2 holds the isotope effects at each pH and Table S3 the kred
  and Dkred values at each temperature from 10 to 28 °C; these would fall under rules 4a and 4b once the file is in
  hand.

## Noted inside the source
- Direction of ΔEa: the Data Analysis section names [Ea(D) − Ea(H)] for Eq. 6, the Results and the Discussion write
  ΔEa = (Ea)H − (Ea)D, and Eq. 6 is printed with a minus sign (above). Table 3 prints ΔEa 6 ± 1 with ΔH‡ 23 ± 1 (H) and
  29 ± 1 (D) kJ/mol, and the printed isotope effect falls from 9.17 at 10 °C to 8.05 at 28 °C. With +6 kJ/mol as heavy
  minus light, 0.9·exp(ΔEa/RT) gives 11.5 and 9.9; with −6 it gives 0.07 and 0.08.
- Table 3 prints −TΔS‡ as 44 ± 4 and 44 ± 3 kJ/mol and ΔS‡ as 0.15 ± 0.01 kJ K−1 mol−1 without a sign; the printed
  ΔG‡ (67 and 73) fit the positive −TΔS‡, so the ΔS‡ rows lack a minus sign. No entered value is affected.
- The legend of Fig. 4 cites Equations 5 and 6 for the stopped-flow traces and the fits against substrate
  concentration; the Data Analysis section and the Results give Equations 3 and 4.
- The legend of Fig. 3 gives the fitted constants y = 0.94 and y = 0.87. If the axis is log10 these are 8.7 and 7.4,
  against the printed 9.2 and 7.4.
- The text says 16 °C where the legend of Fig. 4 says 16.1 °C; the temperatures in the text, 10 and 28 °C included,
  may be nominal.
- Footnote e of Table 3 calls AH′/AD′ the ratio of the y-intercepts of the Eyring fits; the Results call it the isotope
  effect on the pre-exponential factors, and it is entered as that.

CHO belongs to the families set aside on 30 November 2026 as test material for analyses of the collection; that
designation is kept outside this repository and does not change any row.
