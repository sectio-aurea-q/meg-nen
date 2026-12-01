# S073 — second, blind reading (ai-2)

> Repository copy. Quotations from the source are shortened to a few words each and working directories are
> written `<workdir>` (`curation/README.md`); no value, coded field or decision of the reading was changed.

**Source.** Quaye O., Cowins S., Gadda G., "Contribution of Flavin Covalent Linkage with Histidine 99 to the
Reaction Catalyzed by Choline Oxidase", J. Biol. Chem. 284 (25), 16990–16997 (2009).
DOI `10.1074/jbc.M109.003715` (PMCID PMC2719336, PMID 19398559). DOI, volume, issue and pages are taken from
`src/S073_Quaye2009_JBC_PMC.xml`; the `citation_*` metadata of the HTML agree with them.

**What was read.** `src/S073_Quaye2009_JBC_PMC.html`, complete: abstract, introduction, Experimental
Procedures, Results, Tables 1–3 with captions and footnotes, the legends of Schemes 1–2 and Figures 1–5,
Discussion, footnotes, reference list, supplementary-material note. Text was extracted with Python and
BeautifulSoup, keeping `<sup>`/`<sub>` as marks. Every number entered was checked a second time against the
raw HTML markup of its table cell or sentence (`<td>` contents of Tables 2 and 3; the sentences in the
Abstract, in "Substrate Kinetic Isotope Effects" and in "Effect of Temperature on the Rate Constant for
Flavin Reduction").

**What could not be read.** Equations 1–6, Schemes 1–2 and Figures 1–5 are linked images and were not
opened (offline). This matters in four places: the form of Equation 6 (sign of the exponent), the form of
Equation 5 (what its y-intercept is), the y-axis of Figure 3 (linear or logarithmic), and Scheme 2 (which
hydrogen moves). The supplementary file (Figs. S1–S3, Tables S1–S3) was not in hand. No web access was
used and no number was taken from memory; the only item that rests on memory is the organism code ARTGO
proposed for the ids (judgement call 14). No directory other than `<workdir>` was opened; scripts and the extracted text were kept in a temporary directory outside it.

**Quotations.** Superscripts and subscripts are written on the line: D(kcat/Km) and Dkcat stand for the
article's superscript-D notation, 1,2-[2H4]choline for the superscript 2 and subscript 4, ΔH‡H for ΔH‡ with
subscript H, AH′/AD′ for A with subscripts H and D and a prime. The journal's small-capital "m" for molar
is written M (the HTML has "50 mm", "m−1s−1").

The existing tables hold no choline oxidase, no enzyme from Arthrobacter globiformis, no step with choline
as substrate and no row with this DOI.

## Rows written

| file | id | what | printed | entered |
|---|---|---|---|---|
| `reading2_enzymes.csv` | `CHO_ARTGO_H99N` | choline oxidase, Arthrobacter globiformis, variant H99N | — | EC, UniProt, PDB empty ("to be looked up") |
| `reading2_steps.csv` | `CHO_ARTGO_H99N_CHOLINE` | choline α-carbon → FAD N5, hydride | — | — |
| `reading2_measurements.csv` | `R2-M01` | D(kcat/Km), 1,2-[2H4]choline, 25 °C, pH-independent value | 9.2 ± 3.3 (Table 2, Abstract, Results) | 9.2, 3.3; 298.15 K; pH empty |
| | `R2-M02` | Dkcat, same | 7.4 ± 0.5 (Table 2, Abstract, Results) | 7.4, 0.5; 298.15 K; pH empty |
| | `R2-M03` | Dkred (stopped-flow), 28 °C, pH 9.0 | 8.05 ± 0.13 at 28 °C (Results) | 8.05, 0.13; 301.15 K |
| | `R2-M04` | Dkred (stopped-flow), 10 °C, pH 9.0 | 9.17 ± 0.12 at 10 °C (Results) | 9.17, 0.12; 283.15 K |
| `reading2_temperature.csv` | `R2-T01` | Dkred series, 10–28 °C, pH 9.0 | ΔEa 6 ± 1 kJ mol−1; AH′/AD′ 0.9 ± 0.1 (Table 3, column CHO-H99N) | dEa_kcal 1.434, dEa_error 0.2390; AH_AX 0.9 ± 0.1; 283.15–301.15 K |

Counts: 1 enzyme, 1 step, 4 single-temperature isotope effects, 1 temperature series, 0 rate constants
(no `reading2_rates.csv`).

Why these and no others: the article measured the H99N variant only; every wild-type number in Tables 1–3
carries a footnote "Data are from Ref. (…)" (rule 1). The four single values are the only isotope effects
the article prints as numbers together with a temperature (rule 11). Table 3 prints the isotope effects on
the activation parameters of kred. Rate constants are printed for one temperature only, or only in the
supplement (rule 4b not met).

All five isotope-effect rows: `kie_type` primary, `isotopes` H/D, `method` noncompetitive, `kind` observed,
`heavy_other` 3, `pressure_bar`/`cosolvent`/`heavy_solvent` empty, `extracted_by` ai-2, `checked_by` empty,
`status` single. The four single values in addition: `error_type` not_stated, `n_measurements` empty,
`value_origin` ratio. The series: `n_temperatures`, `Ea_light_kcal`, `T_break_K`, `branch` empty. The
`notes` of every row begin with "S073; blind second reading (ai-2), not yet compared with reading 1", which
is the case of `single` that applies (rule 2).

Conversions: 25 °C → 298.15 K, 28 °C → 301.15 K, 10 °C → 283.15 K; 6 kJ/mol ÷ 4.184 = 1.43403 → 1.434;
1 kJ/mol ÷ 4.184 = 0.239006 → 0.2390.

## Judgement calls

1. **pH of R2-M01 and R2-M02 left empty (not 10).** Table 2 caption: the parameters were determined with varied choline and oxygen in 50 mM sodium pyrophosphate, "pH 10, and 25 °C". But the two isotope-effect rows of Table 2 carry footnote b: "The pH-independent values are
   reported here." Results: a "pH-independent" D(kcat/Km) of 9.2 ± 3.3 for the pH range 6.5 to 10.5 (Fig. 3); Abstract: "average values" of 9.2 ± 3.3 and 7.4 ± 0.5. Enzyme Assays:
   isotope effects at atmospheric oxygen from pH 6.5 to 10.5 "at 0.5-pH unit intervals". The value is therefore not a value for pH 10 and not one measured with varied oxygen; pH is
   empty and the range stands in `conditions`. A reader following the table caption would enter pH 10.

2. **`kind` observed for all five rows.** The word "intrinsic" does not occur anywhere in the article
   (0 matches in the HTML). What the article says of the steady-state values: Abstract, the pH independence of both effects "is consistent with absence of" external commitments to catalysis and with C–H bond cleavage being rate-limiting for the reductive half-reaction and for turnover; Discussion, the hydride transfer step "is rate limiting", concluded from the large, pH-independent isotope effects; the unperturbed kinetic pKa is given as independent evidence for "the lack of commitments to catalysis"; and a counterfactual on C–H cleavage being "not fully rate limiting". These are statements about commitments and the rate-limiting step, partly hedged
   ("is consistent with"); none says that the measured value is, reflects or is realized as the intrinsic
   effect, and nothing is corrected for a commitment. Rule 5 therefore gives observed. Of kred the article
   says only that it was measured "to probe the hydride transfer reaction", and Table 3 footnote f, which defines KIE as the substrate isotope effect on "the cleavage of the CH and CD bonds". A
   reader who takes "lack of commitments" plus "rate limiting" as the assertion rule 5 asks for would code
   R2-M01/R2-M02 intrinsic.

3. **`kie_type` primary, `heavy_other` 3.** The heavy substrate is "1,2-[2H4]choline" (Materials:
   "1,2-[2H4]Choline bromide was from Isotech Inc."): four deuterium atoms on carbons 1 and 2. The hydride
   leaves "the α-carbon of choline alkoxide" (Discussion; Scheme 2 legend), so one of the four is the
   transferred one and three sit in non-transferred positions (one on the same carbon, two on the
   neighbouring carbon). The article treats the effect as primary (Table 3 footnote f, above) and does not
   discuss the other three. The text never says which carbon number is the α-carbon or how the four
   deuterium atoms are distributed; "all four C–H of C1 and C2" in `labelled_position` follows from the
   name of the compound, not from a drawn structure (Schemes are images).

4. **Direction of ΔEa: +6 kJ/mol entered as Ea(D) − Ea(H).** The article defines it both ways (see
   "Inconsistencies", item 1). Decisive: Table 3 prints ΔH‡H 23 ± 1 and ΔH‡D 29 ± 1 kJ mol−1 (29 − 23 = +6),
   the printed effect falls with rising temperature (9.17 ± 0.12 at 10 °C, 8.05 ± 0.13 at 28 °C), and the
   recomputation reproduces the printed effects only with the positive sign.

5. **One temperature row that combines ΔEa with the Eyring AH′/AD′.** Table 3 prints both in the CHO-H99N
   column. AH′/AD′ is from the Eyring fits (footnote e); ΔEa has no footnote, and the Data Analysis section
   describes an Arrhenius fit of the isotope effect (Equation 6) that yields "AH/AD" and "[Ea(D) − Ea(H)]".
   The Arrhenius AH/AD is not printed. SCHEMA.md puts Eyring and Arrhenius differences in the same fields,
   so one row is written. An alternative reading would write two rows (Eyring: AH′/AD′ with dEa empty,
   because no ΔΔH‡ is printed; Arrhenius: ΔEa with AH_AX empty).

6. **`Ea_light_kcal` left empty.** Table 3 prints ΔH‡H 23 ± 1 kJ mol−1 ("calculated by using the Eyring
   equation (Equation 5)", footnote c). That is an enthalpy of activation, not Ea; no Ea of either isotope
   is printed. ΔH‡H and ΔH‡D stand in `notes`. (The existing Eyring rows do the same.) A reader could enter
   23 ÷ 4.184 = 5.497 kcal/mol.

7. **AH′/AD′ 0.9 ± 0.1 entered as the ratio of the pre-exponential factors.** Results: a value "close to unity" for "the isotope effect on the pre-exponential factors" (AH′/AD′), calculated from the ratio of the y-intercepts of the Eyring plots. Footnote e: "AH′/AD′ is
   the ratio of the y-intercepts …". Data Analysis: the entropy of activation "is calculated from the y-intercept". Taken literally, a ratio of y-intercepts of Eyring plots is a ratio of logarithmic
   quantities; Equation 5 could not be opened to see its form. The value is entered under the name the
   article gives it. A check on the label is in "Inconsistencies", item 5.

8. **`n_temperatures` empty; range 283.15–301.15 K.** thermostatted from 10 to 28 °C "at ∼2 °C intervals" (Enzyme Assays); "from 10 to 28 °C" (Results, Fig. 5 legend). The article prints no number of
   temperatures. With an interval of exactly 2 °C the count would be (28 − 10)/2 + 1 = 10, but the interval
   is given as approximate ("∼2 °C"; 9 or 11 temperatures would fit it as well), so the count would be a
   derivation and the field is left empty. Some existing rows whose source states an exact interval
   ("every 5 °C from 5 to 40 °C") do carry the count; a reader following them would enter 10. The limits
   are taken as printed although they may be nominal: the Fig. 4 legend gives 16.1 °C where the text says
   16 °C.

9. **`error_type` not_stated, `n_measurements` empty.** No sentence defines the ± of any isotope effect, of
   ΔEa or of AH′/AD′. The Fig. 5 legend says, within the description of panel A (Eyring plot of kred):
   standard deviations of the measurements are "≤5% of the measured value" — a statement
   about the plotted kred values, not a definition of the ± printed with Dkred (0.13 of 8.05 is 1.6 %,
   0.12 of 9.17 is 1.3 %). Enzyme Assays: each substrate concentration was "assayed in triplicate", the three observed rates differing by less than 5 % — replicates per substrate concentration, not a number
   of experiments behind the isotope effect. For the steady-state values the Abstract says "average
   values"; neither the number of pH values nor the meaning of ± 3.3 and ± 0.5 is stated. A reader could
   code `sd` and `3` for R2-M03/R2-M04.

10. **`value_origin` ratio for the pH-independent averages (R2-M01, R2-M02).** The Abstract calls them
    "average values"; Table 2 and the Results call them "pH-independent" values; the Fig. 3 legend says the data were fit "to y = 0.94 in A" and "to y = 0.87 in B". The article does not say whether the printed
    number is the mean of the ratios at the single pH values, the constant of that fit, or a ratio of
    pH-independent limits. It is coded as the measured ratio (an average of measurements stays the measured
    value under rule 4); `combined` or `nd` are the alternatives.

11. **R2-M03 and R2-M04 entered as single values.** The Results give the Dkred values as ranging from 8.05 ± 0.13 "at 28 °C" to 9.17 ± 0.12 "at 10 °C" (Fig. 5). They
    are read as the measured ratios at the two ends of the series (the article says the kred and Dkred
    values at each temperature are in supplemental Table S3), hence `ratio`, not `fit_T`. They are the two
    ends of the series R2-T01 and not independent of it.

12. **Dkcat assigned to the choline step.** kcat is the turnover number of the whole reaction, which the
    article describes as two oxidations (a two-step oxidation of choline to glycine betaine with betaine aldehyde "as intermediate"). The article says that C–H bond cleavage is rate-limiting for "the overall enzyme turnover" without
    naming the oxidation step. All rows are entered under the one step choline α-carbon → FAD N5.
    `quantity` is `kcat` and `kcat/KM` as the article labels them, although both were measured at
    atmospheric oxygen only (apparent values; "at least 90% saturation" with oxygen).

13. **Conditions of R2-M01/R2-M02.** Buffer "50 mM sodium pyrophosphate" is taken from the statement that all assays for the pH profiles were run "in 50 mM sodium pyrophosphate" (the sentence stands between
    the pH profiles of the kinetic parameters and the isotope-effect measurements) and from the Table 2
    caption. `cosolvent` is empty: 10 % glycerol is stated for the purification solutions only.

14. **Ids and names.** `CHO_ARTGO_H99N`: "CHO" is the article's abbreviation (CHO-H99N, CHO-WT; the article
    never uses "CHO" alone, and UniProt's own protein mnemonic was not looked up). ARTGO is what I believe
    to be UniProt's organism code for Arthrobacter globiformis; I could not check it here and it is to be
    confirmed (the plain pattern, three letters of the genus and two of the species, would give ARTGL).
    `name` is "choline oxidase (CHO)". Step id `CHO_ARTGO_H99N_CHOLINE`. `donor` "choline α-carbon (as the
    alkoxide)",
    `acceptor` "FAD N5", `transfer` hydride, as the article words them (a hydride moves from "the α-carbon of choline alkoxide" to N(5) of the FAD).

15. **DOI spelling.** Entered as the XML gives it (`10.1074/jbc.M109.003715`); most older rows of the
    collection hold JBC DOIs in lower case.

16. **`location`.** The HTML has no page numbers; locations are the table with row and column, or the
    section heading of the running text.

## Not entered

- **Wild-type isotope effects, Table 2, column CHO-WT:** D(kcat/Km) 10.7 ± 2.6, Dkcat 7.3 ± 1.0 —
  footnote a "Data are from Ref. (52)" (rule 1).
- **Wild-type column of Table 3 (on kcat/Km):** ΔH‡H 18 ± 2, ΔH‡D 18 ± 5, −TΔS‡H 24 ± 2, −TΔS‡D 30 ± 5,
  ΔS‡H 0.08 ± 0.01, ΔS‡D 0.10 ± 0.02, ΔG‡H 42 ± 3, ΔG‡D 48 ± 7, ΔEa 0.4 ± 4.2, AH′/AD′ 14 ± 3,
  "T-independent" — footnote b "Data are from Ref. (34)" (rule 1).
- **Wild-type kinetic parameters** of Table 1 (Ref. 12) and Table 2 (Ref. 52), and 86,400 M−1 s−1 in the
  text (Ref. 34) (rule 1; not isotope effects).
- **Rate constants of CHO-H99N (rule 4b not met: one temperature only).** Table 2 (pH 10, 25 °C): kcat
  1.86 ± 0.01 s−1, kcat/Km 22,360 ± 780 M−1 s−1, kcat/KO2 123,730 ± 4,400 M−1 s−1. Table 1 (pH 7, 25 °C,
  atmospheric oxygen): app kcat 1.03 s−1, app(kcat/Km) 790 M−1 s−1. Both tables are at 25 °C; no rate
  constant is printed for a second temperature, and none for the deuterated substrate. No kred value is
  printed in the article (only a "∼45-fold decrease" of kred with choline at 25 °C relative to the wild type).
- **Activation parameters of the single isotopes, Table 3, column CHO-H99N:** ΔH‡H 23 ± 1, ΔH‡D 29 ± 1,
  −TΔS‡H 44 ± 4, −TΔS‡D 44 ± 3 kJ mol−1; ΔS‡H 0.15 ± 0.01, ΔS‡D 0.15 ± 0.01 kJ K−1 mol−1; ΔG‡H 67 ± 4,
  ΔG‡D 73 ± 3 kJ mol−1 — not isotope effects; the two ΔH‡ are quoted in the notes of R2-T01; no difference
  was formed from them (rule 4). "KIE: T-dependent" is not a number.
- **Fit constants in figure legends:** Fig. 3, fits "to y = 0.94 in A" and "to y = 0.87 in B"; Fig. 2, kcat/Koxygen "fit to y = 4.9". These are not printed as isotope effects (0.94 and
  0.87 cannot be the effects themselves); taking an antilogarithm would be a derivation, and the scale of
  the figure could not be seen. Quoted in the notes of R2-M01/R2-M02.
- **Values that stand only in plots:** isotope effects at the single pH values (Fig. 3), kobs against
  substrate concentration at 16.1 °C (Fig. 4B), kred and Dkred at the single temperatures (Fig. 5)
  (rule 4).
- **Supporting information, not in hand (rule 4a needs the file).** What the article says it contains:
  Fig. S1, UV-visible spectrum of CHO-H99N (maxima at 390 and 450 nm); Table S1, pH profiles of the
  steady-state kinetic parameters with varied choline and oxygen (source of the pKa values 8.2 ± 0.1 and
  7.1 ± 0.1, of the average kcat/KO 82,500 ± 32,000 M−1 s−1 for pH 7–11 and of the average KO 24 µM);
  Fig. S2, pH dependence of kcat/Km and kcat with choline and with 1,2-[2H4]choline (pKa 8.4 ± 0.1 and
  ≤ 7.0); **Table S2**, the pH dependence of the isotope effects of CHO-H99N;
  Fig. S3, kobs against substrate concentration at "all other temperatures" than 16 °C; **Table S3**, the kred and Dkred values from 10 to 28 °C. Tables S2 and S3 would give the
  isotope effect at each pH and at each temperature, and S3 the rate constants of both isotopes at each
  temperature (rule 4b). PMC lists the file as `M109.003715_jbc.M109.003715-1.doc` (407.5 KB).
- **Other printed numbers without a field:** Km, KO2, specific activity, pKa values, ε450 13.9 mM−1 cm−1,
  "about 9-fold slower" (Discussion, a restatement of D(kcat/Km)).

## Inconsistencies inside the source

1. **Direction of ΔEa (affects R2-T01).**
   - Data Analysis: for the Arrhenius equation of the isotope effect (Equation 6) it names AH/AD as the isotope effect on the pre-exponential factors and "[Ea(D) − Ea(H)]" as the isotope effect on the energy of activation.
   - Results: a large, finite isotope effect on the energy of activation, written "(ΔEa = (Ea)H − (Ea)D)" (Table 3).
   - Discussion: the same expression, "(ΔEa = (Ea)H − (Ea)D)", for negligible isotope effects on the energies of activation.
   - Table 3, CHO-H99N: ΔEa 6 ± 1 kJ mol−1 (no sign, no footnote); ΔH‡H 23 ± 1, ΔH‡D 29 ± 1 kJ mol−1.
   - Arithmetic: ΔH‡D − ΔH‡H = 29 − 23 = +6; (Ea)H − (Ea)D as the Results define ΔEa would be −6.
   - Printed effects: 9.17 ± 0.12 at 10 °C, 8.05 ± 0.13 at 28 °C (falling with temperature, which needs
     Ea(D) > Ea(H)).
   - Recomputation, KIE = (AH/AD)·exp(ΔEa/RT), R = 8.3145 J K−1 mol−1, AH/AD = 0.9:
     with +6 kJ/mol: 10 °C, 6000/(8.3145 × 283.15) = 2.549, e^2.549 = 12.79, × 0.9 = 11.5 (printed 9.17,
     ratio 1.26); 28 °C, 6000/(8.3145 × 301.15) = 2.396, e^2.396 = 10.98, × 0.9 = 9.88 (printed 8.05,
     ratio 1.23). With −6 kJ/mol: 0.070 and 0.082 (off by factors of 130 and 98). With the positive sign
     the series R2-T01 reproduces R2-M04 and R2-M03 inside the factor of three that `tools/validate.py`
     asks for (CURATION.md, last paragraph); with the negative sign it does not.
   - Two-point estimate from the two printed effects: ln(9.17/8.05) = 0.1303; 1/283.15 − 1/301.15 =
     2.111 × 10−4 K−1; Ea(D) − Ea(H) = 8.3145 × 0.1303 / 2.111 × 10−4 = 5.13 kJ/mol; AH/AD = 9.17 /
     exp(5131/(8.3145 × 283.15)) = 1.04. With AH/AD = 0.9 the printed effects need 5.46 (10 °C) and
     5.49 kJ/mol (28 °C); with 6 kJ/mol they need AH/AD = 0.72 and 0.73. All within the printed ± 1 and
     ± 0.1.
   - Decision: the printed 6 ± 1 is Ea(D) − Ea(H) = +6 kJ/mol. The expression in the Results and the
     Discussion has H and D the other way round than the Data Analysis section, the table and the data.

2. **Signs of the entropies in Table 3 (no entered value affected).** Rows "−TΔS‡H" and "−TΔS‡D" print
   44 ± 4 and 44 ± 3 kJ mol−1; rows "ΔS‡H" and "ΔS‡D" print 0.15 ± 0.01 kJ K−1 mol−1, without a sign.
   298.15 × 0.15 = 44.7, so a positive ΔS‡ of 0.15 gives −TΔS‡ = −44.7, not +44. The printed ΔG‡ fit the
   positive −TΔS‡: 23 + 44 = 67 (printed 67 ± 4), 29 + 44 = 73 (printed 73 ± 3). The ΔS‡ rows therefore
   lack a minus sign (the same holds for the CHO-WT column: 18 + 24 = 42, 18 + 30 = 48; 298.15 × 0.08 =
   23.9, 298.15 × 0.10 = 29.8). Footnote d ("Data for 25 °C") is attached to the ΔS‡ and ΔG‡ rows and not
   to the −TΔS‡ rows, which are the ones that depend on temperature.
   Related check: ΔG‡D − ΔG‡H = 73 − 67 = 6 kJ/mol, equal to ΔH‡D − ΔH‡H because −TΔS‡ is 44 for both;
   exp(6000/(8.3145 × 298.15)) = 11.3 at 25 °C, against printed effects of 8.05–9.17 between 28 and 10 °C
   (a difference of 5.2 kJ/mol gives 8.1); compatible with values rounded to whole kJ/mol.

3. **Equation numbers in the Fig. 4 legend.** Legend: panel A (stopped-flow traces) "fit to Equation 5", panel B (rates of flavin reduction against substrate concentration) "fit to Equation 6". Data Analysis: stopped-flow traces "were fit to Equation 3" (a single exponential) and the observed rates to "Equation 4"; Equation 5 is Eyring's equation and Equation 6 the Arrhenius equation for the
   isotope effect. Results: the observed rates of flavin reduction "were fit to Equation 4". The legend's
   numbers are two too high. The Fig. 5 legend (Equations 5 and 6) and Table 3 footnotes c and e
   (Equation 5) agree with the Data Analysis section.

4. **Table 2 caption against its isotope-effect rows.** The caption gives pH 10 and varied choline and
   oxygen for the table; footnote b marks the two isotope-effect rows as "pH-independent values", and the
   Enzyme Assays and Results sections say these were measured at atmospheric oxygen from pH 6.5 to 10.5
   (see judgement call 1).

5. **"Ratio of the y-intercepts" (Table 3 footnote e) against "isotope effect on the pre-exponential
   factors" (Results).** The y-intercept of the Eyring plot is the quantity from which "the entropy of
   activation is calculated" (Data Analysis), i.e. a logarithmic quantity. Check of the row label with the
   CHO-WT column of the same row (values attributed to Ref. 34, not entered): 14 ± 3 agrees with
   exp[(ΔS‡H − ΔS‡D)/R] for entropies of −0.08 and −0.10 kJ K−1 mol−1, exp(20/8.3145) = 11.1 (3.3 to 36.9
   over the rounding of the two entropies), and not with a ratio of logarithmic intercepts,
   (23.76 − 9.62)/(23.76 − 12.03) = 1.21 (ln(kB/h) = 23.76). For CHO-H99N the two entropies are printed
   equal (0.15), so exp(0) = 1.0 against the printed 0.9 ± 0.1; that column alone cannot tell the two
   readings apart. The row is read as the ratio of the pre-exponential factors.

6. **Fit constants of the Fig. 3 legend against the printed pH-independent values.** "y = 0.94 in A"
   (D(kcat/Km)) and "y = 0.87 in B" (Dkcat). If the ordinate is log10 of the isotope effect (not
   verifiable, the figure is an image): 10^0.94 = 8.71 (8.61–8.81 for 0.935–0.945) against the printed
   9.2 (log10 9.2 = 0.964); 10^0.87 = 7.41 against the printed 7.4 (log10 7.4 = 0.869). The second agrees,
   the first does not at the printed precision. The Abstract calls 9.2 ± 3.3 an "average" value; a mean of
   the values and a constant fitted to their logarithms need not coincide. The entered value is the one
   printed three times (Abstract, Table 2, Results). For comparison, the Fig. 2 legend's "y = 4.9" for
   kcat/Koxygen gives 10^4.9 = 79,400 against "82,500 ± 32,000" in the text (log10 82,500 = 4.92).

7. **Temperature of Fig. 4.** Text: "the traces at 16 °C", "the data at 16 °C". Legend: "at 16.1 °C and
   pH 9.0" (in the PMC markup the bold title ends after "16." and "1 °C" follows, so the extracted text
   reads "16. 1 °C"). The temperatures in the running text, including 10 and 28 °C, may be nominal.

