# Coding the oxygen field (MEG-NEN, rule 15, 7 December 2026)

Many enzymes in MEG-NEN use molecular oxygen as their second substrate (oxidases). Whether a value was measured
at saturating oxygen, at a fixed lower oxygen concentration, in air, or with no oxygen at all decides whether two
numbers belong together: at low oxygen a reverse commitment can lower an observed isotope effect.

For each row in hits.json decide the value of the new field `oxygen`, **from the row's own text only**
(`conditions`, `notes`, `location`, `quantity`). Do not use outside knowledge and do not guess.

Allowed values:
- `saturating` — the row says the value is at saturating oxygen, oxygen-saturated buffer, or extrapolated/fitted
  to infinite oxygen concentration (kinetic parameters obtained by varying both substrate and oxygen and fitting
  a two-substrate equation count as `saturating` only if the row says so or says the parameters are at saturating
  or infinite oxygen).
- a number in mM — the row states one fixed oxygen concentration for this value (convert µM to mM: 250 µM → 0.25).
  If the row says "about"/"approximately", prefix `~` (e.g. `~0.25`).
- `air` — the row says air-saturated or atmospheric oxygen and gives no number.
- `anaerobic` — the value comes from a measurement without oxygen (anaerobic stopped-flow of a reductive
  half-reaction, deoxygenated solutions).
- `nd` — the row mentions oxygen but its text does not allow one of the above decisions (for example oxygen
  merely named as a product or co-substrate without a condition, or conflicting statements).
- empty — the hit is only incidental (the word matched but says nothing about the oxygen condition of this value,
  e.g. "oxygen atom", "oxygen of the substrate", a name like "oxygen electrode" used only to name the method without
  a concentration). Note: a measurement monitored with an oxygen electrode in air-equilibrated buffer with no
  further statement is `air` only if the row says air/atmospheric; otherwise `nd`.

Write a CSV with header `table,id,oxygen,reason` (reason: a few words, quoting the deciding phrase) to the output
path you were given. One line per row of hits.json, same order. Do not look at any other coder's output.
