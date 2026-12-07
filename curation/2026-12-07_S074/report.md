# S074 — Chowdhury and Banerjee 2000, methylmalonyl-CoA mutase — 7 December 2026

Source: Chowdhury, Banerjee, J. Am. Chem. Soc. 122 (2000) 5417–5418, doi:10.1021/ja994302g.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 7 December 2026, one photo
per page (`S074_Chowdhury2000_JACS_p5417.jpg`, 796,438 bytes, SHA-256
8485ef57d19e1eab80f778b46f793881e334312d66e792fd5a1a8f2afb3b25c2; `S074_Chowdhury2000_JACS_p5418.jpg`, 590,281 bytes,
SHA-256 a687ea6966bf36cc7a0e3f1bd9c6e46efa0c928e3c0ea37badbce4b0d87ba893). The article has two pages; both are complete
in the photos. No supporting information was in hand.

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>`; its values and decisions are
as delivered.

## Comparison
- 6 isotope effects (Table 1, k+2H/k+2D at 5, 10, 12, 15, 18 and 20 °C): value, temperature, pH, quantity, method,
  kind, error type, heavy_other and value_origin agree in every row.
- 6 rate constants of the deuterated substrate (Table 1, k+2D): value, temperature, unit and isotope agree.
- 1 temperature series (AH/AD 0.078 ± 0.009, Ea(D) − Ea(H) 3.41 ± 0.07 kcal/mol, 5–20 °C): values, errors, sign and
  range agree.
- Enzyme and step: same ids, UniProt accessions, EC number, donor and transfer; both readings left `pdb` empty.
- Both readings left out the k+2H rate constants (rule 1) and the kobs column (see below).

## Differences and how they were settled
1. Reading 2 entered the activation enthalpy difference printed in the text (ΔH‡D − ΔH‡H = 5.9 kcal/mol) as a second
   series T0187; reading 1 kept it in the notes. It is not entered: the source prints it with no pre-factor, range or
   error, as a single number derived from the same data as T0186, and it contradicts the 3.41 kcal/mol of that series
   (both readings found it irreproducible from anything printed). It stands in the notes of T0186, as the single ΔH‡ of
   S073 do.
2. `substrate`: reading 2's "methylmalonyl-CoA" is used, the name as printed; the notes of the step say that the source
   uses the racemate and counts the (R)-isomer as the substrate.
3. `acceptor`: reading 2's wording is used, as for the glutamate mutase step already in the collection.
4. `as_printed` of the rate constants with the unit (reading 2), as the schema asks; `location` of T0186 from reading 2.
5. Notes of M0757 (10 °C): reading 2 showed that no k+2D that rounds to 1.4 gives the printed 43.1 from 64.6; the notes
   say so. Reading 1 had attributed the difference to rounding. The value is entered as printed.

## Not entered
- The k+2H column of Table 1: the legend of Fig. 2 says these values had been determined previously (ref. 6a of the
  source, Chowdhury and Banerjee, Biochemistry 2000); rule 1. The isotope effects formed from them in this paper are
  entered, with the credit in `notes`.
- The kobs column of Table 1: an observed rate constant that includes the reformation of AdoCbl (eq 1), not the rate
  constant of the hydrogen-transfer step; footnote a also leaves its isotope unclear (rule 4b asks for it).
- The estimate of at least 20 at 25 °C (attributed to ref. 4) and the semiclassical limits (ref. 5).
- Values that stand only in Figs. 1 and 2, including the deuterium rate constants above 20 °C (rule 4).

## Noted inside the source
- The printed AH/AD and Ea difference give 37.3 at 5 °C and 27.2 at 20 °C against the printed 49.9 and 35.6, about
  25 % lower; `tools/validate.py` accepts the pair within its factor of three.
- The Results text reads as if both isotopes were measured in this study (5–37 °C and 5–20 °C); the legend of Fig. 2
  and footnote b of Table 1 assign the protiated data to ref. 6a. Both readings followed the explicit attribution.
- Footnote 8: the isotope effects may be a lower limit. Entered as `observed` (rule 5).
- The decimal point of the 12 °C value is faint in the copy; 42.7 agrees with 82.8/1.9 within rounding.

Methylmalonyl-CoA mutase belongs to the families set aside on 30 November 2026 as test material for analyses of the
collection; that designation is kept outside this repository and does not change any row.
