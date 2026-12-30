17. **Printed heavy-over-light ratios (rule added on 30 December 2026).** Some sources print an isotope effect only the
   other way round: the rate with the heavy isotope as a fraction or a percentage of the rate with the light one.
   `value` is light over heavy throughout, so until this date such a number was not entered. From now on it is entered
   as its reciprocal, on these conditions.
   (a) The source prints, in digits, the ratio heavy over light — a decimal fraction, a percentage, or a relative value
   in a table in which the light isotope is set to 1 or 100 — and the same number printed light over heavy would be
   entered under rules 1–16. The rule changes the direction of a ratio and nothing else: it admits no quantity, method
   or condition that the other rules would not admit, and excludes none that they admit. What the quantity is, is
   decided by how the source measured it and not by the heading under which it prints the number. A `kcat` ratio is
   taken from a ratio of maximal velocities only where the source states the same enzyme concentration for both
   isotopes.
   (b) The direction is established before the value is entered, from the source's own words, definition or table
   heading, and `notes` name the place; the size of the number is not evidence of its direction, and a ratio whose
   direction the source does not fix is not entered. Ratios above 1 (inverse effects) are covered and give a `value`
   below 1.
   (c) The rule applies only where the source prints no light-over-heavy number for the same measurement; where it
   prints both, the light-over-heavy number is entered and the other is named in `notes`.
   (d) Not entered under this rule: a ratio that the curator would have to form from two printed numbers; a ratio that
   the source averages over differing conditions; a ratio given in words ("half", "four times lower"); a decrease
   ("lower by 38 %"), which would need a subtraction first; a range, a bound or zero; a rounded statement that no
   effect was found; and a share of product, of label or of radioactivity that follows one of several paths (partition,
   intramolecular transfer, exchange).
   (e) `value` is the reciprocal of the printed ratio, given to four significant figures, or to one more than the
   printed ratio has where that is more (0.87 gives 1.149). As in rule 10, the digits beyond those of the source carry
   no information; they are kept so that the printed ratio can be recovered from the row. Where the source prints an
   error of the ratio, `error` is that error divided by the square of the printed ratio, both taken as fractions, given
   to two significant figures; `error_type` is that of the printed error, and `notes` say that the error is propagated
   to first order and give the reciprocals of the two bounds, because the error of a reciprocal is not symmetric.
   Where the source prints no error, `error` is empty and `error_type` is `none`, and `notes` give the interval that
   the printed rounding allows. A row without an error is not more precise than its printed ratio.
   (f) `printed_ratio` holds the printed heavy-over-light ratio as a decimal fraction (38 % is 0.38) and is empty in
   every other row; `as_printed` holds the number as the source prints it, with its percent sign and its ± where it
   has them. `notes` contain the words `reciprocal of a printed heavy/light ratio (rule 17)`; in a row from supporting
   information they follow the opening that rule 4a requires. `value_origin` is coded as for any other value: it says
   how the source obtained the number, not in which direction it printed it.
   The rule applies to `value` in `measurements.csv` only; `AH_AX` in `temperature.csv` and the rate constants in
   `rates.csv` are not touched by it. Taking the reciprocal converts one printed number and combines no two; on the
   logarithmic scale it is a change of sign, as for `dEa_kcal` in rule 10. Unlike the conversions of rule 10 it is not
   linear: it produces digits the source did not print and an error that is not symmetric. The arithmetic this rule
   allows is reading a percentage as hundredths, the reciprocal, and the error formula above; nothing else.
   Rows entered under this rule are counted separately in every summary of the collection, so that the effect of the
   rule on any analysis can be shown, and are listed by `meas_id` in `curation/2026-12-30_rule17/`, which says for each
   row whether its value was known before the rule was written. They are not added to any part of a split of the
   collection made before 30 December 2026.
   The rule was added on the occasion of source S084 (Malaisse et al. 1990). Both readings of that source, blind to
   each other and made by the same model (rule 2), had found that it prints the deuterium effect on the maximal
   velocity only as 38 % (relative Vmax 0.38). The ratio, its reciprocal and a second candidate of the same source (a
   tritium ratio) were therefore known when the rule and its rounding were written. The rule was drafted by the model
   on the author's behalf and reviewed by two further instances of the model before adoption, not by a person; the
   draft, a summary of both reviews and the adopted text are in `curation/2026-12-30_rule17/`. The rule was adopted before any row
   was entered under it. The records in `curation/` of the sources read before were searched by keyword for
   heavy-over-light ratios that had not been entered; the search and its result are in the same folder. It was not a
   re-reading of the sources.
   `tools/validate.py` checks, for every row with a `printed_ratio`, that `value` times `printed_ratio` differs from 1
   by no more than 0.001 and that `notes` carry the words above, and, for every other row, that `notes` do not carry
   them.
