# Rule 17 (printed heavy-over-light ratios) — record of its adoption, 30 December 2026

## Occasion
Source S084 (Malaisse, Malaisse-Lagae, Liemans, Ottinger, Willem, Mol. Cell. Biochem. 93 (1990) 153–165,
doi:10.1007/BF00226187), read on 30 December 2026 in two readings, the second blind. Both readings found that the
source prints its deuterium effect on the maximal velocity of yeast phosphoglucoisomerase only heavy over light
("38% of that found with the hydrogen-containing ester", p. 156; relative Vmax 0.38, Table 2; 37 °C, pH 7.8), and both
entered no row under rules 1–16. The two readings as they stood before the rule are in `curation/2026-12-30_S084/`.

## Files
- `rule17_draft.md`: the draft as given to the reviewers.
- `rule17_adopted.md`: the text adopted and placed in `CURATION.md`.
- this file: summary of the two reviews, decisions taken on them, the search of earlier records, and the list of
  rows entered under the rule.

The rule was drafted by the model on the author's behalf (rule 3) after the author had decided that such values
should be admitted. It was reviewed by two further instances of the model, each given the draft, `CURATION.md`,
`SCHEMA.md` and the second reading of S084, and neither given the other's review. These are machine reviews, not a
check by a person.

## Review A (consistency of the rules)
Verdict: adopt with changes. Required: admissibility to be purely a matter of direction, with no scope of its own
(the draft's exclusion of velocities at one substrate concentration was fitted to the second candidate of S084); a
clause that the direction is established from the source before entry, as rule 10 does for the sign of dEa; a clause
for sources that print both directions; explicit exclusions (ratios in words, decreases, bounds, zero); the reciprocal
to four significant figures as in rule 10, because rounding to the printed figures is not invertible (0.96 to 0.99
would all give 1.0) and is undefined for one-figure ratios; the error as printed error divided by the square of the
ratio, to two figures; marking in a structured field holding the printed ratio (`printed_ratio`) instead of the
beginning of `notes`, which collides with the opening that rule 4a requires, and not in `value_origin`, which records
what the source did; a validator check on value × ratio within 0.001; amendments to rule 4 and SCHEMA.md; "blind to
each other" instead of "independently" (rule 2); a search of the earlier records; the rule to be committed before the
row; the S084 row to be held at `single` until a person has checked the printed ratio.

## Review B (use of the data)
Verdict: adopt with changes. Such values belong in the collection as a marked class: excluding sources that print
heavy as a percentage of light would bias the collection towards sources that report large effects as kH/kD. Required:
one significant figure more than printed (the same defect of the draft's rounding, shown on all two-figure ratios);
the asymmetric bounds of the reciprocal in `notes`; condition (a) to say that the measurement, not the table heading,
decides the quantity (Table 2 of S084 lists a velocity at one concentration under "Vmax (relative)"); a machine-readable
mark in a column of its own (proposed: `value_conversion`), not in `value_origin`; the scope limited to
`measurements.csv`; a statement about earlier sources; the sentence likening the reciprocal to rule 10 to be replaced
by one that names the difference (not linear); a list of the rows entered under the rule saying for each whether its
value was known when the rule was written; such rows not to be added to any part of a split made before the date of
the rule.

## Decisions on the reviews
- Where the two agreed, their wording was merged. Rounding: four significant figures, or one more than printed where
  that is more (review A; it contains the convention of review B for ratios of up to three figures).
- Marking: `printed_ratio` (review A) was preferred to `value_conversion` (review B), because one field then serves as
  the filter, as the validator's input and as the record from which `value` can be recomputed.
- The exclusion of velocities at a single substrate concentration was removed from the rule (review A); the sentence
  that the measurement decides the quantity was kept (review B). Whether such a velocity ratio can be entered under
  `quantity` `other` is a question of rules 1–16 and is the same for both directions.
- The S084 row is to be held at `single` until a person has checked the printed 38 % and 0.38 against the pages.

## Search of the earlier records
On 30 December 2026 the Markdown records under `curation/` up to S083 were searched by keyword (case-insensitive:
"% of that", "% of the rate / value / velocity / wild / control", "percent of that", "heavy over light", "kD/kH",
"k_D/k_H", "D/H ratio", "as a fraction of the light / protio / unlabel", "relative rate / velocity / vmax",
"reciprocal", "inverse of the"). It is a search of the records, not a re-reading of the sources, and finds only what a
reading wrote down.
- One hit of the kind the rule covers: S068 (Hanzlik and Ling 1990), relative rate constants with kHHH = 1.000
  (kDHH 0.217 ± 0.022, kDHD 0.183 ± 0.012, kDDD 0.144 ± 0.012), noted by the second reading in
  `2026-11-16_fernleihe_S003-S005_S066-S070/reading_2B/report.md`. The source was not entered because it states no
  temperature (rule 11); rule 17 does not change that.
- The other hits are not ratios of this kind ("reciprocal of 8–9" as a hypothetical value in S029–S033; partition and
  fractionation parameters in S085).

## Commits
The rule, the column `printed_ratio` and this record entered the repository in commit 9e2ec03 of 30 December 2026. The
message of that commit names source S085 by mistake; its content is the rule. The first row under the rule follows in
a later commit.

## Rows entered under rule 17
None at the time the rule was adopted.

| meas_id | source | printed ratio | value | entered | value known before the rule was written |
|---|---|---|---|---|---|
| M0860 | S084 | 0.38 (38 %) | 2.632 | 30 December 2026, in a commit after that of the rule | yes |