8. **pH of the stopped-flow work** is "pH 9" in Enzyme Assays and Results and "pH 9.0" in the Fig. 4
   legend and Table 3 footnote a (no contradiction; entered as 9.0).

9. **Outside the entered values.** (a) The wild-type kcat/KO2 86,400 M−1 s−1 is attributed to Ref. 34 in
   the text ("previously reported for the wild-type enzyme (34)") and to Ref. 52 in Table 2 (footnote a).
   (b) kcat/Koxygen of CHO-H99N is 123,730 ± 4,400 M−1 s−1 in Table 2 (pH 10), "82,500 ± 32,000" as the
   pH-independent average for pH 7–11 in the text, and "∼85,000" in the Discussion. (c) Enzyme Assays name 50 mM sodium phosphate or sodium pyrophosphate; the Table 1 caption names "50 mM potassium
   phosphate, pH 7". (d) In the Abstract of both the HTML and the XML the "(3)" of "8α-N(3)-histidyl" is
   marked up as a link to reference 3 (a markup artefact).

Consistent where checked: 9.2 ± 3.3 and 7.4 ± 0.5 are identical in the Abstract, Table 2 and the Results;
the "10-fold" and "30-fold" decreases of the Abstract match Table 2 (237,000/22,360 = 10.6; 60/1.86 = 32.3);
kcat/Km and kcat/KO2 of Table 2 match kcat/Km and kcat/KO2 formed from its kcat, Km and KO2 (1.86/0.08 mM =
23,250; 1.86/0.015 mM = 124,000); "at least 90% saturated" matches 250/(250 + 24) = 0.91.

