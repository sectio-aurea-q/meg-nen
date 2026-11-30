# Break temperature for S010 — 30 November 2026

Rows: T0159–T0164 (ht-ADH wild type, benzyl alcohol; Kohen et al. 1999, doi:10.1038/20981).

The source fits two temperature regimes separately: Table 1 (competitive H/T and D/T) and Table 2 (noncompetitive
H/D) each print one column for 5–30 °C and one for 30–65 °C. The second reading of 10 November 2026
(`curation/2026-11-10_second_reading_S001_S008_S010-S012/reading2_temperature.csv`) records for all six rows that
"the paper fits the two temperature regimes separately (break near 30 °C)".

The rule 13 coding of 16 November 2026 was done from the rows alone. The rows gave the two ranges but did not say
that the source fits a break, so both coders left `T_break_K` and `branch` empty and noted "ranges split at 303 K
but no break stated". An analysis of the collection on 30 November 2026 pointed to these rows.

Change: `T_break_K` = 303.15 for all six rows; `branch` = `low` for the 5–30 °C rows (T0159, T0160, T0163) and
`high` for the 30–65 °C rows (T0161, T0162, T0164). A sentence saying so was added to `notes`. No value, error or
other field changed. `tools/validate.py` passes.

Broken plots in the collection: 27 series (before: 21).
