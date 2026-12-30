# Schema

Five tables in `data/`, CSV, UTF-8. The unit of the database is one **hydrogen-transfer
step**: one enzyme variant, one substrate, one hydrogen moving from a donor atom to an
acceptor atom. Every isotope effect belongs to one step and comes from one primary source.

## `enzymes.csv`: one row per enzyme or variant

| field | meaning |
|---|---|
| `enzyme_id` | unique short id, e.g. `SLO1_SOYBN_WT` |
| `name` | name as used in the source |
| `ec` | EC number as UniProt gives it now, may be empty; a different number printed by the source goes into `notes` |
| `organism` | species |
| `uniprot` | UniProt accession |
| `variant` | `WT` or the mutation(s), e.g. `I553A`; several mutations joined by `/` (e.g. `G121V/M42W`), in the numbering of the source; a truncated construct as the source names it (e.g. `Δ117`, `102–416`); an isotope-labelled protein by its labels (e.g. `heavy (13C, 15N, 2H)`) |
| `pdb` | PDB entries of exactly this variant, separated by `;`; sequence differences that RCSB lists but the study did not engineer go into `notes`; for a wild type with very many entries the field stays empty and `notes` names the entries the source uses; entries of a shorter construct (a truncation or a single domain) are named in `notes`, not listed, while a missing initiator Met, tags or a removed transit peptide do not count |
| `status` | `verified`, `single` or `disputed` (see CURATION.md) |
| `notes` | free text |

## `steps.csv`: one row per hydrogen-transfer step

| field | meaning |
|---|---|
| `step_id` | unique id, e.g. `SLO1_SOYBN_WT_LA` |
| `enzyme_id` | refers to `enzymes.csv` |
| `substrate` | the hydrogen donor molecule, as named in the source |
| `donor` | the atom the hydrogen leaves, e.g. `linoleic acid C11` |
| `acceptor` | the atom the hydrogen goes to, e.g. `Fe(III)–OH oxygen` |
| `transfer` | `H_atom`, `hydride`, `proton`, `PCET` or `unknown`, as the source assigns it |
| `status`, `notes` | as above |

## `measurements.csv`: one isotope effect at one temperature

