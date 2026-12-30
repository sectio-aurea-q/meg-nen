# MEG-NEN

A curated database of measured hydrogen isotope effects in enzymes: kinetic isotope effects
and their temperature dependence, each value traced to the table or page of its primary
source. It is the data basis of
[tunnelling informatics](https://sectio-aurea-q.github.io/tunnelling-informatics.html):
deciding from open data and stated rules what the measurements say about hydrogen tunnelling
in enzymes.

**Status:** usable now and still growing. Every row passes the validation script on each change, and 860 of
the 864 isotope effects are verified by two readings. There is no numbered release yet: if you use the data, give
the date or the commit you used. The data note, in all its versions, is
[doi:10.5281/zenodo.24116484](https://doi.org/10.5281/zenodo.24116484); version 1 describes the state of
10 November 2026.

## At a glance

State of 30 December 2026. `python3 tools/summary.py` prints the current figures.

| | number | detail |
|---|---|---|
| enzyme entries | 153 | 52 wild type, 101 variants and other forms (mutants, isotopically heavy enzymes, glycoforms) |
| hydrogen-transfer steps | 194 | 87 hydride, 39 hydrogen atom, 29 proton-coupled electron transfer, 30 proton, 9 not assigned |
| isotope effects at one temperature | 864 | 662 H/D, 106 H/T, 96 D/T; 779 primary, 47 secondary, 33 solvent, 5 other; 721 observed, 143 intrinsic; 0 to 80 °C; 1 entered as the reciprocal of a printed heavy/light ratio (rule 17) |
| temperature series | 222 | 140 H/D, 55 H/T, 27 D/T; isotope effect on the Arrhenius prefactor and difference of activation energies |
| rate constants | 465 | light and heavy isotope at one temperature |
| primary sources | 83 | each value with DOI, place in the source and the number as printed |

Among the enzymes: soybean and other lipoxygenases, dihydrofolate reductases, thymidylate synthases, alcohol
dehydrogenases, morphinone and PETN reductase, aromatic amine and methylamine dehydrogenase, cytochromes P450,
aromatic amino acid hydroxylases, formate dehydrogenase, glucose, choline, galactose and aryl-alcohol oxidase,
copper amine oxidase, monoamine oxidase B, peptidylglycine monooxygenase, ferredoxin-NADP+ reductases, triosephosphate isomerase, phosphoglucoisomerase, methylmalonyl-CoA mutase.

## Contents

| path | content |
|---|---|
| `data/enzymes.csv` | enzymes and variants |
| `data/steps.csv` | hydrogen-transfer steps |
| `data/measurements.csv` | isotope effects at one temperature |
| `data/temperature.csv` | temperature series (Arrhenius parameters) |
| `data/rates.csv` | rate constants of the light and the heavy isotope at one temperature (since 12 November 2026) |
| `sources/` | reading list with checked DOIs |
| `curation/` | provenance log: each second reading, the comparison of both readings and the decisions taken; the sample check (see `curation/README.md`) |
| `SOURCE_INCONSISTENCIES.md` | inconsistencies found inside the primary sources while reading them, and how the collection handles each |
| `CHANGELOG.md` | what changed, with date and time |
| `TIMESTAMPS.md` | the digest and Bitcoin block of each stamped working archive |
| `seed/` | the old, unchecked MEG-APSU table, used only to find papers; not part of the data |
| `CITATION.cff` | how to cite |
| `tools/validate.py` | checks every row |
| `tools/summary.py` | prints what the collection contains at the moment |
| `examples/quickstart.py` | loads the tables and answers two example questions |

`SCHEMA.md` describes every field, `CURATION.md` how a value gets in.

## How to use

**Get the data.** On GitHub: *Code → Download ZIP*, or

```
git clone https://github.com/sectio-aurea-q/meg-nen.git
```

The five tables in `data/` are plain CSV files (UTF-8, comma-separated). They open in any spreadsheet program; in
Excel use *Data → From Text/CSV* so that commas and special characters are read correctly. Nothing needs to be
installed to read them.

**How the tables fit together.** An isotope effect (`measurements.csv`), a temperature series (`temperature.csv`)
and a rate constant (`rates.csv`) each belong to a step through `step_id`; a step (`steps.csv`) belongs to an
enzyme or variant through `enzyme_id` (`enzymes.csv`). `SCHEMA.md` explains every column.

**In Python** (needs pandas):

```python
import pandas as pd

enzymes = pd.read_csv("data/enzymes.csv")
steps = pd.read_csv("data/steps.csv")
measurements = pd.read_csv("data/measurements.csv")

kie = measurements.merge(steps, on="step_id", suffixes=("", "_step")).merge(
    enzymes, on="enzyme_id", suffixes=("", "_enzyme"))

# Primary H/D effects of wild-type E. coli dihydrofolate reductase near 25 °C
q = kie[(kie.enzyme_id == "DHFR_ECOLI_WT") & (kie.kie_type == "primary")
        & (kie.isotopes == "H/D") & kie.temperature_K.between(296, 300)]
print(q[["meas_id", "kind", "quantity", "value", "error", "temperature_K", "pH", "doi"]])
```

```
meas_id      kind        quantity  value  error  temperature_K   pH                       doi
  M0034  observed single_turnover   2.70   0.20         298.15  7.0        10.1042/bj20051464
  M0037  observed            kcat   2.72   0.10         298.15  9.5        10.1042/bj20051464
  M0194  observed            kcat   2.50   0.40         298.15  9.0         10.1021/ja501936d
  M0195  observed            kcat   1.18   0.07         298.15  7.0         10.1021/ja501936d
  M0198  observed single_turnover   3.20   0.10         298.15  7.0         10.1021/ja501936d
  M0212  observed single_turnover   2.96    NaN         298.15  9.0  10.1021/acs.jpcb.2c05112
  M0286 intrinsic         kcat/KM   3.50   0.20         298.15  9.0         10.1021/ja031683w
```

`examples/quickstart.py` runs this and a second question (how the temperature dependence of the intrinsic effect
changes across the variants of the same enzyme).

**Before you compare numbers, look at four columns.** `kind` says whether an effect is observed or intrinsic;
`quantity` whether it was measured on kcat, on kcat/KM or in a single turnover; `kie_type` whether it is primary,
secondary or a solvent effect; `value_origin` whether the number is a measured ratio, was corrected, was combined from other
effects, comes from the fit of a temperature series or was extrapolated. Effects that differ in these are not the same quantity. A row with a `printed_ratio` was printed by its source heavy over light and is entered as the reciprocal (CURATION.md rule 17); leave such rows out with one filter if you want printed numbers only. Conditions (`pH`, `temperature_K`, `conditions`) are
given as the source states them.

**Check a number yourself.** Every row carries `doi`, `location` (table, figure caption or page) and `as_printed`
(the number as the source prints it). `curation/` holds both readings and their comparison for every source.

**Found an error or a missing paper?** Please open an issue on GitHub or write to meg.depth@proton.me. Corrections
are recorded in `CHANGELOG.md` with the name of the person who found them, if they wish.

## Principles

- Every number carries its DOI, its place in the source and the number as printed.
- Two readings, the second blind to the first, before a value counts as verified. Both are
  machine readings by the same model; blind is not independent (see `CURATION.md`, rule 2).
- A person checks a random sample of at least 10 % of the verified rows before a release. A first check of
  a sample of 47 rows, on 10 and 11 November 2026, found no discrepancy, but only 11 of the rows have a
  row-by-row record of the person's comparison; it will be repeated with every row recorded before a numbered
  release. What it covered and what it did not is in `curation/2026-11-11_person_check/report.md`.
- Whether a step counts as tunnelling is not stored and not computed here (`CURATION.md`, rule 7).

## Check

```
python3 tools/validate.py
```

## Not part of the data

`seed/` holds the old, unchecked MEG-APSU table. It only said which papers to read; none of its numbers
enters `data/` without being read again in the source, and its own figures are not checked against any
source. It is kept in this repository only to show where the reading list came from: it is not part of
the data, `tools/validate.py` does not read it, and its numbers should not be used or cited. The reading
list that replaced it, with checked DOIs, is `sources/first_sources.csv`.

## Related work

- L. Dong, *kie-identifiability*: data, code and verification suite on what competitive H/T and D/T isotope
  effects identify about enzymatic hydrogen transfer (247 matched H/T and D/T pairs from published sources; not yet
  peer-reviewed as of November 2026). Zenodo, [doi:10.5281/zenodo.21913975](https://doi.org/10.5281/zenodo.21913975);
  [github.com/ProfessorDong/kie-identifiability](https://github.com/ProfessorDong/kie-identifiability). Its scope is
  competitive tritium designs and the Swain–Schaad relation; MEG-NEN covers H/D, H/T and D/T effects on rate
  constants and Arrhenius parameters and rate constants of both isotopes. Values are not taken from it: every value
  in MEG-NEN is read from its primary source (CURATION.md, rule 6).

## License

Curation (`data/`, `sources/`, `curation/` and the documentation): CC BY 4.0, see
[`data/LICENSE.md`](data/LICENSE.md). The wording quoted from the primary sources in `as_printed`,
`notes` and `conditions` is excluded and stays with its rightsholders.
Code (`tools/`): AGPL-3.0, as MEG-APSU, see [`LICENSE`](LICENSE).

## How to cite

Sabrina Hackfort (MEG), *MEG-NEN: a curated database of measured hydrogen isotope effects in enzymes — data
note and status*, Zenodo, 2026, [doi:10.5281/zenodo.24116484](https://doi.org/10.5281/zenodo.24116484)
(all versions; give the version you used).
Please cite the primary sources of the values you use as well. See `CITATION.cff`.

## Author

Sabrina Hackfort (MEG)
