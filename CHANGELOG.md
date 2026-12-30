# Changelog

What changed in MEG-NEN, newest first. Times are Central European Time. Every second reading, comparison and
decision is kept in `curation/`.

## 2026-12-30 20:15
- New source S087 (Leadlay, Albery, Knowles 1976, Biochemistry 15, 5617–5620, doi:10.1021/bi00670a029): triosephosphate
  isomerase with dihydroxyacetone phosphate and D-glyceraldehyde 3-phosphate, 30 °C, pH 7.5. 1 enzyme and 2 steps added;
  4 isotope effects from Table I (M0861–M0864): on kcat 3.0 ± 0.5 and on kcat/KM 2.9 ± 0.25 with
  [1(R)-2H]dihydroxyacetone phosphate, on kcat 1.01 ± 0.25 and on kcat/KM 1.15 ± 0.14 with D-[2-2H]glyceraldehyde
  3-phosphate. Two readings, the second blind; one digit left open on the first photograph was settled by both readers
  on a close-up. The organism of the enzyme is not printed on the pages and is left empty. Read from a paper copy
  (interlibrary loan). Record: `curation/2026-12-30_S087/`.
- Source S086 (Canellas and Cleland 1991, Biochemistry 30, 8871–8876, glyceraldehyde-3-phosphate dehydrogenase) was read
  twice, the second reading blind, and yields no row: the source states no temperature for its kinetic isotope effects
  (rule 11). It is not listed among the sources; the readings are kept by the author.
- SOURCE_INCONSISTENCIES.md: two items of S087 added.
- README "At a glance" updated: the collection holds 153 enzyme entries, 194 steps, 864 isotope effects, 222 temperature
  series, 465 rate constants and 83 primary sources.

## 2026-12-30 17:30
- New source S084 (Malaisse et al. 1990, Mol. Cell. Biochem. 93, 153–165, doi:10.1007/BF00226187): phosphoglucoisomerase
  of yeast with D-glucose 6-phosphate. 1 enzyme and 1 step added; 1 isotope effect (M0860), the first row entered under
  rule 17: the source prints the maximal velocity with D-[2-2H]glucose 6-phosphate as 38 % of that with the unlabelled
  ester (37 °C, pH 7.8), entered as `printed_ratio` 0.38 and `value` 2.632, without an error. Both readings, the second
  blind, had found the printed ratio and entered no row before the rule existed; the author compared the printed
  numbers with the pages. The tritium data and the transfer percentages of the paper are not entered. Read from a paper
  copy (interlibrary loan). Record: `curation/2026-12-30_S084/`; the row is listed in `curation/2026-12-30_rule17/`.
- SOURCE_INCONSISTENCIES.md: two items of S084 added.
- README "At a glance" updated: the collection holds 152 enzyme entries, 192 steps, 860 isotope effects (one of them
  under rule 17), 222 temperature series, 465 rate constants and 82 primary sources.

## 2026-12-30 13:30
- New rule 17 in CURATION.md (printed heavy-over-light ratios): an isotope effect that a source prints only as the
  rate with the heavy isotope relative to that with the light one is entered as its reciprocal, to four significant
  figures, with the printed ratio kept in `as_printed` and in the new column `printed_ratio` of `measurements.csv`
  (empty in all 859 existing rows). Rule 4 and SCHEMA.md name the exception; `tools/validate.py` checks the
  reciprocal, `tools/summary.py` counts such rows. The rule was written on the occasion of a source whose value was
  known, which the rule text says; the draft, a summary of two reviews, the adopted text and a keyword search of the
  earlier records are in `curation/2026-12-30_rule17/`. No row has been entered under the rule.

## 2026-12-30 12:15
- New source S085 (Nickbarg and Knowles 1988, Biochemistry 27, 5939–5947, doi:10.1021/bi00416a018): triosephosphate
  isomerase of bakers' yeast expressed in Escherichia coli, wild type. 1 enzyme and 2 steps added (one per direction);
  2 isotope effects (M0858, M0859: kcatH/kcatD 3.4 ± 0.1 with [1(R)-2H]dihydroxyacetone phosphate and 1.6 ± 0.1 with
  [2-2H]glyceraldehyde 3-phosphate, 30 °C, pH 7.5), from two readings, the second blind, equal in every value. The
  tritium partition data and the composite parameters of the paper are not entered. Read from a paper copy
  (interlibrary loan). Record: `curation/2026-12-30_S085/`.
- SOURCE_INCONSISTENCIES.md: three items of S085 added.
- README "At a glance" updated: the collection holds 151 enzyme entries, 191 steps, 859 isotope effects, 222
  temperature series, 465 rate constants and 81 primary sources.

## 2026-12-20 20:00
- New source S083 (Lans et al. 2010, J. Phys. Chem. B 114, 3368–3379, doi:10.1021/jp912034m): ferredoxin-NADP+
  reductase of Anabaena, variant Tyr303Ser, reduction by NADPH and NADPD in the stopped flow. 1 enzyme and 1 step
  added; 1 isotope effect (M0857: observed H/D effect at 279 K, printed "∼10") and 1 temperature series (T0222,
  278.35–290.35 K: AH/AD 12.51, Ea(H) 10.73 and Ea(D) 10.68 kcal/mol, no errors printed), from two readings, the
  second blind, equal in every value. The calculated rate constants and isotope effects of the paper are not
  entered. Read from a paper copy (interlibrary loan). Record: `curation/2026-12-20_S083/`.
- SOURCE_INCONSISTENCIES.md: two items of S083 added.
- CURATION.md: the counts in rules 10 and 11 now refer to 222 series. README "At a glance" updated: the collection
  holds 150 enzyme entries, 189 steps, 857 isotope effects, 222 temperature series, 465 rate constants and 80
  primary sources.

## 2026-12-20 19:00
- New source S082 (Sánchez-Azqueta et al. 2014, Biochim. Biophys. Acta 1837, 1730–1738,
  doi:10.1016/j.bbabio.2014.06.003): ferredoxin-NADP+ reductases of the plastidic type (pea, wild type and the
  variants L268V, C266A and C266A/L268A) and of the bacterial type (Xanthomonas axonopodis pv. citri, Escherichia
  coli), reduction by NADPH and NADPD in the stopped flow. 6 enzymes and 6 steps added; 6 isotope effects
  (M0851–M0856: observed H/D effects at 5.3 °C, pH 8.0, Table 2), 6 temperature series (T0216–T0221, 5.3–17.3 °C:
  AH/AD from 0.04 ± 0.01 for the pea enzyme to 150 ± 47 for the E. coli enzyme, with EaD − EaH and EaH) and 2 rate
  constants (R0464, R0465: limiting kHT of the Xanthomonas enzyme at 6 and 25 °C), from two readings, the second
  blind, equal in every value. The row of the Anabaena enzyme, which the source attributes to earlier work, and the
  two variants without measurable reduction by NADPD were not entered. Read from a paper copy (interlibrary loan).
  Record: `curation/2026-12-20_S082/`.
- SOURCE_INCONSISTENCIES.md: four items of S082 added.
- CURATION.md: the counts in rules 10 and 11 now refer to 221 series. README "At a glance" updated: the collection
  holds 149 enzyme entries, 188 steps, 856 isotope effects, 221 temperature series, 465 rate constants and 79
  primary sources.

## 2026-12-15 10:45
- README: new sections "At a glance" (what the collection contains, state of 14 December 2026) and "How to use"
  (download, how the tables fit together, a Python example with its output, what to look at before comparing
  numbers, how to check a number, how to report an error); the status line now says that the data are usable
  and that there is no numbered release yet.
- New `tools/summary.py` (prints the current figures; standard library only) and `examples/quickstart.py`
  (loads the tables and answers two example questions; needs pandas). No row changed.

## 2026-12-14 18:30
- New file `SOURCE_INCONSISTENCIES.md`: the inconsistencies inside the primary sources (and a few between sources)
  that were found in the two readings and the recomputations, gathered from the curation records up to S081, each
  with where it stands, the check, how the collection handles it and the record. No row changed.

## 2026-12-14 17:30
- New source S081 (Grant and Klinman 1989, Biochemistry 28, 6597–6605, doi:10.1021/bi00442a010): bovine serum amine
  oxidase, wild type, with benzylamine. 1 enzyme and 1 step added; 16 isotope effects (M0835–M0850: competitive
  primary and secondary H/T and D/T effects on V/K at 25 °C, pH 8.5, Tables I and II; stopped-flow H/D effects at
  0–45 °C and the steady-state H/D effects the source calculates from the tritium effects, Table IV) and 4
  temperature series (T0212–T0215, Table III, 0–45 °C: primary AH/AT 0.12 ± 0.04 and AD/AT 0.51 ± 0.10, secondary
  AH/AT 0.81 ± 0.05 and AD/AT 1.02 ± 0.06), from two readings, the second blind, equal in every value. One series of
  the first reading (the H/D difference in Ea, which the source prints as 10.6 and as 9.7 kJ/mol) was not entered.
  Read from a paper copy (interlibrary loan). Record: `curation/2026-12-14_S081/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 215 series. The collection holds 850 isotope effects,
  215 temperature series and 463 rate constants.

## 2026-12-14 16:30
- New source S080 (Jonsson, Edmondson and Klinman 1994, Biochemistry 33, 14871–14878, doi:10.1021/bi00253a026):
  monoamine oxidase B from bovine liver, wild type, with p-methoxybenzylamine. 1 enzyme and 1 step added; 46 isotope
  effects (M0789–M0834: competitive primary and secondary H/T and D/T effects on kcat/KM at pH 7.5, 2–43 °C, Table 1,
  and at pH 6.1, 10–43 °C, Table 3; noncompetitive H/D effects on Vapp and Vmax/KM at pH 6.0, 7.5 and 9.0, Table 2)
  and 5 temperature series at pH 6.1 (T0207–T0211: primary AH/AT 0.13 ± 0.03 and AD/AT 0.52 ± 0.05, secondary
  AH/AT 0.77 ± 0.15 and AD/AT 0.92 ± 0.04, and the H/D difference in Ea that the source calculates from them), from
  two readings, the second blind, equal in every value. Four differences (enzyme id, wording of the acceptor, notation
  of the oxygen concentration, heavy_other of T0211) were settled. Read from a paper copy (interlibrary loan).
  Record: `curation/2026-12-14_S080/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 211 series. The collection holds 834 isotope effects,
  211 temperature series and 463 rate constants.