## Not stated in the source

- EC number, UniProt or GenBank accession, strain of Arthrobacter globiformis. No structure of the H99N
  variant (the only PDB code is 2jbv, wild type, Fig. 1 legend).
- What any ± is (standard deviation, standard error, error of a fit) for the isotope effects, for ΔEa and
  for AH′/AD′; the number of experiments behind any isotope effect.
- The number of pH values behind the pH-independent isotope effects, the isotope effect at any single pH,
  and how the pH-independent value was formed (mean, fitted constant, ratio of limits).
- The number of temperatures and the exact temperatures of the series (only "from 10 to 28 °C at ∼2 °C
  intervals"); the isotope effect on kred at any temperature other than 10 and 28 °C, including 25 °C.
- Any kred value (main text); Ea of either isotope; the Arrhenius AH/AD of Equation 6; how ΔEa of Table 3
  was obtained (Arrhenius fit of the isotope effect, or difference of the two ΔH‡).
- Isotopic enrichment of the 1,2-[2H4]choline bromide, and any correction for it; where exactly the four
  deuterium atoms sit beyond the name of the compound; which carbon number is the α-carbon; which of its
  two hydrogens is transferred; any estimate of the contribution of the three non-transferred deuterium
  atoms.
- Whether the measured isotope effects are intrinsic (the word is not used).
- Whether glycerol was present in the kinetic assays (10 % glycerol is stated for purification only).
- The oxygen concentration of the steady-state isotope-effect assays other than "atmospheric" ("i.e.
  250 μM"); kcat and kcat/Km of the deuterated substrate.
