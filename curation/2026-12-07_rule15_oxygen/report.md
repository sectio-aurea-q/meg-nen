# Rule 15, oxygen — first coding — 7 December 2026

Why: the series of S076 (Fan and Gadda 2005, choline oxidase) were measured at saturating oxygen, its single values at
0.97, 0.25 and 0.07 mM oxygen. `tools/validate.py` paired them as if they belonged together, because no field held the
oxygen condition. Rule 15 adds the field `oxygen` to `measurements.csv`, `temperature.csv` and `rates.csv`, and the
validator now matches on it.

What was coded: every row whose `conditions` or `notes` match oxygen, O2, air-saturated, atmospheric or aerobic
(151 rows: 101 isotope effects, 28 temperature series, 22 rate constants). Two coders, blind to each other, coded each
row from its own text by `instructions.md` (`coder1.csv`, `coder2.csv`, one line per row with the deciding phrase). No
source was read again. Rows without such a mention stay empty.

Agreement: 147 of 151. The four differences, M0284, M0285, T0154 and T0155 ("ambient
atmosphere, corrected to O2 saturation where needed"), were `saturating` against `nd`; they are `nd`, because the text
does not say whether this value was corrected.

Points both coders decided the same way, noted for later readings:
- "under oxygen" without a concentration or "saturated" (MTEN, 28 rows): `nd`.
- bi-substrate fits varying alcohol and O2 that do not say saturating (AAO, 11 rows): `nd`.
- "oxygen at least 200 µM" (glucose oxidase, S075): `nd`, a lower bound is not one concentration.
- "ambient atmosphere (20.8 % O2)" (SI Table S2 of ja806354w): `air`; T0021 of the same paper is `nd` because its
  notes report the correction to O2 saturation, so the validator no longer pairs T0021 with those seven values.
- rows that only name an oxygen electrode as the method: empty.
- the methylmalonyl-CoA mutase rows (S074): `anaerobic`, as printed for the stopped-flow; that enzyme does not use
  oxygen, the field records the condition only.

Result after coding: measurements `nd` 43, `anaerobic` 30, `air` 23, `~0.25` 2, `~0.237` 1, empty 667; temperature
`anaerobic` 15, `nd` 7, `air` 3, `~0.237` 1, empty 169; rates `air` 16, `anaerobic` 6, empty 439 (before S076 is added).
The sign check compares 174 series/value pairs instead of 181, and 210 rate pairs instead of 211: the pairs dropped
are those whose two rows now carry different oxygen conditions (T0021 with M0679–M0692; M0026 with R0367 and R0368).