## 2026-12-10 15:00
- CURATION.md: new rule 16 (scope). The collection holds measurements on enzyme-catalysed hydrogen-transfer steps
  and nothing else; data of another kind are kept in their own repository, which cites a fixed version of MEG-NEN.
- tools/validate.py: rejects any file in `data/` other than the five tables and `LICENSE.md` (rule 16). No row changed.

## 2026-12-10 12:40
- New source S079 (Francisco, Knapp, Blackburn and Klinman 2002, J. Am. Chem. Soc. 124, 8194–8195,
  doi:10.1021/ja025758s): peptidylglycine α-hydroxylating monooxygenase (PHM), wild type, with hippuric acid. 1 enzyme
  and 1 step added; intrinsic competitive H/D isotope effects on kcat/KM at 37 and 15 °C and observed noncompetitive
  isotope effects on kcat at the same temperatures (M0785–M0788), one intrinsic temperature series (T0206: 5–45 °C,
  AH/AD 5.9 ± 3.2) and two rate constants (R0462, R0463), from two readings, the second blind, equal in every value.
  Two values of reading 2 were not entered: calculated estimates of the chemical step, and an organism and UniProt
  entry that the paper does not print (rule 6). Read from a paper copy (interlibrary loan). Record:
  `curation/2026-12-09_S079/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 206 series. The collection holds 788 isotope effects,
  206 temperature series and 463 rate constants.

## 2026-12-08 21:00
- New source S078 (Kohen, Jonsson and Klinman 1997, Biochemistry 36, 2603–2611, doi:10.1021/bi962492r): glucose oxidase
  from Aspergillus niger, three glycoforms (136 kDa deglycosylated, 155 kDa wild type, 205 kDa recombinant), with
  2-deoxyglucose. 2 enzymes and 2 steps added (the wild type is GOX_ASPNG_WT of S075); 7 temperature series of
  competitive H/T and D/T isotope effects on kcat/KM (T0199–T0205: prefactor ratios from Table 2, 0–45 °C, and one
  low-temperature fit), from two readings, the second blind, equal in every value. One difference (branch fields of
  T0205) was settled. Read from a paper copy (interlibrary loan). Record: `curation/2026-12-08_S078/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 205 series (T0205 has no stated range). The collection
  holds 784 isotope effects, 205 temperature series and 461 rate constants.

## 2026-12-08 20:30
- New source S077 (Whittaker, Ballou and Whittaker 1998, Biochemistry 37, 8426–8436, doi:10.1021/bi980328t): galactose
  oxidase from Dactylium dendroides, wild type, with 1-O-methyl-α-D-galactopyranoside. 1 enzyme, 1 step, 6 isotope
  effects at 4 °C (M0779–M0784: anaerobic reduction in H2O and D2O, the solvent effect, steady-state oxygen uptake,
  enzyme-monitored turnover in D2O and H2O) and 1 temperature series (T0198, 4–45 °C), from two readings, the second
  blind. The readings agreed on every value both entered; of the values only the second reading entered, two were
  added and five left out (second estimates from fits, the oxygen half-reaction that the source cannot assign, an
  approximate value), each with the reason. Read from a paper copy (interlibrary loan). Record:
  `curation/2026-12-08_S077/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 198 series. The collection holds 784 isotope effects,
  198 temperature series and 461 rate constants.

## 2026-12-07 21:10
- New rule 15 (CURATION.md, SCHEMA.md): the field `oxygen` in `measurements.csv`, `temperature.csv` and `rates.csv`, and
  `tools/validate.py` matches series with values, and rate constants with isotope effects, on it. First coding of the
  151 rows that mention oxygen by two coders blind to each other, 147 agreeing, four settled as `nd`. The sign check
  now compares 174 pairs (before 181), the rate check 210 (before 211). Record: `curation/2026-12-07_rule15_oxygen/`.
- New source S076 (Fan and Gadda 2005, J. Am. Chem. Soc. 127, 17954–17961, doi:10.1021/ja0560377): choline oxidase from
  Arthrobacter globiformis, wild type, with choline. 1 enzyme, 1 step, 12 isotope effects at 0.07–0.97 mM oxygen
  (M0767–M0778) and 2 temperature series at saturating oxygen (T0196, T0197), from two readings, the second blind,
  equal in every value. The data from ref. 29 of the source are not entered. Read from a paper copy (interlibrary
  loan). Record: `curation/2026-12-07_S076/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 197 series. The collection holds 778 isotope effects,
  197 temperature series and 461 rate constants.

## 2026-12-07 20:25
- New source S075 (Seymour and Klinman 2002, Biochemistry 41, 8747–8758, doi:10.1021/bi020054g): glucose oxidase from
  Aspergillus niger, the wild type and the surface variants Rec320, Degly320, PEG-350 and PEG-5000, with
  2-deoxyglucose. 5 enzymes, 5 steps, 5 competitive D/T isotope effects at 33 °C (M0762–M0766) and 9 temperature series
  of AD/AT (T0187–T0195), from two readings, the second blind, equal in every value. Two differences were settled: the
  origin of the 33 °C values is `nd`, and the series carry no pH. The rows of earlier studies in Table 2 are not
  entered. Read from a paper copy (interlibrary loan). Record: `curation/2026-12-07_S075/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 195 series. The collection holds 766 isotope effects,
  195 temperature series and 461 rate constants.

## 2026-12-07 19:55
- New source S074 (Chowdhury and Banerjee 2000, J. Am. Chem. Soc. 122, 5417–5418, doi:10.1021/ja994302g):
  methylmalonyl-CoA mutase from Propionibacterium shermanii with [CD3]-methylmalonyl-CoA, the Co–C bond homolysis
  coupled to hydrogen atom abstraction. 1 enzyme, 1 step, 6 isotope effects (M0756–M0761), 1 temperature series (T0186)
  and 6 rate constants of the deuterated substrate (R0456–R0461), from two readings, the second blind, equal in every
  value. One difference was settled: the ΔΔH‡ printed in the text (5.9 kcal/mol) contradicts the fitted Ea difference
  and is not entered as a series. The k+2H column reprints earlier data (ref. 6a of the source) and is not entered as
  rate constants. Read from a paper copy (interlibrary loan). Record: `curation/2026-12-07_S074/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 186 series. The collection holds 761 isotope effects,
  186 temperature series and 461 rate constants.

