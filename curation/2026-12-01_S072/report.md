# S072 — Basran et al. 2001, aromatic amine dehydrogenase and methylamine dehydrogenase — 1 December 2026

Source: Basran, Patel, Sutcliffe, Scrutton, J. Biol. Chem. 276 (2001) 6234–6242, doi:10.1074/jbc.M008141200.
File read: the publisher PDF (9 pages, 491,865 bytes, SHA-256
d9f3e80cb84744d7a16fbebfd0177146b390c49f7483056d92a16167e5c3eaab).

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). Table I and the figure legends were checked on page images in both readings.

## Comparison
- 4 isotope effects (Table I: AADH with dopamine, benzylamine and tryptamine; MADH with ethanolamine): value, error,
  error type, temperature, quantity, kind, value_origin and heavy_other agree in every row.
- 3 temperature series (Eyring; dopamine, benzylamine, ethanolamine): A′H:A′D and its error agree; ranges and numbers of
  temperatures are not printed in either reading.
- The step identifiers differed in spelling only; reading 1's are used.

## Differences and how they were settled
1. `dEa_kcal` of the benzylamine and ethanolamine series. Reading 1 formed the difference of the two printed ΔH‡ values,
   reading 2 left the field empty. Settled for empty: the source prints no ΔΔH‡ for these series, rule 4 enters nothing
   that is formed in curating, and T0169 was treated the same way. Both ΔH‡ values stay in `as_printed` and `notes`.
   The dopamine series keeps dEa, because the text prints ΔΔH‡ = 0.7 ± 1.5 kJ/mol (p. 6236).

## Held for a person
The tryptamine value (M0750) stays `single`: the supplier's name "tryptamine-β,β-d2" may denote the carbon next to the
ring rather than the one whose C–H bond breaks. Both readings entered it as a primary effect, as the source treats it.

## Not entered
The methylamine column of Table I ("Data taken from Ref. 8", S004; rule 1); the tryptamine temperature series
(deuterated substrate only); limiting rate constants (one temperature each; rule 4b); dissociation constants; the
semiclassical limit of 7.

## Noted inside the source
The dopamine KIE is printed as 12.9 in Table I and the abstract and as 12.8 once on p. 6237; klim(C-D) of dopamine is
10.3 ± 0.07 in Table I and 10.3 ± 0.1 in the Fig. 2 legend. For benzylamine the printed A′H:A′D and ΔH‡ reproduce the
KIE only with the C-H and C-D labels swapped. For ethanolamine the Fig. 6 legend names Eq. 3 and the methods Eq. 2.

AADH belongs to the families set aside on 30 November 2026 as test material for analyses of the collection; that
designation is kept outside this repository and does not change any row.
