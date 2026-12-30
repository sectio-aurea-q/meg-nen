17. **Printed heavy-over-light ratios (rule added on 30 December 2026).** Some sources print an isotope effect only the
   other way round: the rate with the heavy isotope as a fraction or a percentage of the rate with the light isotope
   ("the maximal velocity with the deuteriated substrate was 38% of that with the unlabelled one"). `value` is light
   over heavy throughout, so until this date such a number could not be entered and the measurement was lost. From now
   on it is entered as its reciprocal, on five conditions. (a) The source itself prints the heavy-over-light ratio, as
   a fraction or a percentage, of one and the same quantity (kcat or Vmax, kcat/KM, a single-turnover rate constant)
   measured for the light and the heavy isotope under the same conditions; a ratio that the curator would have to form
   from two printed numbers is not entered, and neither is a ratio of velocities at a single substrate concentration,
   of amounts or of specific radioactivities. (b) Every other rule applies unchanged, in particular rules 1, 5 and 11.
   (c) `as_printed` holds the number as the source prints it, with its percent sign where it has one. (d) `value` is
   the reciprocal, rounded to the number of significant figures of the printed ratio (0.38 gives 2.6). Where the
   source prints an error of the ratio, `error` is the same relative error applied to `value`, rounded to one
   significant figure, and `error_type` is that of the printed error; where it prints none, `error` is empty and
   `error_type` is `none`. (e) `notes` begin with `reciprocal of a printed heavy/light ratio (rule 17)`, and
   `value_origin` is coded as for any other value (a printed ratio of two measured quantities is `ratio`). Rows entered
   under this rule are counted separately in every summary of the collection, so that anyone can leave them out.
   The reciprocal is a change of notation of the same kind as the change of unit and of sign in rule 10; it is the
   only arithmetic this rule allows. The rule was added on the occasion of source S084 (Malaisse et al. 1990), after
   both readings of that source had found, independently, that it prints the deuterium effect on the maximal velocity
   only in this form; the number was therefore known when the rule was written. At the time the rule was added one row
   had been entered under it. `tools/validate.py` checks that a row whose `notes` begin in this way has an
   `as_printed` that is not the same number as `value`, and that `value` times the printed ratio lies between 0.9 and
   1.1.