## 2026-12-01 20:31
- New source S073 (Quaye et al. 2009, J. Biol. Chem. 284, 16990–16997, doi:10.1074/jbc.M109.003715): choline oxidase
  from Arthrobacter globiformis, variant H99N, in which the FAD is not covalently bound, with choline. 1 enzyme, 1 step,
  4 isotope effects (M0752–M0755) and 1 temperature series (T0185), from two readings, the second blind, equal in every
  value and coded field. The source gives the direction of ΔEa in contradictory ways; it is entered as heavy minus
  light, which the printed ΔH‡ and the printed isotope effects require. The two steady-state values are pH-independent
  values (pH 6.5 to 10.5) and carry no pH. The wild-type columns of the source are data from earlier papers and are not
  entered. The supporting information was not in hand. Record: `curation/2026-12-01_S073/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 185 series. Rule 11 gave 50 series without a stated range;
  counted from `data/temperature.csv` there are 48. The count had not followed the entry of 19 November 2026 (19:17),
  which gave T0133 and T0134 their fitted range. The collection holds 755 isotope effects, 185 temperature series and
  455 rate constants.

## 2026-12-01 03:00
- New source S072 (Basran et al. 2001, J. Biol. Chem. 276, 6234–6242, doi:10.1074/jbc.M008141200): aromatic amine
  dehydrogenase from Alcaligenes faecalis with dopamine, benzylamine and tryptamine, and methylamine dehydrogenase with
  ethanolamine. 1 enzyme, 4 steps, 4 isotope effects (M0748–M0751) and 3 temperature series (T0182–T0184), from two
  readings, the second blind, equal in every value. One difference was settled: for benzylamine and ethanolamine the
  source prints two ΔH‡ but no difference, so `dEa_kcal` stays empty, as for T0169. The tryptamine value is held at
  `single` until a person has checked the position of its label. The methylamine column of the source reprints S004 and
  is not entered. Record: `curation/2026-12-01_S072/`.
- README: section "Related work" (L. Dong, kie-identifiability).
- CURATION.md: the counts in rules 10 and 11 now refer to 184 series. The collection holds 751 isotope effects,
  184 temperature series and 455 rate constants.

## 2026-11-30 17:10
- New source S071 (Carro et al. 2017, Phys. Chem. Chem. Phys. 19, 28666–28675, doi:10.1039/C7CP05904C): aryl-alcohol
  oxidase from Pleurotus eryngii, native and the variants Y92F, Y92L and Y92W. 4 enzymes, 4 steps, 20 isotope effects
  (M0728–M0747) and 6 temperature series (T0176–T0181), from two readings, the second blind, equal in every value.
  Two differences were settled: the PDB entries of the native enzyme (3FIM;5OC1) and the label of the variant series,
  where the source contradicts itself (Table 4 caption against text and Fig. 4 legend; `heavy_other` nd). The supporting
  information was not in hand. Record: `curation/2026-11-30_S071/`.
- CURATION.md: the counts in rules 10 and 11 now refer to 181 series. The collection holds 747 isotope effects,
  181 temperature series and 455 rate constants.

## 2026-11-30 15:40
- `temperature.csv`, T0159–T0164 (S010, ht-ADH): `T_break_K` 303.15 and `branch` low/high set, because the source
  fits the regimes 5–30 °C and 30–65 °C separately (second reading of 10 November 2026). The rule 13 coding had
  left these fields empty because the rows did not state the break. No value or error changed. Record:
  `curation/2026-11-30_break_S010/`.

## 2026-11-25 18:10
- The public history of this repository restarts with this state; the earlier steps are the entries below.
- Wording only, in three files: `curation/README.md` says what "referees" are; `curation/2026-11-16_rule13_coding/report.md`
  names the analysis instead of a working title; the entry of 24 November below no longer names a removed file.
  No value, error or parameter changes.

## 2026-11-24 20:30
- `curation/2026-11-11_person_check/`: the record of the comparison by a person is restated as a table
  (`check_record.md`); it replaces the earlier record. `report.md` points to it and describes the place of
  M0150 without the working detail. No value, error or parameter changes; what was checked and what was not is
  unchanged.
- `curation/README.md` added: what the folder is and how its records are to be read. In the records, working
  directories are written `<workdir>/...` and references to reviews of the analysis are written "internal review".
  No record changes in substance.
- `curation/2026-11-07_second_check_enzymes/report.md` is now an English translation of the second checker's report;
  the German original as delivered is kept beside it as `report_de.md`.

## 2026-11-23 15:10
- Single values from supporting information (rules 4a and 4b): S016, SI Table S2 (15 isotope effects, 16 rate
  constants) and S018, SI Table S5 (34 isotope effects, 79 rate constants), from the transcriptions of the same day
  (two blind readings each, equal in every cell). Values that the article prints as well are not entered a second
  time. For S018 the error of each new isotope effect is propagated from the two rate constants of its row, because
  the column "Error" of SI Table S5 is a relative error (shown on the five values that Table 1 prints); for S016 the
  error is as printed. The collection now holds 727 isotope effects and 455 rate constants.
- `tools/validate.py`: the comparison of rate constants with the isotope effect of the same row allows for the
  rounding of the printed rate constants.
  See `curation/2026-11-23_si_values_S016_S018/`.

## 2026-11-23 14:35
- S016 (Sharma & Klinman 2008): supporting information read by two readers blind to each other, from the text of the SI
  that the curator copied from the PDF. `n_temperatures` of T0021 is 8 (SI Table S2). Notes on T0021 and M0026 say
  that Table 1 of the article follows from the rate constants without the O2 correction that the SI describes (both
  readers, on recalculation). No value changed. The single values of Table S2 are not entered yet.
  See `curation/2026-11-23_S016_supporting_information/`.

## 2026-11-23 11:50
- S018 (Nagel et al. 2012): supporting information read by two readers blind to each other, from the text of the SI
  that the curator copied from the PDF. For T0022–T0026 the E_a(H) of the upper branch is entered from SI Table S2
  (`Ea_light_kcal`, `Ea_light_error`) and `n_temperatures` as a lower bound (`>=5`, `>=4`, `>=3`, `>=3`, `>=3`):
  the source prints the temperatures (SI Table S5) but not which of them entered the fit of each branch. The printed
  ΔE_a of the SI equals the entries. The single values of Table S5 are not entered yet.
  See `curation/2026-11-23_S018_supporting_information/`.

## 2026-11-23 11:05
- Number of temperatures, second round: 15 series of S016, S018, S024, S057, S059 and S061 read by two readers blind
  to each other, who agree on all of them. `n_temperatures` entered for eight series: T0115–T0118 and T0120 (8) and
  T0119 (7) from SI Table S7 of S057; T0133 and T0134 (`>=7`) from the SI Appendix of S059. Seven series stay empty
  (only a range printed, or the supporting information is not at hand); a note on each row says why.
- `n_temperatures` may now be a lower bound (`>=7`) where the source prints only "at least", as `n_measurements`
  already could. SCHEMA.md and `tools/validate.py` changed accordingly.
  See `curation/2026-11-23_n_temperatures_round2/`.

## 2026-11-23 10:40
- Two values of S052 checked once more against the SI file after an outside recalculation flagged them: `R0264`
  (kD of BsDHFR at 20 °C, printed 29.6±6) and `M0638` (KIE of BsDHFR-L20M at 15 °C, printed 2.84±0.08, while the
  tabulated rate constants give 2.90). Both stand as printed in the source; no value changed. A note on each row
  now names the inconsistency of the source.

## 2026-11-21 16:46

- Single values from supporting information (rules 4a and 4b):
  - S052 (Guo et al. 2014), SI Tables S2–S4: 44 isotope effects and 102 rate constants of BsDHFR and six variants
    at six to nine temperatures. The values at 20 °C are those of Table 5 of the article and are not entered twice.
  - S065 (Rapp et al. 2022), SI Table S1: 7 isotope effects at 25 to 70 °C. The values at 20, 60 and 80 °C are
    printed in the article as well and are not entered twice.
  - Typed by two readers blind to each other from the PDF pages; the readings agree in all 220 cells. Rows
    M0628–M0678, R0259–R0360.
- Counts: 678 isotope effects (317 of them from supporting information), 175 temperature series, 360 rate
  constants. `tools/validate.py`: 166 rate ratios reproduce the isotope effect of the same row within 10 %
  (115 before), 141 series/value pairs (134 before).
- Record: `curation/2026-11-21_si_values_S052_S065/`.

## 2026-11-21 15:08

- `n_temperatures` filled for twelve temperature series that had it empty: T0104–T0110 (S052, SI Tables S2 and
  S3: 9, 7, 7, 8, 7, 7, 6), T0150 and T0151 (S065, SI Table S1 and the Fig. 3 legend: 4 and 4), T0102 (S051, SI
  Table S1: 6), T0171 and T0172 (S005, range and step: 7).
  - S052, S065 and S027 read by two readers blind to each other, who agree on all twelve series of the task.
  - S052 and S051 do not say which of the tabulated temperatures entered the fit; the number is the number
    tabulated, and `notes` say so.
  - T0059, T0060 (S027) and T0138 (S061) stay empty: only the range is printed.
- No value changes; counts unchanged.
- Record: `curation/2026-11-21_n_temperatures/`.

## 2026-11-19 20:24

- Single values from supporting information (rules 4a and 4b), asked for by two referees on 18 November:
  - S058 (Hu et al. 2016), SI Tables S3–S5: 60 isotope effects and 120 rate constants of WT, I553V and L546A
    lipoxygenase at five temperatures and four pressures.
  - S057 (Offenbacher et al. 2017), SI Table S7: 47 isotope effects and 94 rate constants of six variants at 10 to
    45 °C.
  - Typed by two readers blind to each other; the readings agree in all 642 cells. Rows M0521–M0627, R0045–R0258.
  - Two cells of Table S5 of S058 (L546A, 293 K, 1 and 344 bar) do not follow from the printed rate constants;
    entered as printed, with a note. kcat-D of L546A is printed in 10-2 s-1 and entered so.
- `rates.csv` gets the field `pressure_bar`. `tools/validate.py` compares `pressure_bar` in the check of rule 4b
  and in the check of rule 10; the latter no longer pairs a series at 1 bar with a value at 2 kbar (two pairs of
  10.1073/pnas.0608408104 fall out: 134 pairs instead of 136).
- Counts: 627 isotope effects (266 of them from supporting information), 175 temperature series, 258 rate
  constants.
- Record: `curation/2026-11-19_si_values_S057_S058/`.

## 2026-11-19 19:20

- SI of S058 (Hu et al. 2016) read, two readers blind to each other, who agree: the heavy substrate of
  T0121–T0132 is perdeutero linoleic acid, `heavy_other` nd → 30; `pH` 9.0 (0.1 M borate).
  - Primary temperature series now: 0: 101, 1: 22, 2: 7, 8: 2, 30: 23, nd: 7.
  - SI Tables S3–S5 print kcat(H), kcat(D) and Dkcat at five temperatures and four pressures for three enzymes;
    not entered yet.
- No value changes; counts unchanged.
- Record: `curation/2026-11-19_si_reading_S058/`.

## 2026-11-19 19:17

- Supporting information read for the points the main texts had left open: the SI of S051, S057 and S059, and
  ref. 12 of S022 (Heyes et al. 2009, J. Biol. Chem. 284, 3762). Four questions, two readers blind to each other;
  they agree on every question.
  - S057 (T0115–T0120, M0239–M0244): heavy substrate D31-LA, `heavy_other` nd → 30; `pH` 9.0; T0119 (Y317L)
    `T_min_K` 283.15 → 288.15 (SI Table S7 lists 15–45 °C).
  - S059 (T0133, T0134, M0245, M0246): d31-LA, `heavy_other` nd → 30; `pH` 9.0; fitted range 283.15–313.15 K.
  - POR hydride-transfer series of S022 (eight rows): `cosolvent` glycerol 44 %; sucrose 20 %, `pH` 7.5, both by
    S022's reference to its ref. 12 and marked so in `notes`.
  - S051 (T0102, T0103): the tabulated range 5–30 °C added to `notes`; the fitted range stays empty.
  - Open, noted in the rows: the ΔΔH‡ of T0035 and T0036 equal those of the 2009 paper (rule 1).
  - Primary isotope effects now: 0: 276, 1: 84, 2: 20, 5: 3, 8: 11, 30: 63, nd: 1. Primary temperature series:
    0: 101, 1: 22, 2: 7, 8: 2, 30: 11, nd: 19.
- Not obtained: the SI of S058; T0121–T0132 stay `nd`.
- No value changes; counts unchanged.
- Record: `curation/2026-11-19_si_reading_open_point_3/`.

## 2026-11-19 15:20

- Sources read again for the rows two referees had listed on 18 November (label, buffer, pH and fitted range of
  the lipoxygenase series coded `nd`; origin of slope and single value in T0133 and T0134; buffer of the POR
  series; label of T0069 and T0070; fitted range of T0103; attribution of M0247). Seven questions to the main text
  of S022, S033, S051, S057, S058, S059 and S060, two readers blind to each other; they agree on every question.
  - T0069 and T0070: `heavy_other` from 30 to `nd`, `labelled_position` now names both statements of the source
    (Fig. 3 legend: D31-LA; Table 2 footnote b: 11,11-D2-LA). The main text does not resolve the contradiction.
  - No other field changes: for the other rows the main text says no more than the rows already do. What is
    missing stands in the supporting information of S051, S057, S058 and S059 and in ref. 12 of S022, which were
    not read; the list is in the record.
  - Primary temperature series now: 0: 101, 1: 22, 2: 7, 8: 2, 30: 3, nd: 27.
- No value changes; counts unchanged.
- Record: `curation/2026-11-19_source_reading_open_point_3/`.

## 2026-11-19 14:05

- New field `value_origin` in `measurements.csv` (rule 14, `CURATION.md`): how the source obtained the printed
  number — `ratio`, `corrected`, `combined`, `fit_T`, `extrapolated` or `nd`. On 18 November two referees of an
  analysis found that six KE07 values are calculated from the same Arrhenius fit as the slope they were paired with,
  and that M0104 is extrapolated to 0 bar; this stood only in `notes`.
  - Coded twice from the rows, by two coders blind to each other; no source read again. Agreement 514 of 520
    (κ = 0.974); the six differences (product-partition isotope effects M0080–M0083, M0257, M0520) settled for
    `ratio`, with the reason.
  - Result: `ratio` 368, `combined` 127, `corrected` 18, `fit_T` 6 (M0259–M0264), `extrapolated` 1 (M0104), `nd` 0.
  - `tools/validate.py` checks the field; `SCHEMA.md` describes it.
- No value changes; counts unchanged.
- Record: `curation/2026-11-19_value_origin/`.

## 2026-11-18 23:55

- New field `heavy_solvent` in `measurements.csv` and `temperature.csv` (rule 13, `CURATION.md`): heavy water as
  the solvent of both the light and the heavy reaction. On 18 November two referees of an analysis of the collection
  found that a primary value measured in D2O passed the comparison of the other rule-13 fields with a series
  measured in ordinary water.
  - Coded once, by a search of every text field for the spellings of heavy water and a decision on each hit; not
    coded twice. 46 rows mention heavy water; 43 are solvent effects, where the field stays empty by definition.
  - Filled in two rows, M0006 and M0271 (`D2O`); in no temperature series.
  - `tools/validate.py` checks the field; `SCHEMA.md` describes it.
- `heavy_other`, two points of the count settled (rule 13 clarified):
  - M0026 and T0021 ("dideutero linoleic acid", primary) from `nd` to 1: one of the two deuteriums is the
    transferred one, so one further position is labelled, wherever it sits.
  - M0140–M0179 ("all H (perdeutero-LA, D-LA)") from `nd` to 30: a substrate labelled in all its hydrogens is
    counted from its formula, as the same substrate already is where the row prints "2H31".
  - Primary isotope effects now: 0: 276, 1: 84, 2: 20, 5: 3, 8: 11, 30: 55, nd: 9. Primary temperature series:
    0: 101, 1: 22, 2: 7, 8: 2, 30: 5, nd: 25.
  - `SCHEMA.md` now says that the number counts positions and gives neither the size nor the direction of their
    contribution.
- No value changes; counts unchanged.
- Record: `curation/2026-11-18_heavy_solvent_and_heavy_other/`.

## 2026-11-18 22:30

- S070 (Gelb et al. 1982): the missing page 375 and the correction notice for page 374 were read from photos of
  the paper copy. Still no row. The paper states no temperature for Tables I and II (rule 11), and Table II holds
  label ratios, not isotope effects. Page 375 is discussion and equations and adds no measured value.
  - The correction notice replaces the equations of page 374 for incomplete labelling of the substrate. Both
    sets of equations are in the record.
  - The drawings of Tables I and II are assigned to exo and endo from the paper's own Scheme II.
  - `sources/first_sources.csv`: the note on S070 no longer says that page 375 is missing.
  - Counts unchanged.
  - Record: `curation/2026-11-18_S070_page375_and_correction/`.
- `CURATION.md`, rules 10 and 11: the two counts were still given out of 167 series. They now read 15 of the
  175 series (direction read as heavy minus light) and 47 of the 175 series (no fitted range stated), counted
  from `data/temperature.csv`.

## 2026-11-16 (rule 13)

- New fields and rule 13 (`CURATION.md`): `pressure_bar`, `cosolvent` and `heavy_other` in `measurements.csv` and
  `temperature.csv`, `T_break_K` and `branch` in `temperature.csv`. They hold what decides whether a single value and
  a temperature series belong together, and how many non-transferred hydrogen positions are labelled in a `primary`
  row. Coded from the rows by two coders blind to each other; no source read again. No value changes.
  - `tools/validate.py` checks the new fields; `SCHEMA.md` describes them.
  - Record: `curation/2026-11-16_rule13_coding/`.
- Notes on T0065 (printed slope error implausibly small) and T0026 (break at 40 °C).

## 2026-11-16 (Fernleihe)

- Values from the interlibrary-loan paper copies of S003, S004, S005 and S066, and four new cytochrome P450
  sources S067–S070. Read twice from photos of the copies; both readings agree on every number.
  - 64 isotope effects, M0457–M0520 (S004 1, S005 6, S066 12, S067 42, S069 3), and 8 temperature series,
    T0168–T0175 (S004 2, S005 4, S066 2). All `verified`.
  - 7 enzymes (MADH; CYP2E1, 2B1, 1A2, 2C9 expressed in HepG2; P450cam; phenobarbital rat liver microsomes) and
    30 steps.
  - Not entered: S003 (no temperature), S068 (no temperature), S070 (no temperature; p. 375 missing), the
    corrected copies of the S005 secondary effects, and values the sources take from other papers.
  - Counts: 520 isotope effects, 175 temperature series, 44 rate constants, 124 enzymes, 160 steps, 70 sources.
  - Record: `curation/2026-11-16_fernleihe_S003-S005_S066-S070/`.

## 2026-11-12 20:00

- New fields `error_type` and `n_measurements` in `measurements.csv` and `rates.csv`, and new rule 12
  (`CURATION.md`): what the printed ± is, and from how many measurements. The reporting standard of the field
  (Francis and Kohen 2014; STRENDA) asks for both; until now the collection held them only as free text in `notes`.
  - Coded from the rows themselves by two coders blind to each other; no source was read again. They agree in both
    fields in 482 of 500 rows; the 18 differences are two questions, settled in the record.
  - Isotope effects (456): `not_stated` 206, `not_recorded` 107, `se` 48, `ci95` 44, `sd` 21, `none` 15,
    `conflicting` 14, `other` 1. Rate constants (44): all `se`. `n_measurements` is set in 78 and 44 rows.
  - For 313 of the 441 isotope effects with a printed error the collection cannot say what kind of error it is.
  - No value, error or other field changes; the two columns stand after `error`.
  - `tools/validate.py` checks the new fields. `SCHEMA.md` describes them.
  - Not yet done: `temperature.csv`; closing the 107 `not_recorded` rows from the sources.
  - Record: `curation/2026-11-12_error_type_coding/`.

## 2026-11-12 09:45

- New table `data/rates.csv` and new rule 4b (`CURATION.md`): rate constants of the light and the heavy isotope at
  one temperature. Until now the collection held only isotope effects, that is, ratios; the temperature dependence
  of the rate itself was lost. `SCHEMA.md` describes the fields; `README.md` lists the table.
  - First rows: 44 rate constants, R0001–R0044, from the supplementary Tables 1–3 of S019
    (doi:10.1042/bj20051464): DHFR wild type, pre-steady state at pH 7.0 (16) and steady state at pH 9.5 (14),
    and G121V, pre-steady state at pH 7.0 (14). All read twice and `verified` (both readings agree on all 44; no
    person has checked them). The isotope effects of the same table rows were entered earlier today.
  - Counts: 456 isotope effects (unchanged) and 44 rate constants, all 44 from supporting information.
  - `tools/validate.py` reads the new table and checks that the ratio of the two rate constants reproduces the
    isotope effect of the same step, quantity, pH, temperature and paper within 10 %: 22 ratios, all pass.
  - `CURATION.md`, closing paragraph: it still said that the sign check does not match on `kind`; it has matched on
    `kind` since 08:01 today. Corrected.
  - Record: `curation/2026-11-12_rates_S019/`.

## 2026-11-12 08:50

- Third batch under rule 4a: 29 isotope effects from tables of supporting information, M0428–M0456, all read twice and
  `verified` (both readings agree on all 30 values read; no person has checked them).
  - S008 (DHFR wild type, doi:10.1021/ja031683w), SI Table 1 (observed H/T and D/T on V/K) and Table 2 (intrinsic
    H/T, H/D and D/T), 5 to 45 °C: 29 rows. The files were fetched from the publisher by the curator.
  - One further value was already in the collection from the article and is not entered twice; `notes` of M0286 quote
    what the supporting table prints.
  - Counts: 456 isotope effects, of which 297 are printed in the articles themselves and 159 in supporting information.
  - Series T0156–T0158: `n_temperatures` set to 6 and `notes` updated. No isotope effect, error or Arrhenius
    parameter changes.
  - At 10 °C the three intrinsic values of the source are not consistent with each other; entered as printed, with a
    remark in `notes`.
  - Record: `curation/2026-11-12_si_reading_S008/`.

## 2026-11-12 08:01

- Second batch under rule 4a: 80 isotope effects from tables of supporting information, M0348–M0427, all read twice and
  `verified` (both readings agree on all 87 values read; no person has checked them).
  - S013 (DHFR G121V, doi:10.1021/bi0518242), SI Tables 1S and 2S: 24 rows.
  - S019 (DHFR wild type and G121V, doi:10.1042/bj20051464), supplementary Tables 1–3, KIE columns: 17 rows.
  - S040 (thymidylate synthase, hydride transfer with Mg2+, doi:10.1021/ja400761x), SI Table S2: 19 rows.
  - S041 (thymidylate synthase, proton transfer, doi:10.1021/ja103010b), SI Tables S1 and S2: 20 rows.
  - Seven further values were already in the collection from the articles and are not entered twice; `notes` of
    M0021, M0034–M0038 and M0189 quote what the supporting tables print.
  - Counts: 427 isotope effects, of which 297 are printed in the articles themselves and 130 in supporting information.
  - Series T0013–T0015, T0027–T0029 and T0081–T0083: `notes` updated; `n_temperatures` set for five of them and the
    range of T0081 from the supporting tables (rule 11: 45 series without a stated range, not 46). No isotope effect,
    error or Arrhenius parameter changes.
  - `tools/validate.py`: the check of rule 10 now also requires the same `kind` (observed or intrinsic); before, it
    compared an intrinsic series with observed values of the same step. 109 pairs, all within a factor of 3.
  - Record: `curation/2026-11-12_si_reading_S013_S019_S040_S041/`.

## 2026-11-12 07:22

- First rows under rule 4a: 50 isotope effects from tables of supporting information, M0298–M0347, all read twice
  and `verified` (both readings agree on all 50; no person has checked them).
  - S026 (formate dehydrogenase, doi:10.1021/ja902120t), SI Tables S2 and S3: observed H/T and D/T and intrinsic
    H/T, H/D and D/T at 5, 15, 25, 35 and 45 °C (25 rows).
  - S014 (DHFR M42W, doi:10.1098/rstb.2006.1871), SI Tables 1 and 2: the same quantities at the same temperatures (25 rows).
  - Counts: 347 isotope effects, of which 297 are printed in the articles themselves and 50 in supporting information.
  - Series T0016–T0018 and T0056–T0058: `notes` now say that the per-temperature values were read and where they are;
    `n_temperatures` set to 5 from the supporting tables. No value, error or Arrhenius parameter changes.
  - One printed value is entered with a remark: S026, Table S3, 5 °C, intrinsic H/D 3.14 (see
    `curation/2026-11-12_si_reading_S014_S026/resolution.md`, point 5).
  - Record of both readings, their comparison and the decisions: `curation/2026-11-12_si_reading_S014_S026/`.

## 2026-11-12 07:05

- Rule change, no value added or changed. `CURATION.md` rule 4a: a value printed in a table of a source's
  supporting information may now be entered, read twice like any other value, with `location` beginning
  `SI:` and `notes` beginning `supporting information`; such rows are counted separately. Values that can
  only be read off a plot stay out, in the supporting information as in the article. `SCHEMA.md`: the
  `location` field names the `SI:` prefix. Versions 1 and 2 of the data note describe the collection
  before this rule; no row has been entered under it yet.

## 2026-11-11 10:45

- Corrections after two referee readings of version 2 of the data note and of the record of the sample check.
  No value, error or parameter changes.
  - `curation/2026-11-11_person_check/report.md` rewritten where it was inexact: the sample is stratified by
    table (30 isotope effects, then 17 series, one generator), and the code of the draw is given; the ten recorded
    rows were drawn from a pool of 28 rows whose PubMed Central page the model had already located, not from all
    rows free to read; the person's comparison was made on the copies from which the values had been read, which
    for 17 of the 47 rows are author manuscripts, so "against the published articles" was too strong; the 36 rows
    without a row-by-row record are counted as unrecorded, and the check does not discharge rule 3 for a numbered
    release; the statement on the error rate names its limits; one third reading (M0017) had been marked ambiguous
    by the reader. `sample.csv` gains columns for the table, the kind of source copy, the pool and the kind of
    record. The record of the person's comparison is `check_record.md` (restated on 24 November 2026).
  - Two text fields: the `location` of M0017 names the row of Table I (pH 9.5), which the third reading showed
    was needed to find the value; the `notes` of M0131 no longer say that no person has checked the row.
  - `README.md`, `CURATION.md` (rule 3) and `CITATION.cff`: the wording on the sample check follows the report;
    the DOI given for the data note is the one for all versions (10.5281/zenodo.24116484).
  - The 09:50 entry below said the sample was "checked against the published articles by the author"; read it
    with these corrections.

## 2026-11-11 09:50

- **First sample check under rule 3.** A random sample of 47 rows (30 isotope effects, 17 temperature series;
  46 of them `verified`, 10.0 % of the verified rows) was read a third time by the model, blind to the entered
  values, on 10 November, and checked against the published articles by the author on 11 November. No discrepancy
  was found and no row was changed. The record, with what the check covered, what it did not, and for which rows
  a row-by-row record exists, is `curation/2026-11-11_person_check/` (`report.md`, `sample.csv`). `CURATION.md`,
  rule 3, and `README.md` point to it.
- `README.md`: the status line names the data note (doi:10.5281/zenodo.24116485); a section on how to cite;
  the paragraph on `seed/` no longer says that the table is withheld, because it lies in this repository: it says
  that the table is kept only to show where the reading list came from and is not part of the data.
- `CITATION.cff` added.
- `TIMESTAMPS.md` lists the 18:08 archive of 10 November.

## 2026-11-10 18:08

- Corrections from a third referee reading, of the revised note and the 10:59 archive. None changes an entered
  value or a count of rows.
  - `SCHEMA.md` gives the three cases of
    `kind` as rule 5 does; rule 5 counted 22 rows of its last case without the source's statement, and counts 20,
    because M0024 and M0025 (S013) record a correction for the commitment and so belong to the case added today;
    the five read-once rows say "not a blind second reading" where they said "independent"; `as_printed` of the
    S008 and S011 series quotes the print with ellipses and no longer reorders it; T0167 says that its conditions
    are those stated for 25 °C; the note of `YADH_YEAST_WT` says which fields are empty; the comment in
    `tools/validate.py` names the 1 K margin the code has always used.
  - `TIMESTAMPS.md` lists the 10:59 archive.

## 2026-11-10 10:59

- Corrections from two referee readings of the note and of the 10:44 archive, made the same day. They change which
  of the rows read this morning are entered; they change no number that was read.
  - **Four rows of S001 are not entered.** The 10:45 entry below had entered the WT-SLO and Leu546→Ala rows of
    Table 1 of Knapp, Rickert and Klinman and held them at `single`. Footnote e of that table cites Rickert &
    Klinman, Biochemistry 1999, 38, 12218 for exactly these two rows, the Introduction gives the wild-type KIE of
    81 with the same citation, and the Methods say the Leu546→Ala data appeared in that paper. Rule 1 leaves such
    rows out, and the collection had applied it to the same kind of citation mark before (S027, S041–S045). Holding
    the rows was the exception, and rule 1 has none. The rows are removed; the earlier paper is added to
    `sources/first_sources.csv` as S066, not yet obtained. The reading list now holds 66 papers.
  - **Rows renumbered.** With those four gone, the rows of this morning are M0284–M0297 and T0154–T0167. The
    numbers M0284–M0299 and T0154–T0169 of the 10:44 archive were never released and are not those of the
    collection.
  - **Yeast alcohol dehydrogenase.** `YADH_YEAST_WT` no longer carries a species, an accession or an EC number: S012
    names none. The second reader's presumption (S. cerevisiae ADH1, P00330) is in `notes`. The row is `verified`,
    since both readings agree on what the source says.
  - **T0167** (S012, the H/D series): `pH` is empty; the source states pH 8.5 for the 25 °C tables only.
  - **`as_printed`** of twelve of the new rows now follows the print where the first reading had abbreviated or
    reordered it (S001 series, S008 series, S010 Table 2, S011 values).
  - **Calculated values are marked.** M0286 and M0291 (S008) are effects the source calculates from its H/T and D/T
    measurements; `notes` now begin "calculated by the source, not measured".
  - **S010 Table 2** is an Arrhenius fit reported as enthalpies of activation, not an Eyring analysis; the notes of
    T0163 and T0164 say so.
  - **`CURATION.md`.** Rule 2 is headed "Two readings, the second blind" and says that blind is not independent.
    Rule 4 says what is done with individual experiments printed beside their average, with calculated predictions
    and with calculated effects. Rule 5 names a third case of `intrinsic`: a value the source reports as corrected
    for the commitment (M0289, M0290). Rules 10 and 11 give their counts out of 167 series. The closing paragraph
    says that the convention check admits a temperature within 1 K of the fitted range and does not match on
    `kind`.
  - **`README.md`, `SCHEMA.md`.** Both said that whether a step counts as tunnelling is computed from the data by
    code. No such code exists and rule 7 says none is computed; both now say that. "Independent" readings are now
    called blind in both files. `README.md`: "under construction".
  - **`TIMESTAMPS.md`** speaks of working archives, not release archives, and lists the 10:44 archive.
  - **`sources/first_sources.csv`**: the five papers read today say how they were obtained.
  - Record: `curation/2026-11-10_second_reading_S001_S008_S010-S012/resolution.md`, rewritten with these decisions.
- Counts after these changes: the reading list holds 66 papers, of which 62 have been read; S003, S004, S005 and
  S066 are closed. 297 isotope effects, 294 `verified` and 3 `single`; 167 temperature series, 165 `verified` and
  2 `single`; 97 observed and 70 intrinsic among the series; 122 rows `intrinsic` in all, 99 of them competitive.
  115 of 117 enzyme rows are `verified`. `tools/validate.py` compares 64 series/value pairs; all agree within a
  factor of 3.

## 2026-11-10 10:45

- (Row numbers, counts and the four held rows in this entry were superseded the same day; see the entry above.)
- S001, S008, S010, S011 and S012 entered and read twice: five of the eight papers that the reading list marked as
  closed. Copies of the published articles reached the author on 10 November 2026 from the offices of two of the
  corresponding authors; `pdf_in_hand` is now `yes` for these five. They are the temperature study of soybean
  lipoxygenase-1 and three mutants by Knapp, Rickert and Klinman (S001), the intrinsic primary and the secondary
  effects of E. coli dihydrofolate reductase (S008), the thermophilic alcohol dehydrogenase above and below its
  30 °C transition (S010), the hydride transfer of E. coli thymidylate synthase (S011), and Cha, Murray and
  Klinman, *Hydrogen Tunneling in Enzyme Reactions*, on yeast alcohol dehydrogenase (S012), which is a scan
  without a text layer and was read from page images by both readers. 16 isotope effects (M0284–M0299) and 16
  temperature series (T0154–T0169).
- Both readings agree in every value, error, prefactor ratio, ΔEa, temperature, pH, effect type, isotope pair,
  quantity, method and kind. Three differences were settled against the sources: the fourteen individual
  experiments of S012 Tables 2 and 3, which the second reading had entered beside their printed averages, are
  left out and listed in `notes`; the intrinsic series of S011 cover 5–40 °C at four temperatures, as the Results
  and the axis of Fig. 2 say, not 5–45 °C as the Abstract does; and the activation enthalpies of S010 Table 2 are
  not put into `Ea_light_kcal`. Record: `curation/2026-11-10_second_reading_S001_S008_S010-S012/`.
- Four of the new rows are held at `single` on purpose although both readings agree: M0284, M0285, T0154 and
  T0155, the WT-SLO and Leu546→Ala rows of S001 Table 1. A footnote credits them to Rickert & Klinman,
  Biochemistry 1999, 38, 12218, which is not among the sources and has not been read; under rule 1 a person is
  to decide whether they stay.
- Two enzymes are new: `HTADH_GEOSE_WT` (`verified`) and `YADH_YEAST_WT`, held at `single` because S012 names
  neither species nor isozyme and the assignment to P00330 is not a statement of the source. Two steps are new.
- Counts after these changes: the reading list holds 65 papers, of which 62 have been read; S003, S004 and S005
  are still closed. 299 isotope effects, 294 `verified`; 169 temperature series, 165 `verified`; 99 observed and
  70 intrinsic among the series; 122 rows `intrinsic` in all, 99 of them competitive. 114 of 117 enzyme rows are
  `verified`. `tools/validate.py` now compares 66 series/value pairs for the sign and unit convention; all agree
  within a factor of 3. `CURATION.md` rules 10 and 11 give their counts out of 169 series; the counts themselves,
  15 and 46, are unchanged.
- `TIMESTAMPS.md`: the proofs of the 17:36, 17:38 and 21:27 archives of 9 November are confirmed and listed
  (Bitcoin blocks 975200, 975200 and 975221).

## 2026-11-09 21:27

- Corrections from a third referee reading, of the note together with the archive. None changes an entered value.
  - `data/enzymes.csv`, `CPA2E_THEAT_WT`: the row said "the curator confirmed why" of a sequence comparison.
    That is the pattern rule 3 was written for, in a file rule 3 does not reach, and the same pattern was
    already removed from `MR_PSEPU_WT` in the 17:36 pass and missed here. The row no longer names an actor.
  - `CURATION.md` rule 8: the papers stay with **the author**, not "the curator". The word was doing two
    jobs in the same file - the model in rule 3, the person in rule 8. Rule 8 now says which is which.
  - `README.md`: the same correction for the seed table.
  - `data/temperature.csv`, T0084: `as_printed` carried U+27C2 PERPENDICULAR where the source prints a
    multiplication sign. One wrong character in 436 verbatim fields, in the one field whose whole purpose
    is to reproduce what the source printed.
- Checked and not changed: the claim in `CHANGELOG.md` of 14:06 that the sign check was tested by reversing
  the sign of T0011. It does catch it, but T0011/M0010 is the pair whose predicted and printed values
  already differ most of all 59, so that is the easiest case for the check and not evidence that it catches
  a small error. The note says as much; this entry records it here too.

## 2026-11-09 17:38

- `TIMESTAMPS.md`: the proofs of the 13:30 and 14:06 archives are confirmed, both in Bitcoin block 975184,
  and the 17:36 archive is listed. The note on pending proofs now says that a cell reading `pending` was
  pending when the file was written and that `ots upgrade` fetches the block, so the table does not go
  stale as proofs confirm. The archive that carries this file cannot list its own digest, which the file
  states; the digest is in the data note that cites the archive.

## 2026-11-09 17:36

- Changes from a third referee reading, of the note together with the archive. None changes an entered value.
  - `CURATION.md` rule 3 now says what *the curator* means in the records under `curation/`. Those records
    attribute some checks to the curator - a sequence compared, an equation or a scheme read from an image,
    a PDB entry looked up again. That work was the model's, done outside the two blind readings. It is a
    third machine look, not a check by a person, and it does not make a row `verified` on its own. Where a
    person is meant, these files now say so. Nothing in the records was rewritten; the term is defined.
  - `CURATION.md` rule 4 now states the collection's scope, which until now stood only in the resolution
    record of one block: isotope effects on rate constants and on Arrhenius or Eyring parameters and nothing
    else. An isotope effect on another quantity, such as an activation volume or a pressure derivative, has
    no field here and is not entered.
  - `CURATION.md` rule 10: the clause about a conversion from kJ/mol asked `notes` to give the printed value
    and the conversion. Only 3 of the 35 rows concerned do that, so the rule was wrong. `as_printed` keeps
    the printed number with the source's own unit, so every conversion can be recomputed from the row; the
    rule now says that instead. All 35 conversions were checked against `as_printed` and are correct.
  - `CURATION.md` rule 10 also said `notes` record that a direction was *assumed*. The 15 rows concerned
    write "read as heavy - light"; the rule now uses the wording the rows use.
  - `CURATION.md` rule 11 asked `notes` to record a missing fitted temperature range. Only 5 of the 46 rows
    concerned do, and 3 say nothing about it, so the rule was wrong. It now says what is true and is worth
    saying: `T_min_K` and `T_max_K` are left empty rather than guessed.
  - `data/enzymes.csv`, `MR_PSEPU_WT`: the row said the first reading confirmed the two PDB entries by
    sequence, while the resolution record of block S029-S033 attributes that to the curator. The row no
    longer names an actor, since the two statements cannot both be right and the record is the older one.
  - `data/LICENSE.md`: `TIMESTAMPS.md` added to the list of documentation the licence covers.
## 2026-11-09 14:06

- Changes from two independent referee readings of the draft data note. None of them changes an entered value.
  - `CURATION.md` rule 2: `single` now covers both cases that occur — a row only one reading produced, and a
    row held at `single` on purpose until a person has checked it — and the rule states that every reading
    so far, and every settlement of a difference between two readings, is the work of the model.
  - `CURATION.md` rule 7 rewritten. It said that whether a step counts as tunnelling "is computed from the
    data by documented rules". No such label exists in the database and none is computed; the rule now says
    so, and says that deciding what the measurements can determine is the work this collection serves rather
    than an input to it.
  - `CURATION.md` rule 10, new: the sign and unit convention, and how each paper's own convention is
    established before a value is entered. This was practice from the start and stood only in the draft note.
  - `CURATION.md` rule 11, new: a single-temperature value is not entered without its temperature.
    `tools/validate.py` has enforced this from the start; the rule was not written down.
  - `tools/validate.py` now checks the sign and unit convention against the data: where a series and a
    single-temperature value cover the same step, isotope pair, effect type, quantity and method in the same
    paper, and the value's temperature lies inside the series' fitted range, the series must reproduce the
    value through KIE = (A_light/A_heavy) exp(dEa/RT). There are 59 such pairs; all 59 agree within a factor
    of three and the median ratio is 1.00. The check was tested by reversing the sign of T0011 on purpose,
    which it caught.
  - `TIMESTAMPS.md`, new: the SHA-256 digest and Bitcoin block of every stamped archive, with a note that
    stamping began on 9 November 2026 and that the eleven archives of 6 to 8 November carry no proof.
  - The five `single` values M0131, M0282, M0283, T0152 and T0153 now carry `checked_by` ai-1, which the
    resolution record of their block already stated, and their notes name the first reading as the checker.
    Four of them said "the curator", which can be read as a person; no person has checked any row.
  - The two `single` enzyme rows now say why each is single: morphinone reductase was read a second time and
    its difference settled, but its PDB entries were identified from sequence rather than read from the
    paper; pentaerythritol tetranitrate reductase was never read a second time.
  - `README.md`: the quoted wording stays with its rightsholders, not "its publishers" --- the same
    correction already made in `data/LICENSE.md`; `TIMESTAMPS.md` added to the contents table.
  - `SCHEMA.md`: the Arrhenius pre-factor ratios are named as apparent, since a tunnelling correction, if
    any, is absorbed in them; `location` is described as it is used, including a page or a figure legend.
- The OpenTimestamps proofs of the 12:26 and 13:06 archives are now confirmed, in Bitcoin blocks 975172 and
  975173. The proof of the 13:30 archive is still pending.
## 2026-11-09 13:30

- Seven corrections from the further reviews of the draft data note, none of them in an entered value:
  - `CURATION.md` rule 1 now states what until now stood only in the draft note: a value a paper attributes to
    other work is not entered, and where a paper reprints such a value in its own table without attribution, or
    forms an isotope effect from a rate constant published elsewhere, the credit is recorded in `notes`.
  - `CURATION.md` rule 2: the three statuses restated. `verified` covers a row both readings produced where a
    difference between them was settled against the source, which is the case for 57 of the 431 rows read twice;
    the earlier wording said `verified` only where both readings agree, which the data contradicted. `single`
    now also names the case of a check made by the curator rather than by a second independent reading.
  - `CURATION.md` rule 4 now also states that a value appearing only in supporting information is not entered.
  - M0131: the note said the same thing twice in two wordings; merged into one clause.
  - T0011: the settlement of the second reading, reversed by the re-read of 9 November, is marked as superseded,
    so that it can no longer be read as the decision in force.
  - `data/LICENSE.md`: the quoted wording remains with its rightsholders, not with "their publishers", and no
    legal doctrine is asserted over it.
  - `README.md`: `seed/` marked in the contents table as not part of a release, as the text already said.
## 2026-11-09 13:06

- Four further corrections from the last review of the draft data note, none of them in an entered value:
  `CURATION.md` rule 4 said a value read off a plot "is marked as such in `notes`", implying such values are
  entered; no row is so marked and none was entered, so the rule now says a value that can only be read off a plot
  is not entered, while a number printed in a figure legend is. Rule 5's `observed` carve-out said "only sets the
  value beside an intrinsic value", which did not cover M0188, whose source states the identity *and* prints the
  intrinsic value separately (held here as M0189); the carve-out now turns on the source printing that value for
  the same step. M0131's notes carried two overlapping sentences from different passes, and now carry one. The
  entry of 12:25 was written with a time later than the archive cut from it; the time is corrected.

## 2026-11-09 12:25

- A third reading settled a rule the database had been applying inconsistently. Rows were marked `intrinsic` on
  the strength of a source saying that the measured value *is* or *is realized as* the intrinsic effect, while
  other rows resting on similar wording were marked `observed`. The eighteen rows concerned were re-read against
  their sources. Seventeen stand as they were; **T0011** (trimethylamine dehydrogenase H172Q, S007) changes from
  `observed` to `intrinsic`, because the source states that "Only at pH values of 9.5 and above ... is the
  intrinsic isotope effect realized" and that series was run at pH 9.5 for the same enzyme and step. The earlier
  settlement had taken a figure legend's "the observed KIE" as decisive; that legend covers the whole pH 6-11
  histogram, most of which the same text calls inflated.
- `CURATION.md` rule 5 now states the distinction that separates these cases: an assertion that the measurement
  *is* the intrinsic effect counts, and carries to a temperature series fitted from the same measurements; a
  comparison with an intrinsic value obtained by another route does not, nor does a hedged or second-hand
  identification. Under that rule M0188 stays `observed`, because its source prints the intrinsic value beside it
  and the database holds it separately as M0189; T0062, T0063, M0104 and M0105 stay `observed` on the hedge
  "essentially the intrinsic KIE". T0012's notes now record why pH 11 does not carry the same warrant.
- `SCHEMA.md` carried the superseded one-limb wording for `kind` and now refers to the rule. `data/LICENSE.md`
  misdirected the grant of rights after the licence was narrowed, and now names the curation. `README.md` states
  that `seed/` is working material and not part of the release. T0153's notes carried T0152's arithmetic and now
  carry their own.
- Counts after these changes: 283 isotope effects, 280 `verified`; 153 temperature series, 151 `verified`;
  88 observed and 65 intrinsic among the series; 113 rows `intrinsic` in all, of which 22 do not yet quote the
  source's statement.

## 2026-11-09 11:40

- Four corrections found by an independent review of the draft data note, none of them in an entered value:
- `sources/first_sources.csv`: the `access` field of S013 said `open` while `pdf_in_hand` recorded an author
  manuscript, and the rows read from it say so themselves. Corrected to `open (PMC author manuscript)`. Counted
  over `pdf_in_hand`, 53 of the 57 papers read were read through PMC and 28 of those as author manuscripts,
  supplying 84 isotope effects and 64 temperature series.
- M0131, M0282, M0283, T0152 and T0153 stood at `verified` although each was found by one reading only, the other
  having missed it; the curator checked them against the source, which is not a second independent reading. All
  five are now `single`, and their notes say so. The counts are now 280 of 283 isotope effects and 151 of 153
  temperature series `verified`.
- `CURATION.md` rule 5 stated only the first limb of the rule actually in use. It now states both: a value is
  `intrinsic` where the source says so of that value, or where it comes from a competitive measurement the source
  reports as yielding intrinsic effects; and it records that 22 rows entered under the second limb do not yet
  quote the source's statement.
- `data/LICENSE.md` and `README.md` licensed `data/` and `sources/` wholesale under CC BY 4.0, which cannot be
  granted over the wording quoted from the primary sources in `as_printed`, `notes` and `conditions`. The licence
  now covers the curation, including `curation/` and the documentation, and excludes the quoted wording, which
  stays with its publishers and is used as short quotation.

## 2026-11-09 10:25

- Correction to the entry of 08:05, which said that all 65 papers of MEG-NEN had been read twice. The reading list
  holds 65 papers, but eight of them are behind paywalls, carry `pdf_in_hand = no` in `sources/first_sources.csv`
  and contribute no row to the data: S001, S003, S004, S005, S008, S010, S011 and S012. **57 papers have been
  read.** Earlier entries counted correctly (47 papers after S051–S055, 52 after S056–S060); the entry of 08:05
  counted the rows of the reading list instead of the papers read.
- The papers read were published between 2001 and 2026, not between 1989 and 2026: the only paper of 1989, Cha,
  Murray and Klinman, *Hydrogen Tunneling in Enzyme Reactions*, is one of the eight that are missing, as are
  Knapp, Rickert and Klinman (2002) on soybean lipoxygenase-1 and Kohen et al. (1999) on the thermophilic alcohol
  dehydrogenase. The earliest primary literature of the field is therefore not yet represented.
- No entered value, enzyme row, step or reading is affected. The error was in the count, not in the data; the
  validator and the double readings are unchanged. The project website carried the wrong figure for about an
  hour on 9 November and was corrected the same morning.

## 2026-11-09 08:05
- S061–S065 entered and read twice (block 5, the last block of the second reading list): the hydride transfer from
  NADH to the FAD of human NQO1 in the two non-equivalent sites of the dimer, the aromatic, tautomerization and
  benzylic isotope effects of the phenylalanine hydroxylase of *Chromobacterium violaceum* and of its I234D variant,
  the protonation of geranylgeranyl diphosphate by the class II terpene cyclase PtmT2 measured in mixed H₂O/D₂O
  buffers, the proton abstraction of the designed Kemp eliminase KE07 in six rounds of a directed-evolution
  trajectory, and the transient oxidation of CDP-glucose by the C2 epimerase of *Thermodesulfatator atlanticus* from
  20 to 80 °C: 35 isotope effects and 17 temperature series, all `verified`, with 11 new enzyme rows and 14 steps.
  Both readings agree in every value, error, temperature, pH, quantity and method. The second reading found two
  values and two temperature series the first had missed, all four now entered: the KIE of four that S063 reports
  for its mixed buffers (M0282), the D(kcat) of 6.1 at 40 °C of S065 (M0283) and the two forced Arrhenius fits of
  footnote b of S063 Table 1 (T0152, T0153, sign changed, because the printed Δ_H–D E_a is Ea(light) − Ea(heavy)).
  It also found one error: the UniProt accession A0ABS1GJY6, which RCSB cross-references from entry 9RL0 of the
  epimerase, is a *Persephonella atlantica* homolog at 85.6 % identity and not this protein, so the field is now
  empty. The four D(kcat) values of S062 Table 2 change from `primary` to `other`, because the paper states they
  combine the isotope effect on the attack of the Fe(IV)O intermediate on the ring, where no bond to a labelled
  hydrogen breaks, with the effect on the tautomerization, where a ring hydrogen is lost. The six values of S063
  stay `observed`: the word intrinsic appears only in the hypothesis sentence of its introduction, about the method
  and not about a number. The ten temperatures of S063 are listed in its Experimental Section, so those rows now
  carry `n_temperatures` 10. SCHEMA.md unchanged; the PDB fields of S062 and S064 follow its clause on sequence
  differences a study did not engineer, with both readings' findings in the notes.
  See `curation/2026-11-09_second_reading_S061-S065/`.
- The second reading list is finished: every paper that has been obtained has now been read twice. The reading
  list holds 65 papers, of which 57 have been read; 283 isotope effects and 153 temperature series come from
  those 57. 113 of 115 enzyme rows are `verified`; `MR_PSEPU_WT` and `PETNR_ENTCL_WT` wait for a person.

## 2026-11-09 07:09
- S056–S060 entered and read twice (block 4 of the second reading list): the C–H activation of soybean
  lipoxygenase-1 in three double mutants of its substrate pocket, in mutants of the surface residue Y317 and of
  S749, under hydrostatic pressure up to 1034 bar, and in the network residues I552 and V750, and of the
  lipoxygenase of Magnaporthe oryzae with and without its sugar chains: 29 isotope effects and 23 temperature
  series, all `verified`, with 8 new enzyme rows and 8 steps. Both readings agree in every number and sign. Every
  paper of this block defines ΔEa as Ea(D) − Ea(H), the direction of this database. The second reading also entered
  the recollected wild type of S059, whose four values are identical to S057; it is left out, so the measurement is
  counted once. The wild-type row of S060 is entered but flagged, because the paper's text credits its values to an
  earlier paper. See `curation/2026-11-09_second_reading_S056-S060/`.

## 2026-11-09 06:27
- S051–S055 entered and read twice (block 3 of the second reading list): the hydride transfer of DHFR from the
  deep-sea bacterium Moritella profunda and from Geobacillus stearothermophilus with six variants (L20M, A104Q,
  L20M/A104Q, P122E, P129D, P122E/P129D), of E. coli and human DHFR at five temperatures from 5 to 45 °C, and of
  recombinant Candida boidinii FDH and its variants V123A and V123G: 19 isotope effects and 12 temperature series,
  all `verified`, with 11 new enzyme rows and 11 steps. Both readings agree in every number and sign. The
  recombinant FDH has its own row (`FDH_CANBO_REC`), apart from the commercial enzyme. The second reading also
  entered two α-secondary KIEs of S051 that are averages over temperature; they are left out. S055 credits its
  wild-type values to the wrong reference; see `curation/2026-11-09_second_reading_S051-S055/`.

## 2026-11-08 20:10
- S046–S050 entered and read twice (block 2 of the second reading list): the hydride transfer of E. coli TS N177S
  and N177D, of E. coli DHFR I14A and the heavy (13C, 15N, 2H) E. coli DHFR, and of human DHFR M53W, S145V, their
  double mutant, F32M, F32L, F32L/PP26N/PEKN62G, Δ62-PEKN and Δ26-PPLR/Δ62-PEKN: 11 isotope effects and 13
  temperature series, all `verified`, with 12 new enzyme rows and 12 steps. Both readings agree in every number and
  sign. The wild-type values the papers print come from earlier work and are not entered; the human ones equal
  T0078 (S037). S050 prints F32L parameters that cannot both be right, and S048 and S050 print their Arrhenius
  equations with the opposite sign; see `curation/2026-11-08_second_reading_S046-S050/`.

## 2026-11-08 18:06
- `README.md` links *tunnelling informatics* to its definition page,
  https://sectio-aurea-q.github.io/tunnelling-informatics.html. No data changed.

## 2026-11-08 17:13
- S041–S045 entered and read twice (block 1 of the second reading list, thymidylate synthase): the proton
  abstraction of E. coli TS (wild type H/T and D/T, Y94F, Y209W, R166K) and the hydride transfer and proton
  abstraction of human TS: 7 temperature series, all `verified`, with 2 new enzyme rows and 4 steps. Both readings
  agree in every number and sign. The second reading also entered the single KIEs of S045 Table 2 and one value
  from its text; they are left out, since the paper states no temperature for them. See
  `curation/2026-11-08_second_reading_S041-S045/`.

## 2026-11-08 15:02
- S039–S040 entered and read twice: E. coli thymidylate synthase Y209W (intrinsic H/T Arrhenius parameters of the
  hydride transfer, 5–35 °C) and the wild type with 50 mM MgCl2 (Dkcat and intrinsic Dk at 25 °C, intrinsic H/T
  Arrhenius parameters): 2 isotope effects and 2 temperature series, all `verified`, with 1 new enzyme variant and
  2 steps. Both readings agree in every number; they differ only in whether the Dkcat with Mg2+, which the source
  finds equal to the intrinsic KIE, is `observed` or `intrinsic` (kept `observed`). The wild-type row now names the
  PDB entries of S040. See `curation/2026-11-08_second_reading_S039-S040/`.

## 2026-11-08 02:54
- S034–S038 entered and read twice: E. coli DHFR distal and double mutants (W133F, F125M, G121V/F125M, M42W/F125M,
  I14A/G121V; intrinsic H/T Arrhenius parameters), E. coli DHFR at pH 7.0 and the humanized mutants N23PP and
  N23PP/G51PEKN, native and heavy human DHFR, and soybean LOX-1 with ten variants (Dkcat and Dkcat/Km at 10 and
  40 °C, solvent isotope effects): 56 isotope effects and 9 temperature series, all `verified`, with 19 new enzyme
  variants and 19 steps. Both readings agree in every number and category. The second reading added the PDB entry
  4GH8 of N23PP/G51PEKN and seven wild-type entries of soybean LOX-1. SCHEMA.md: heavy-enzyme effects are not
  entered. See `curation/2026-11-07_second_reading_S034-S038/`.

## 2026-11-07 21:54
- S029–S033 entered and read twice: morphinone reductase at 1 bar and 2 kbar (Eyring series under pressure), the
  glucose dehydrogenase of Bacillus megaterium (commercial enzyme, no accession), ht-ADH W87F, W87L, W87A and Y25A
  and ps-ADH A25Y (Dkcat from 5 to 52 °C), half-heavy and heavy formate dehydrogenase (intrinsic H/T ΔEa) and four
  plant lipoxygenases, among them a wild-type row for soybean LOX-1: 28 isotope effects and 9 temperature series,
  all `verified`, with 12 new enzyme variants and 12 steps. The second reading added the D(kcat/KM) of soybean LOX-1,
  removed a pH the source does not state for S031 and set the range of the BmGDH series. `MR_PSEPU_WT` gains the PDB
  entries 1GWJ and 2R14, and the acceptor of its reductive half-reaction becomes FMN N5, as S029 names it.
  SCHEMA.md: conventions for EC numbers and isotope-labelled proteins written down.
  See `curation/2026-11-07_second_reading_S029-S033/`.

## 2026-11-07 21:01
- S024–S028 entered and read twice: nitroalkane oxidase (Fusarium oxysporum; proton abstraction from nitroethane),
  the aromatic amino acid hydroxylases (rat PheH and Δ117PheH, rat TyrH, rabbit TrpH102–416; benzylic H-atom
  abstraction, intrinsic primary and α-secondary effects), formate dehydrogenase (Candida boidinii; intrinsic H/T,
  H/D and D/T temperature dependence), the cyanobacterial lipoxygenase NspLOX (wild type, I219A) and soybean
  lipoxygenase-1 L546A/L754A at six temperatures: 25 isotope effects and 11 temperature series, all `verified`, with
  8 new enzyme variants and 8 steps. After the second reading the CD3 isotope effects of S025 count as
  `noncompetitive`, and rat PheH and TyrH list only PDB entries of the same construct; a later paper of the same group
  shows that S026 used a commercial FDH of unknown sequence, so no PDB entry is assigned. SCHEMA.md: conventions for
  truncated constructs written down. See `curation/2026-11-07_second_reading_S024-S028/`.

## 2026-11-07 20:02
- S019–S023 entered and read twice: E. coli DHFR (wild type, G121V; pre-steady state and pH 9.5), E. coli
  thymidylate synthase (wild type, Y94F; proton abstraction and hydride transfer), glutamate mutase (GlmES fusion;
  H-atom transfer), four protochlorophyllide oxidoreductases (hydride transfer and solvent isotope effects) and
  phosphite dehydrogenase (17X, T104S, T104A, T104G): 45 isotope effects and 24 temperature series, all
  `verified`, with 12 new enzyme variants and 17 steps. The second reading corrected the organism of the glutamate
  mutase (Clostridium tetanomorphum) and added PDB entries of the PORs and of 17X-PTDH. SCHEMA.md: conventions for
  `quantity` of intrinsic values, intramolecular competition and wild-type PDB entries written down.
  See `curation/2026-11-07_second_reading_S019-S023/`.

## 2026-11-07 18:43
- S014–S018 entered and read twice: five open-access papers on E. coli DHFR (M42W; I14V, I14G), soybean
  lipoxygenase-1 (L546A/I553A; L546A/L754A) and ht-ADH (L176V, L176A, L176G, L176Δ, V260A): 8 isotope effects and
  11 temperature series, all `verified`, with 10 new enzyme variants and their steps. The second reading found the
  PDB entries 4QLG and 4QLF of I14V and I14G, which the first reading had missed.
  See `curation/2026-11-07_second_reading_S014-S018/`.

## 2026-11-07 13:41
- Second check of 7 enzyme rows (`ai-2`): UniProt, EC, organism and variant agree in all 7; `SLO1_SOYBN_I553G` gains
  PDB 5TQP; notes on the TMADH residue numbering and the E. coli strain. `MR_PSEPU_WT` and `PETNR_ENTCL_WT` stay
  `single` until a person checks them. SCHEMA.md: rules for `variant` and `pdb` made precise.
  See `curation/2026-11-07_second_check_enzymes/`.

## 2026-11-07 12:45
- S013 (Wang et al. 2006, E. coli DHFR G121V) entered and read twice: 5 isotope effects and 3 temperature series,
  all `verified`. See `curation/2026-11-07_second_reading_S013/`.

## 2026-11-06
- Database set up: schema, curation rules, validator, licences, reading list.
- S002, S006, S007 and S009 entered and read twice: 20 isotope effects and 12 temperature series, all `verified`.
  See `curation/2026-11-06_second_reading/`.