| field | meaning |
|---|---|
| `meas_id` | unique id, e.g. `M0001` |
| `step_id` | refers to `steps.csv` |
| `labelled_position` | where the heavy isotope sits, e.g. `C11, both H (11,11-d2)` |
| `kie_type` | `primary` (the transferred hydrogen), `secondary` (a hydrogen that is not transferred), `solvent` (D2O) or `other` |
| `isotopes` | `H/D`, `H/T` or `D/T`; effects of labelling the protein itself (heavy-enzyme effects) are not entered |
| `quantity` | the rate the effect is on: `kcat`, `kcat/KM`, `single_turnover` (a single-turnover or pre-steady-state rate constant) or `other`; an intrinsic value calculated from competitive kcat/KM KIEs (Northrop method) keeps `kcat/KM` |
| `method` | `noncompetitive` (light and heavy measured separately), `competitive` (both in one mixture, also intramolecular competition within one molecule) or `other` |
| `kind` | `intrinsic` when the source says so of that value, when the source reports it as corrected for the commitment to catalysis, or when it comes from a competitive measurement the source reports as yielding intrinsic effects; otherwise `observed`. See CURATION.md rule 5 |
| `value` | the isotope effect, light over heavy; where the source prints only heavy over light, the reciprocal under CURATION.md rule 17 |
| `error` | the ± value as printed, empty if none is given; in a row with a `printed_ratio`, the printed error propagated to `value` (CURATION.md rule 17) |
| `error_type` | what the ± is, as far as the collection has recorded it (CURATION.md rule 12): `sd` (standard deviation), `se` (standard error), `ci95` (95 % confidence interval), `other` (another stated meaning, named in `notes`), `conflicting` (the source gives two meanings), `not_stated` (the source, as read, does not say), `not_recorded` (the readings so far did not record it), `none` (no error printed) |
| `n_measurements` | number of measurements or independent experiments behind the value, as the source states it: a whole number, or with `>=` where the source says "at least"; empty if not stated or not recorded |
| `temperature_K` | in kelvin |
| `pH` | as a number |
| `conditions` | buffer and anything else the source states |
| `pressure_bar` | pressure in bar where the source states one (high-pressure studies); empty means ordinary pressure, none stated (CURATION.md rule 13) |
| `cosolvent` | added cosolvent or viscogen as `<name> <amount>`, e.g. `glycerol 30 %`; empty if none is stated |
| `heavy_other` | primary effects only: the number of non-transferred atom positions whose isotope differs between the light and the heavy reaction (0 for a single label at the transferred position, 1 for a dideuterated centre such as 11,11-d2 or intramolecular CH2D, 2 for CD3; hydrogen positions only, a remote 14C reporter is not counted; a substrate labelled in all its hydrogens is counted from its formula, 30 for perdeuterated linoleic acid); `nd` if the reading does not allow a count; empty for other effect types. The number counts positions: it says neither how large their contribution is nor its direction (in intramolecular competition the further deuterium is on the light path) |
| `heavy_solvent` | heavy water as the solvent of both the light and the heavy reaction, where the row says so: `D2O`, or `D2O <amount> %` for a mixture; empty means ordinary water, none stated. Empty also for `solvent` effects and for effects that change substrate and solvent together: there heavy water is the isotope substitution itself and stands in `labelled_position` (CURATION.md rule 13) |
| `oxygen` | the oxygen condition of the value, as the row states it (CURATION.md rule 15): `saturating` (saturating oxygen, or parameters at infinite oxygen), a fixed concentration in mM, with `~` where the source says about (e.g. `0.25`, `~0.237`), `air` (air-saturated or ambient, no number), `anaerobic` (no oxygen present), `nd` (oxygen is mentioned but the text does not allow a decision); empty where the row says nothing about oxygen |
| `value_origin` | how the source obtained the printed number (CURATION.md rule 14): `ratio` (the ratio of two quantities measured for the light and the heavy isotope, or a competitive measurement of both in one mixture; each quantity may come from a kinetic fit of the source's own data at that temperature), `corrected` (a measured ratio the source then corrected, for isotopic impurity, deuterium abundance, viscosity, iron content or a statistical factor), `combined` (calculated by the source from other isotope effects or kinetic parameters: Northrop method, Swain–Schaad relation, commitment correction, products of effects), `fit_T` (calculated from the fit of a temperature series and stated at one temperature), `extrapolated` (beyond the measured conditions), `nd` (the reading does not allow a decision). Where two apply, the later step counts; `fit_T` and `extrapolated` count over the others; the direction in which the source prints a ratio is not recorded here (`printed_ratio`) |
| `printed_ratio` | empty where `value` is the number the source prints; otherwise the heavy-over-light ratio the source prints, as a decimal fraction (38 % is 0.38), of which `value` is the reciprocal (CURATION.md rule 17, added on 30 December 2026) |
| `doi` | DOI of the primary source |
| `location` | where the number stands: a table with its row and column where it has them, otherwise the section of the running text, a figure legend, or a page: `Table 1`, `Fig. 3 legend`, `p. 1148`; a value from a table of the supporting information begins with `SI:`, e.g. `SI: Table S2, row 278 K` (CURATION.md rule 4a) |
| `as_printed` | the number exactly as printed, with its unit, at most 15 words |
| `extracted_by` | who read it first |
| `checked_by` | who read it a second time, without seeing the first reading |
| `status` | `verified`, `single` or `disputed` |
| `notes` | free text, e.g. whether `error` is a standard deviation or a standard error |

## `temperature.csv`: one temperature series, as fitted in the source

Isotope effects on the Arrhenius parameters. Fields that also occur in `measurements.csv`
mean the same.

| field | meaning |
|---|---|
| `temp_id` | unique id, e.g. `T0001` |
| `step_id`, `labelled_position`, `kie_type`, `isotopes`, `quantity`, `method`, `kind` | as above |
| `T_min_K`, `T_max_K` | measured range, in kelvin; both empty if the source does not state it |
| `n_temperatures` | number of temperatures behind the fitted slope, as the source prints it: a whole number, or with `>=` where the source gives only a lower bound ("at least seven temperatures"); empty if not stated. Points counted in a figure are not entered |
| `AH_AX`, `AH_AX_error` | ratio of the Arrhenius pre-factors as fitted, light over heavy (A_H/A_D for H/D). These are apparent pre-factors: a tunnelling correction, if any, is absorbed in them |
| `dEa_kcal`, `dEa_error` | E_a(heavy) − E_a(light), in kcal/mol |
| `Ea_light_kcal`, `Ea_light_error` | E_a of the light isotope, in kcal/mol |
| `pH`, `conditions`, `pressure_bar`, `cosolvent`, `heavy_other`, `heavy_solvent`, `oxygen`, `doi`, `location`, `as_printed`, `extracted_by`, `checked_by`, `status`, `notes` | as above |
| `T_break_K`, `branch` | where the source fits a broken (biphasic) plot: the break temperature in kelvin and the branch the series belongs to, `high` (above the break) or `low`; both empty otherwise |

## `rates.csv`: one rate constant at one temperature, for one isotope

Added on 12 November 2026 (CURATION.md rule 4b). Fields that also occur in `measurements.csv` mean the same.

| field | meaning |
|---|---|
| `rate_id` | unique id, e.g. `R0001` |
| `step_id` | refers to `steps.csv` |
| `labelled_position` | where the label sits, or that the substrate is unlabelled |
| `isotope` | the isotope in the transferred position: `H`, `D` or `T` |
| `quantity` | `kcat`, `kcat/KM`, `single_turnover` or `other`, as in `measurements.csv` |
| `value`, `error` | the rate constant and its ± as printed |
| `error_type`, `n_measurements` | as in `measurements.csv` |
| `unit` | the unit as the source states it, written with ASCII exponents, e.g. `s-1`, `M-1 s-1` |
| `temperature_K`, `pH`, `conditions`, `pressure_bar`, `oxygen`, `doi`, `location`, `as_printed`, `extracted_by`, `checked_by`, `status`, `notes` | as above; `pressure_bar` was added on 19 November 2026 and is empty where the source states no pressure; `oxygen` was added on 7 December 2026 (rule 15) |

## Units and derived quantities

Temperatures in kelvin, energies in kcal/mol. A value given in °C or kJ/mol is converted
(T + 273.15, given to two decimals; kJ/mol ÷ 4.184, given to four significant figures); the
original stays in `as_printed`. An isotope effect printed heavy over light is entered as its reciprocal, to four
significant figures; the printed ratio stays in `as_printed` and in `printed_ratio` (CURATION.md rule 17). Results of an Eyring analysis (A′H:A′D and ΔΔH‡) go into `AH_AX` and `dEa_kcal`,
since the isotope differences are the same as in an Arrhenius analysis; `notes` says so.

Derived quantities, such as Swain–Schaad exponents or whether a step counts as tunnelling,
are not stored, and no code in this repository computes them (CURATION.md, rules 4 and 7).
