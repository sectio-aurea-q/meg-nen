# S085: second reading (ai-2, blind)

E. B. Nickbarg and J. R. Knowles, "Triosephosphate Isomerase: Energetics of the Reaction Catalyzed by the Yeast Enzyme Expressed in *Escherichia coli*", Biochemistry 1988, 27, 5939–5947. No DOI is printed on the pages; `doi` is `TO_BE_SUPPLIED`.

Read from 15 photographs of a paper copy (all 9 pages, pp. 5939–5947; p. 5947 holds only references). Every passage and table cell with an experimental number was read enlarged in at least two crops, where a second photograph existed from both photographs. I did not see the first reading, did not search the web and took no number from memory.

## Rows produced

| file | rows |
|---|---|
| `reading2_enzymes.csv` | 1 (`TIM_YEAST_WT`) |
| `reading2_steps.csv` | 2 (`TIM_YEAST_WT_DHAP`, `TIM_YEAST_WT_GAP`) |
| `reading2_measurements.csv` | 2 (`M_S085_R2_01`, `M_S085_R2_02`) |
| `reading2_temperature.csv` | 0 (header only) |
| `reading2_rates.csv` | 0 (header only) |
| `candidates_measurements.csv` | 6 (not entered; see 2b) |

Entered values:

| row | step | value | as printed | place |
|---|---|---|---|---|
| M_S085_R2_01 | DHAP, 1-pro-R | kcatH/kcatD = 3.4 ± 0.1, 303.15 K, pH 7.5 | "The value of kcatH/kcatD for dihydroxyacetone phosphate is 3.4 ± 0.1" | p. 5943, Results |
| M_S085_R2_02 | GAP, C-2 | kcatH/kcatD = 1.6 ± 0.1, 303.15 K, pH 7.5 | "The value of kcatH/kcatD obtained for glyceraldehyde phosphate is 1.6 ± 0.1" | p. 5943, Results |

Both: primary, H/D, kcat, noncompetitive, observed, `value_origin` ratio, `error_type` not_stated, `n_measurements` empty, `heavy_other` 0, status single.

## 1. Transcription

Sub- and superscripts are written inline (kcatH = k_cat with superscript H). Line breaks of the source are not kept. `[..]` marks my remarks.

### Abstract (p. 5939)

> ABSTRACT: Triosephosphate isomerase from bakers' yeast, expressed in *Escherichia coli* strain DF502(p12), has been purified to homogeneity. The kinetics of the reaction in each direction have been determined at pH 7.5 and 30 °C. Deuterium substitution at the C-2 position of substrate (R)-glyceraldehyde phosphate and at the 1-pro-R position of substrate dihydroxyacetone phosphate results in kinetic isotope effects on kcat of 1.6 and 3.4, respectively. The extent of transfer of tritium from [1(R)-3H]dihydroxyacetone phosphate to product (R)-glyceraldehyde phosphate during the catalyzed reaction is only 3% after 66% conversion to product, indicating that the enzymic base that mediates proton transfer is in rapid exchange with solvent protons. When the isomerase-catalyzed reaction is run in tritiated water in each direction, radioactivity is incorporated both into the remaining substrate and into the product. In the "exchange-conversion" experiment with dihydroxyacetone phosphate as substrate, the specific radioactivity of remaining dihydroxyacetone phosphate rises as a function of the extent of reaction with a slope of about 0.3, while the specific radioactivity of the product is 54% that of the solvent. In the reverse direction with (R)-glyceraldehyde phosphate as substrate, the specific radioactivity of the product formed is only 11% that of the solvent, while the radioactivity incorporated into the remaining substrate (R)-glyceraldehyde phosphate also rises as a function of the extent of reaction with a slope of 0.3. These results have been analyzed according to the protocol described earlier to yield the free energy profile of the reaction catalyzed by the yeast isomerase. The profile shows that the isomerase from yeast, like the enzyme from chicken muscle previously analyzed, is a highly efficient catalyst. The kinetic characteristics of the yeast enzyme are very close to those of the chicken isomerase and provide the necessary basis with which the behavior of mutant yeast isomerases can be compared.

### Introduction, enzyme and mechanism (pp. 5939–5940)

> One such system is triosephosphate isomerase (TIM, EC 5.3.1.1), a glycolytic enzyme that catalyzes the interconversion of dihydroxyacetone phosphate and (R)-glyceraldehyde phosphate. […] the reaction proceeds by the stereospecific abstraction of either the 1-pro-R proton of dihydroxyacetone phosphate or the C-2 proton of (R)-glyceraldehyde phosphate by an enzymic base to give a cis-enediol intermediate (Figure 1) (Rieder & Rose, 1959; Rose, 1962).

> FIGURE 1: Reaction catalyzed by yeast triosephosphate isomerase. B− is the enzymic base (Glu-165), and HA is an enzymic acid (His-95, or possibly Lys-12).

> The triosephosphate isomerase from bakers' yeast has previously been cloned and expressed (Casal et al., 1987) in *Escherichia coli* DF502, a strain from which the endogenous *E. coli* isomerase gene has been excised.

### Experimental Procedures: materials, temperature, assay (pp. 5940–5941)

> *E. coli* strain DF502(p12) was a gift from R. C. Davenport and G. A. Petsko. DF-502, a streptomycin-resistant strain of *E. coli* that lacks the endogeneous *E. coli* isomerase [constructed in the same manner as DF500 by D. Fraenkel (Babul, 1978)], was a gift from D. Fraenkel, and the gene encoding the yeast isomerase (Alber & Kawasaki, 1982) was expressed by use of a pUC18 vector under control of the *lac* operon.

> [1(R)-3H]Dihydroxyacetone phosphate (9 Ci/mol) was prepared by R. Raines according to the method of Herlihy et al. (1976). 2H2O (99.8% 2H) was from Merck (Rahway, NJ), and tritiated water (4.5 Ci/mL) was from Amersham (Chicago, IL).

> All enzymatic reactions were conducted at 30 °C, unless noted otherwise.

> Triosephosphate isomerase activity was measured in 66 mM triethanolamine hydrochloride buffer, pH 7.6, containing EDTA (3.3 mM), according to Plaut and Knowles (1972). One unit of isomerase activity is that amount of enzyme required to convert 1 µmol of (R)-glyceraldehyde 3-phosphate to product in 1 min at 30 °C. For the determination of Km, the data were fitted by the nonlinear least-squares program HYPERO (Cleland, 1979). A value of 26 500 for the isomerase subunit molecular weight was assumed (Krietsch et al., 1970).

### Experimental Procedures: labelled substrates (p. 5941)

> *[1(R)-2H]Dihydroxyacetone phosphate* was prepared by equilibration of dihydroxyacetone phosphate with 2H2O and chicken triosephosphate isomerase as described by Leadlay et al. (1976), except that tritiated water (5.6 mCi/mL) was added to serve as a check on the completeness of isotopic exchange with the medium. […] The yield of labeled dihydroxyacetone phosphate was 38 µmol (45%). The specific radioactivity of the [1(R)-2H,3H]dihydroxyacetone phosphate (0.052 µCi/µmol) matched that of the solvent determined at the start of the synthesis. The sample was free of glyceraldehyde phosphate and of fructose bisphosphate. Nondeuteriated dihydroxyacetone phosphate for the measurement of the kinetic isotope effect was carried through the same purification procedure, analogously to the labeled material.

> *3-Phospho[2-2H]glycerate* was prepared as described by Leadlay et al. (1976). […] The specific radioactivity of 3-phospho[2-2H,3H]glycerate was 13.1 ± 0.2 µCi/mmol, which compared well with the specific radioactivity of the solvent at the start of the reaction, 12.3 ± 0.6 µCi/mmol.

> *[2-2H]Glyceraldehyde Phosphate.* Labeled 3-phospho[2-2H]glycerate, containing a trace amount of the 2-3H material, was converted to [2-2H]glyceraldehyde phosphate with phosphoglycerate kinase and glyceraldehyde-3-phosphate dehydrogenase, essentially as described by Leadlay et al. (1976), except that the reaction mixture contained 500 mM potassium formate buffer, pH 7.0, and magnesium acetate (500 mM), in place of triethanolamine hydrochloride buffer, and magnesium chloride. […] The specific radioactivity of the glyceraldehyde phosphate was 12.5 µCi/mmol, in good agreement with the specific radioactivity of the solvent used in the synthesis of the phosphoglycerate (12.3 µCi/mmol). Nondeuteriated (R)-glyceraldehyde phosphate for comparison in kinetic experiments was prepared from commercial phosphoglycerate in an exactly analogous manner to the deuteriated material.

### Experimental Procedures: tritium experiments and 2H kinetics (p. 5942)

> *Tritium Washout from [1(R)-3H]Dihydroxyacetone Phosphate.* The isomerization of stereospecifically labeled [1(R)-3H]dihydroxyacetone phosphate catalyzed by yeast isomerase was studied according to the method of Herlihy et al. (1976) as modified by Raines et al. (1986). The reaction was started by the addition of a sample of the yeast isomerase and stopped at the desired point by lowering the pH to below 2 by the addition of HCl and rapid freezing in liquid N2. Yeast isomerase is completely inactive under these conditions.

> *Appearance of Solvent Tritium in Remaining Substrate Dihydroxyacetone Phosphate and in Product.* Isomerase-catalyzed reactions were run as described by Maister et al. (1976) as modified by Raines et al. (1986). Reaction mixtures were quenched by acidification as described above. The location of the 3H label in the 3-phospho[2-3H]glycerate was checked by treatment with phosphoglycerate mutase and enolase as described in Herlihy et al. (1976).

> *Appearance of Solvent Tritium in Remaining Substrate Glyceraldehyde Phosphate and in Product.* The reaction was conducted according to Fletcher et al. (1976) as modified by Raines et al. (1986). Reaction mixtures were quenched by acidification as described above.

> *Determination of Specific Radioactivity.* […] The results of all tritium experiments are described with the nomenclature of Albery and Knowles (1976a). The specific radioactivity of glycerol phosphate (or of its progenitor, dihydroxyacetone phosphate) is *s*, the specific radioactivity of the phosphoglycerate (or of its progenitor, glyceraldehyde phosphate) is *p*, and the specific radioactivity of the solvent is *x*.

> *Reactions of [1(R)-2H]Dihydroxyacetone Phosphate and of [2-2H]Glyceraldehyde Phosphate.* Kinetic experiments using 2H-labeled substrates were done as described in Leadlay et al. (1976). Assays with nondeuteriated substrates were done concurrently with those using deuteriated substrates to provide a reliable kinetic comparison. The values of Km, Vmax, and (kcatH/kcatD) were calculated with the nonlinear least-squares fitting program ISOVMVC (Cleland, 1979).

[Program name read as ISOVMVC here in small capitals; in Results it is printed ISOVKVC. Both were read at 3× in separate crops.]

### Table II (p. 5942), read from the page photo and the close-up

Table II: Steady-State Parameters for Bakers' Yeast Triosephosphate Isomerase Expressed in *E. coli* DF502(p12) and for the Isomerase from Brewers' Yeast(a)

| parameter(b) | enzyme from *E. coli* DF502(p12)(c) | enzyme from brewers' yeast(d) | units |
|---|---|---|---|
| kcat− | (8.7 ± 0.3) × 10^3 | 4.4 × 10^3 | s−1 |
| Km− | 1.5 ± 0.1 | 1.27 ± 0.06 | mM |
| Km−(unhydrated)(e) | 0.055 ± 0.004 | 0.048 ± 0.002 | mM |
| kcat+ | (7.5 ± 0.2) × 10^2 | 4.08 × 10^2 | s−1 |
| Km+ | 2.3 ± 0.2 | 1.23 ± 0.06 | mM |
| Km+(unhydrated)(e) | 1.4 ± 0.1 | 0.73 ± 0.04 | mM |
| Ki(HAsO4 2−) | 9.6 ± 0.3 | 12 ± 2 | mM |
| Ki((RS)-glycerol phosphate)(f) | 1.4 ± 0.3 | | mM |
| Ki(phosphoglycolohydroxamate)(g) | 15 ± 3 | | µM |
| Ki(2-phosphoglycolate)(h) | 30 ± 1 | | µM |
| Keq(i) | 18 ± 5 | 19 | mM [as the unit column is set; the last two unit entries stand slightly below their rows] |

> (a) Data for the brewers' yeast enzyme are from Krietsch et al. (1970). (b) A (−) as superscript indicates (R)-glyceraldehyde 3-phosphate as substrate. A (+) as superscript indicates dihydroxyacetone phosphate as substrate. (c) All experiments were conducted at 30 °C in 66 mM triethanolamine hydrochloride buffer, pH 7.5, containing EDTA (3.3 mM). (d) The literature values for the brewers' yeast isomerase were determined at 25 °C in 50 mM triethanolamine hydrochloride buffer, pH 7.6. (e) Values for the unhydrated forms of the substrates; see Albery and Knowles (1976b). (f) The value for the chicken enzyme is 0.84 mM (Jones, 1972). (g) The value for the chicken enzyme is 7.1 µM (Raines et al., 1986). (h) The value for the chicken enzyme is 6.8 µM (Johnson & Wolfenden, 1970). (i) The overall equilibrium constant as determined from the Haldane relationship.

### Results (pp. 5942–5943)

> The steady-state kinetic parameters for the yeast wild-type isomerase expressed in *E. coli* are listed in Table II. The value of kcat for the enzyme, using glyceraldehyde 3-phosphate as substrate, was found to be constant between pH 6.5 and pH 8.4. All subsequent experiments with the wild-type isomerase were therefore conducted at pH 7.5 and 30 °C. The kinetic data for the bakers' yeast enzyme expressed in *E. coli* are in reasonable agreement with those for the native isomerase purified from brewers' yeast (Krietsch et al., 1970), as shown in Table II. The differences between the two sets of results can be attributed to different assay conditions. The results for the brewers' yeast enzyme were conducted at 25 °C rather than 30 °C, and under slightly different conditions of buffer concentration and ionic strength.

> [1(R)-3H]Dihydroxyacetone phosphate that had been prepared with chicken muscle triosephosphate isomerase, an enzyme of known stereospecificity, was allowed to react with the yeast isomerase. The specific radioactivity of the remaining substrate, *s* (expressed as a fraction of the specific radioactivity of the substrate at the start of the reaction, s0), at 66% reaction was 1.95 ± 0.1. The amount of tritium transferred from the labeled substrate to the ultimate product 3-phosphoglycerate, *p* (expressed as a fraction of s0), at 66% reaction was 0.032 ± 0.002. Isomerase reactions were routinely quenched by acidification to below pH 2.5 and cooling to 0 °C. Independent experiments demonstrated that the enzyme is catalytically inactive at pH values below 3. […]

> With dihydroxyacetone phosphate as substrate, a study of the effects of isotopic substition [sic] of deuterium at the 1-pro-R position was made. The value of kcatH/kcatD for dihydroxyacetone phosphate is 3.4 ± 0.1, while the Km values are largely unaffected by isotopic substitution (KmH/KmD ≈ 1), as shown by the nonlinear least-squares fitting program ISOVKVC (Cleland, 1979), which does not assume equal effects on V and on V/K. A much smaller deuterium isotope effect on kcat was seen when the rate of reaction of [2-2H]glyceraldehyde 3-phosphate with the yeast enzyme was compared to that of unlabeled glyceraldehyde 3-phosphate. The value of kcatH/kcatD obtained for glyceraldehyde phosphate is 1.6 ± 0.1.

> The appearance of solvent tritium in the remaining substrate dihydroxyacetone phosphate and in the product glyceraldehyde 3-phosphate (which is converted in situ to 3-phosphoglycerate) was determined at two extents of reaction. Values for the specific radioactivity of remaining dihdyroxyacetone [sic] phosphate, *s* (expressed as a fraction of the specific radioactivity of the solvent, *x*), are shown in Table III and are plotted in Figure 2 as a function of the extent of reaction, 1 − r, along with results obtained with the chicken muscle isomerase (Maister et al., 1976). The values for the specific radioactivity of the product 3-phosphoglycerate, *p* (expressed as a function of *x*), are also shown in Table III. These values represent the discrimination against the appearance of solvent tritium in the product. A similar experiment was performed in the reverse direction of reaction, with glyceraldehyde 3-phosphate as the substrate. The appearance of solvent tritium in the remaining substrate glyceraldehyde 3-phosphate and in the product dihydroxyacetone phosphate (which is converted in situ to glycerol phosphate) was determined at three extents of reaction. The values obtained for the specific radioactivity of substrate glyceraldehyde 3-phosphate, *p* (expressed as a fraction of *x*), are shown in Table IV and are plotted as a function of the extent of reaction in Figure 3 along with values from the analogous experiment of Fletcher et al. (1976) with the chicken isomerase. The values for the discrimination against tritium incorporation into the ultimate product glycerol phosphate, *s* (expressed as a fraction of *x*), are also listed in Table IV.

### Table III (p. 5943), page photo and rotated close-up

Table III: Incorporation of Solvent Tritium into Remaining Substrate Dihydroxyacetone Phosphate and into Product 3-Phosphoglycerate, in the Reaction of Dihydroxyacetone Phosphate Catalyzed by the Yeast Isomerase

| fractional extent of reaction (1 − r) | specific radioactivity of solvent, x (µCi/µmol) | specific radioactivity of remaining substrate, s (µCi/µmol) | specific radioactivity of product, p (µCi/µmol) |
|---|---|---|---|
| 0.50 | 0.168 ± 0.009 | 0.028 ± 0.002(a) | 0.078 ± 0.002(b) |
| 0.85 | 0.16 ± 0.01 | 0.145 ± 0.05(c) | 0.083 ± 0.001(d) |

> (a) s/x is 0.17 ± 0.01. (b) p/x is 0.46 ± 0.03. The correction for incomplete exchange is 0.01, giving a value for A8′ of 0.47 [see Maister et al. (1976)]. (c) s/x is 0.9 ± 0.3. (d) p/x is 0.53 ± 0.04. The correction for incomplete exchange is 0.009, giving a value for A8′ of 0.54 [see Maister et al. (1976)].

[Subscript of A′ read as 8 at 5×; a 6 is the only alternative and is unlikely.]

### Table IV (p. 5943), page photo and rotated close-up

Table IV: Incorporation of Solvent Tritium into Remaining Substrate Glyceraldehyde 3-Phosphate and into Product Glycerol 3-Phosphate, in the Reaction of Glyceraldehyde 3-Phosphate Catalyzed by the Yeast Isomerase

| fractional extent of reaction (1 − r) | specific radioactivity of solvent, x (µCi/µmol) | specific radioactivity of remaining substrate, p (µCi/µmol) | specific radioactivity of product, s (µCi/µmol) |
|---|---|---|---|
| 0.28 | 0.161 ± 0.005 | 0.0074 ± 0.0005(a) | 0.021 ± 0.0025(b) |
| 0.61 | 0.182 ± 0.009 | 0.044 ± 0.003(c) | 0.0181 ± 0.0007(d) |
| 0.87 | 0.168 ± 0.005 | 0.068 ± 0.003(e) | 0.0158 ± 0.0004(f) |

> (a) p/x is 0.46 ± 0.003. (b) s/x is 0.13 ± 0.02. The correction for incomplete exchange is 0.004, giving a value for B8′ of 0.134 [see Fletcher et al. (1976)]. (c) p/x is 0.24 ± 0.02. (d) s/x is 0.100 ± 0.007. The correction for incomplete exchange is 0.003, giving a value for B8′ of 0.103 [see Fletcher et al. (1976)]. (e) p/x is 0.41 ± 0.02. (f) s/x is 0.094 ± 0.002. The correction for incomplete exchange is 0.001, giving a value for B8′ of 0.095 [see Fletcher et al. (1976)].

[Footnote a is printed "0.46 ± 0.003" in both photographs; see checks.]

### Figure legends 2 and 3 (p. 5943)

> FIGURE 2: Exchange–conversion plot for the chicken (○) and yeast (●) triosephosphate isomerases with dihydroxyacetone phosphate as substrate. The data for the chicken isomerase are from Maister et al. (1976) and are fit to A6′ = 0.50 and eq 6.6 from Albery and Knowles (1976a).

> FIGURE 3: Exchange–conversion plot for the chicken (○) and yeast (●) triosephosphate isomerases with glyceraldehyde phosphate as substrate. The data for the chicken isomerase are from Fletcher et al. (1976) and are fit to B6′ = 1.14, B7′ = 0.3, and eq 1 from Fletcher et al. (1976).

[Subscripts 6 and 7 in these legends are small; 6/8 cannot be told apart with certainty in the legends.]

### Discussion sentences with isotope effects or discriminations (pp. 5944–5945)

> For the chicken isomerase, very little of the substrate tritium (3–6%, depending on the extent of reaction) is found in the isolated product (Herlihy et al., 1976). The native yeast isomerase shows a comparable loss of label under similar conditions.

> The first factor, the primary tritium isotope effect in the proton abstraction step (i.e., the discrimination against tritiated molecules in the conversion of bound substrate to intermediate, see Figure 4), results in the accumulation of tritium in the remaining substrate […] Analysis of the remaining [1(R)-3H]dihydroxyacetone phosphate after partial reaction with the yeast isomerase shows that the remaining substrate is *enriched* in tritium compared to the substrate at the start of the reaction. Since the specific radioactivity of the remaining substrate is a function of the extent to which the proton transfer step is rate limiting in the formation of the enediol intermediate, the manifestation of the primary tritium isotope effect means that the rate of formation of the intermediate is dominated by the rate of abstraction of the 1-pro-R proton from dihydroxyacetone phosphate. [top of p. 5944 right column, slightly blurred but legible]

> First, the discrimination between hydrogen isotopes in the collapse of the intermediate to give product can be observed. Since A and B (Figure 4) are at equilibrium, the relative rate of A (via C) to give unlabeled product and of B (via D) to give labeled product is measured in this experiment.

> When dihydroxyacetone phosphate is the substrate (Figure 4, from left to right), the specific radioactivity of the product glyceraldehyde 3-phosphate is not very far from that of the solvent in which the reaction is run. With the chicken isomerase, the discrimination against tritium is only 1.3-fold (Leadlay et al., 1976), and the corresponding value for the yeast isomerase reaction is 2-fold. These numbers are much smaller than expected values of primary tritium kinetic isotope effects (of 6–20-fold; Bell, 1973), which suggests that the proton transfer step in which the intermediate collapses to form glyceraldehyde phosphate is not cleanly rate limiting for this half of the reaction. Since isotopic discrimination only illuminates the reaction steps that follow the solvent exchange event, we must conclude that the transition state for a step *following* the protonation at C-2 (i.e., after the formation of C and D, Figure 4) is rate limiting. The most likely candidate for such a rate-determining transition state is that which involves the release of the product glyceraldehyde phosphate from the enzyme. In contrast to this behavior, when the reaction is run in the reverse direction with glyceraldehyde phosphate as substrate (Figure 4, from right to left), the specific radioactivity of the product dihydroxyacetone phosphate (ultimately glycerol phosphate) is only 11% that of solvent. This corresponds to a 9-fold discrimination against tritium, a value that is in the range expected for a primary tritium isotope effect. With glyceraldehyde phosphate as substrate, therefore, the product-forming transition state is that in which proton transfer occurs.

> As is evident from Figure 2, the specific radioactivity of remaining dihydroxyacetone phosphate rises slowly (with a slope of about 0.3 at early extents of reaction), then curves upward in the later stages of the reaction. The initial slope of this plot indicates that the enediol intermediate reacts forward to give free glyceraldehyde phosphate (that is "conversion") about 3 times faster than it falls back having exchanged with solvent 3H to yield labeled dihydroxyacetone phosphate (this is "exchange"). […] The initial gradient of the specific radioactivity plot of remaining glyceraldehyde phosphate versus the extent of reaction shows that the enzyme-bound intermediate partitions forward to dihydroxyacetone phosphate about 3 times faster than it collapses back to yield 2-3H-labeled glyceraldehyde phosphate.

> The use of deuterium-labeled substrates can provide results that are complementary to those obtained through the use of tritium. Since deuterium labeling is normally stoichiometric, the use of 2H-labeled substrates allows direct evaluation of the kinetic importance of particular proton transfer steps in the overall reaction […] For instance, the low value for the discrimination against tritium in the formation of glyceraldehyde phosphate shows that enzyme-bound glyceraldehyde phosphate and the enediol intermediate are largely in equilibrium with each other and with solvent (in terms of Figure 4, A, B, C, and D are largely at equilibrium). Therefore, when [2-2H]glyceraldehyde phosphate is used as substrate, a low deuterium isotope effect is expected because the isotopic label will be mostly washed out to solvent before the rate-limiting conversion to product. This is precisely what is observed. Chicken isomerase yields a deuterium isotope effect in kcat of 1.1 ± 0.1 for deuteriated glyceraldehyde phosphate (Leadlay et al., 1976). That for the yeast isomerase is slightly larger, at 1.6 ± 0.1. The higher value observed with the yeast isomerase is consistent with a slightly larger tritium discrimination value (of 2.0) compared with that observed with the chicken isomerase (of 1.3).

> When dihydroxyacetone phosphate is used as substrate, we know from the tritium experiments described above that the rate-limiting transition state is that involving the release of product glyceraldehyde phosphate from the enzyme. What do we then predict for the behavior of [1(R)-2H]dihydroxyacetone phosphate? The fast solvent exchange that occurs at the enediol intermediate means that once the 1(R)-2H label has been abstracted by the enzyme it will be irretrievably lost to solvent. Since, after this label loss, the reactions of initially labeled and initially unlabeled substrate out of the enediol pool will be identical, any differences in reaction rate of the 2H-labeled species will be determined by the flux of molecules entering the enediol pool. A full primary deuterium isotope effect is expected when labeled dihydroxyacetone phosphate is the substrate, even though the proton abstraction step is not rate limiting for the overall reaction. The deuterium isotope effect in kcat for dihydroxyacetone phosphate and the yeast isomerase is 3.4 ± 0.1, while the analogous value with the chicken isomerase is 2.9 ± 0.1 (Leadlay et al., 1976).

> Each experiment allows the evaluation of one or more parameters, An and Bn, which comprise various rate constants and isotopic fractionation factors. The An parameters relate to experiments run in the S to P direction (where S is dihydroxyacetone phosphate and P is glyceraldehyde phosphate), and the Bn parameters relate to experiments run in the P to S direction. The individual rate constants and fractionation factors are then derived from these parameters according to the methods outlined earlier (Albery & Knowles, 1976b). Several of the An parameters (and their Bn counterparts) can be derived from more than one experiment. […] The An and Bn parameters, calculated according to the procedures described in Albery and Knowles (1976a) and Albery and Knowles (1976b), are listed in Table V. From these values, the parameter θ, which describes the overall partitioning of the enzyme-bound enediol between S and P in the all-hydrogen system, can be derived from either the An or the Bn results. The values for θ are shown in Table VI and indicate that the enzyme-bound enediol intermediate favors the formation of S about 3 times more than the formation of P. […] Also shown in Table VI are values for the fractionation factors Φ1,2 and Φ3,4. The low value of Φ1,2 (0.11) shows that the proton transfer step (the conversion of enzyme-bound dihydroxyacetone phosphate to enzyme-bound enediol) dominates and that the binding of dihydroxyacetone phosphate is relatively fast. In contrast, the relatively high value of Φ3,4 (0.54) indicates that the protonation of the enediol intermediate to enzyme-bound glyceraldehyde phosphate is as fast or faster than the release of glyceraldehyde phosphate from the enzyme. If the transition state for the glyceraldehyde phosphate release step were *completely* rate limiting, we should expect Φ3,4 to be equal to unity. That it is not shows that the transition state for the proton transfer step still contributes somewhat to the overall formation of free glyceraldehyde phosphate from the enzyme-bound enediol.

### Table V (p. 5945), page photo and close-up

Table V: Values of An and Bn Parameters for the Yeast Triosephosphate Isomerase Expressed in *E. coli* DF502(p12)

| | |
|---|---|
| A1 = (1.9 ± 0.1) × 10^−6 M s | B1 = (6.3 ± 0.5) × 10^−9 M s |
| A2 = (1.33 ± 0.04) × 10^−3 s | B2 = (1.14 ± 0.04) × 10^−4 s |
| A3/A1 = 3.1 ± 0.3 | B3/B1 = 1.3 ± 0.1 |
| A4/A2 = 3.7 ± 0.4 | B4/B2 = 1.8 ± 0.1 |
| A5′ = 0.063 ± 0.005 | B5′ = 0.023 ± 0.006 |
| A6′ = 0.38 ± 0.04 | B6′ = 1.09 ± 0.02 |
| A7′ = 0.27 ± 0.03 | B7′ = 0.21 ± 0.06 |
| A8′ = 0.71 ± 0.01 | B8′ = 0.11 ± 0.02 |
| ΦS = 1.03 ± 0.04(a) | ΦP = 1.0 ± 0.2(a) |

> (a) Data from Fletcher et al. (1976).

[Exponents are small superscripts: −6, −3, −9, −4 as read; they agree with Table II (see checks). A8′ reads 0.71 in both photographs.]

### Table VI (p. 5946), page photo and rotated close-up

Table VI: Comparison of Kinetic Parameters for the Yeast and Chicken Triosephosphate Isomerases(a,b)

| parameter | yeast enzyme | chicken enzyme(c) |
|---|---|---|
| Φ1,2 | 0.11 ± 0.04 | 0.14 ± 0.01 |
| Φ3,4 | 0.54 ± 0.07 | 0.83 ± 0.01 |
| θ | 1.7 ± 0.3(d) | 2.2 ± 0.3(d) |
| θ | 4.1 ± 1.8(e) | 2.1 ± 0.3(e) |
| θ | 2.9 ± 1.7(f) | 2.2 ± 0.2(f) |
| k1/k−1 (M−1) | 600 ± 300(g) | 800 ± 200(g) |
| k2/k−2 | 0.1 ± 0.5(h) | 0.3 ± 0.3(h) |
| k3/k−3 | [(1.7 ± 0.8) × 10^−4]/[(1 ± 6) × 10^−4](i) | (0.0 ± 0.4)/(0.6 ± 0.6)(i) |
| k4/k−4 (M) | (4 ± 2) × 10^−5(j) | ≥3 × 10^−4(j) |

> (a) Calculated from values listed in Table V and Albery and Knowles (1976a). (b) The values are corrected for the equilibrium proportion of hydrated substrate forms. (c) Data from Albery and Knowles (1976b). (d) From An′ data. (e) From Bn′ data. (f) Mean value. (g) Using eq 9.7 of Albery and Knowles (1976a). (h) Using eq 9.8 of Albery and Knowles (1976a). (i) Using eq 9.9 of Albery and Knowles (1976a). (j) Using eq 9.10 of Albery and Knowles (1976a).

### Other numbers (p. 5946)

> The highest transition state for the catalyzed reaction is that for the binding of the less stable substrate, glyceraldehyde phosphate, to the enzyme, and the rate constant for this reaction (2 × 10^8 M−1 s−1) suggests that this is a diffusive process.

Figure 5 is a free-energy profile (ΔG in kcal/mol, standard state 40 µM); it carries no printed isotope effect.

## 2. Decisions

### (a) Deuterium isotope effects on kcat

- **Rows.** Two, one per substrate direction: 3.4 ± 0.1 for [1(R)-2H]dihydroxyacetone phosphate and 1.6 ± 0.1 for [2-2H]glyceraldehyde phosphate. The same values stand three times each (abstract without error, Results, Discussion).
- **Quantity and method.** `kcat`, `noncompetitive`: the source writes kcatH/kcatD, and labelled and unlabelled substrates were assayed separately ("Assays with nondeuteriated substrates were done concurrently").
- **Temperature and pH.** 30 °C = 303.15 K and pH 7.5. Neither is printed beside the two values. They come from three general statements: "All enzymatic reactions were conducted at 30 °C, unless noted otherwise" (p. 5940), "All subsequent experiments with the wild-type isomerase were therefore conducted at pH 7.5 and 30 °C" (p. 5942), and the abstract. Rule 11 is met by these statements.
- **Buffer.** Not restated for the 2H experiments ("as described in Leadlay et al. (1976)"). `conditions` records this and gives the Table II buffer (66 mM triethanolamine hydrochloride, pH 7.5, EDTA 3.3 mM) as the buffer of the steady-state parameters, not of the isotope effect itself.
- **Labelled position.** As the source names them: 1-pro-R of dihydroxyacetone phosphate, C-2 of (R)-glyceraldehyde phosphate.
- **Kind (rule 5): observed, both.**
  - Glyceraldehyde phosphate: the source explains the low value by washout of the label before the rate-limiting step.
  - Dihydroxyacetone phosphate: the source says "A full primary deuterium isotope effect is expected … even though the proton abstraction step is not rate limiting for the overall reaction" and then prints 3.4 ± 0.1. That is a prediction of what the experiment should show. It does not say that 3.4 is the intrinsic effect, and no commitment correction is made. By the source, kcat in this direction reports on the flux into the enediol pool, with release of glyceraldehyde phosphate as the rate-limiting transition state.
- **value_origin: ratio.** The source's fitting program returns kcatH/kcatD from its own light and heavy data at one temperature; the schema counts that as `ratio`. The program is named ISOVMVC in the methods and ISOVKVC in Results.
- **error_type: not_stated; n_measurements: empty.** The source says neither what the ± is nor how many experiments stand behind it.
- **heavy_other: 0.** One deuterium at the transferred position in each substrate. Both labelled substrates also carry tracer tritium at the same position; no deuterium content is printed.
- **heavy_solvent: empty.** Nothing says the kinetic assays were run in heavy water.
- **Steps.** Two. Donor: C-1 (1-pro-R hydrogen) of dihydroxyacetone phosphate, or C-2 of (R)-glyceraldehyde 3-phosphate. Acceptor: the enzymic base B−, Glu-165 by the Fig. 1 legend, which draws one base for both directions. Transfer: `proton` ("abstraction of … proton … by an enzymic base"; "proton transfer" throughout).

### (b) Tritium numbers

| number | what the source says it is | decision |
|---|---|---|
| s/x, p/x (Tables III, IV and footnotes) | specific radioactivity of remaining substrate or product as a fraction of that of the solvent | not entered: not an isotope effect on a rate constant (rule 4) |
| 54 %, 11 % (abstract, Discussion) | the same ratios in per cent | not entered |
| 3 % transfer; 0.032 ± 0.002 | tritium transferred from substrate to product as a fraction of s0 | not entered: a transfer fraction |
| 1.95 ± 0.1 | specific radioactivity of remaining substrate over initial, at 66 % reaction | not entered: an enrichment. The source reads it as a sign of the primary tritium effect in proton abstraction but prints no isotope effect from it |
| slope about 0.3; "about 3 times faster" | partitioning of the enediol between exchange and conversion | not entered: a partition ratio |
| "2-fold" / "(of 2.0)" and "9-fold" discrimination against tritium | relative rate of unlabelled and labelled intermediate going to product in tritiated water | **candidates** C_S085_R2_01 and _02, not entered |
| A1, A2, B1, B2 (Table V) | parameters that "comprise various rate constants" | not entered. Numerically they reproduce Km/kcat and 1/kcat of Table II; no isotope is involved |
| A3/A1, A4/A2, B3/B1, B4/B2 | not defined in these pages | **candidates** C_S085_R2_03 to _06, not entered |
| A5′–A8′, B5′–B8′ | not defined in these pages; A8′ and B8′ are p/x and s/x corrected for incomplete exchange (table footnotes) | not entered |
| ΦS, ΦP (Table V) | "Data from Fletcher et al. (1976)" | not entered: other work (rule 1), and fractionation factors |
| Φ1,2, Φ3,4 (Table VI, yeast) | "fractionation factors", calculated from Table V | not entered: the source does not report them as an isotope effect of a step, and a reciprocal would be derived here (rules 4 and 7) |
| θ, k1/k−1 … k4/k−4 (Table VI) | partition ratio and equilibrium constants | not entered: not isotope effects |

What would have to be decided for the candidates:

1. **Discriminations (2-fold, 9-fold).** Is a product discrimination against solvent tritium an isotope effect on a rate constant in the sense of rule 4? If so, the step is the protonation of the enediol (donor: the enzymic group carrying the solvent-derived hydrogen; acceptor: C-2 or C-1), which is the reverse of the two steps entered and would need steps of its own. The numbers are rounded words without errors, and no calculation is printed. For the 2-fold value the source itself denies that it is a primary isotope effect of a rate-limiting proton transfer. For the 9-fold value it says the value is "in the range expected for a primary tritium isotope effect" and that proton transfer is the product-forming transition state.
2. **A3/A1, A4/A2, B3/B1, B4/B2.** The source gives no definition. The printed A1, A2, B1, B2 reproduce Km/kcat and 1/kcat, so the ratios look like deuterium effects on kcat/Km and kcat; that is my inference from the numbers. To enter them the definition must be read in Albery & Knowles (1976a), and it must be decided whether a definition from a cited paper may identify a quantity. If A4/A2 and B4/B2 are kcat effects, they would stand beside the text values for the same quantity (3.7 ± 0.4 against 3.4 ± 0.1; 1.8 ± 0.1 against 1.6 ± 0.1).

### (c) Values attributed to other work (rule 1): none entered

- **Table II**, column "enzyme from brewers' yeast": Krietsch et al. (1970), footnotes a and d (25 °C, 50 mM buffer, pH 7.6). Footnotes f, g, h: chicken Ki values (Jones 1972; Raines et al. 1986; Johnson & Wolfenden 1970).
- **Table V**: ΦS and ΦP, footnote a (Fletcher et al. 1976). All other entries are the source's own.
- **Table VI**, column "chicken enzyme": footnote c (Albery & Knowles 1976b). The yeast column is calculated by the source from Table V with equations of Albery & Knowles (1976a).
- **Tables III and IV**: all values are the source's own; the footnotes cite Maister et al. and Fletcher et al. only for the correction procedure.
- **Figures 2 and 3**: chicken points and fit parameters (A6′ = 0.50; B6′ = 1.14, B7′ = 0.3) from Maister et al. (1976) and Fletcher et al. (1976).
- **Text**: chicken tritium transfer 3–6 % (Herlihy et al. 1976); chicken discrimination 1.3-fold (Leadlay et al. 1976); chicken kcat effects 1.1 ± 0.1 and 2.9 ± 0.1 (Leadlay et al. 1976); expected primary tritium effects 6–20-fold (Bell 1973).

### (d) Rate constants (rule 4b): none entered

- kcat− = (8.7 ± 0.3) × 10^3 s−1 and kcat+ = (7.5 ± 0.2) × 10^2 s−1 are printed for 30 °C only (Table II, footnote c). Rule 4b needs the same step at two temperatures or more.
- The 25 °C values in Table II belong to the brewers' yeast enzyme of Krietsch et al. (another preparation, other work).
- No kcat of a deuteriated substrate is printed, only the ratios.
- 2 × 10^8 M−1 s−1 is a binding rate constant without a temperature of its own and is not a hydrogen-transfer step.

### (e) Enzyme identity

- **Printed:** triosephosphate isomerase (TIM), EC 5.3.1.1; from bakers' yeast; wild type; expressed in *E. coli* strain DF502(p12) from a pUC18 vector under the *lac* operon; gene of Alber & Kawasaki (1982); N-terminal sequence Ala-Arg-Thr-Phe-, no N-terminal methionine; subunit molecular weight 26 500 assumed; Glu-165 (base), His-95 or possibly Lys-12 (acid).
- **Not printed:** a species name for the enzyme, a UniProt accession, a PDB code, the sequence. `organism` is written as "bakers' yeast (species name not printed)…", `uniprot` and `pdb` are empty.
- **`ec`:** 5.3.1.1 as printed. The schema asks for the number UniProt gives now; I did not check that.

## 3. Internal checks (run after transcribing)

| check | result |
|---|---|
| Abstract against text, kcat effects | 1.6 (C-2 of glyceraldehyde phosphate) and 3.4 (1-pro-R of dihydroxyacetone phosphate) agree with 1.6 ± 0.1 and 3.4 ± 0.1 |
| Abstract 3 % at 66 % | agrees with 0.032 ± 0.002 |
| Abstract 54 % | agrees with p/x 0.53 ± 0.04 and A8′ 0.54 (0.85 extent); the 0.50 point gives 0.46 / 0.47 |
| Abstract 11 % | mean of B8′ 0.134, 0.103, 0.095 = 0.111; Table V B8′ = 0.11 ± 0.02 |
| Table III ratios | 0.028/0.168 = 0.167; 0.078/0.168 = 0.464; 0.145/0.16 = 0.906; 0.083/0.16 = 0.519: all agree with the footnotes |
| Table IV ratios | 0.021/0.161 = 0.130; 0.044/0.182 = 0.242; 0.0181/0.182 = 0.0995; 0.068/0.168 = 0.405; 0.0158/0.168 = 0.094: agree. 0.0074/0.161 = 0.046, against printed "0.46 ± 0.003" |
| Table V against Table II | 1/750 = 1.333 × 10^−3 s (A2 1.33); 1/8700 = 1.149 × 10^−4 s (B2 1.14); 1.4 mM/750 = 1.87 × 10^−6 M s (A1 1.9); 0.055 mM/8700 = 6.32 × 10^−9 M s (B1 6.3) |
| Haldane | (8700/1.5)/(750/2.3) = 17.8, printed Keq 18 ± 5 |
| Table VI θ | mean of 1.7 and 4.1 = 2.9, as printed |
| Discriminations | 1/0.505 = 1.98 ("2-fold", "2.0"); 1/0.11 = 9.1 ("9-fold") |

Inconsistencies of the source:

1. **Program name.** ISOVMVC in Experimental Procedures (p. 5942), ISOVKVC in Results (p. 5943).
2. **Table IV footnote a.** "p/x is 0.46 ± 0.003"; the table values give 0.046 ± 0.003. A misprint of the decimal place, read the same in both photographs.
3. **A8′.** Table III footnotes give A8′ = 0.47 and 0.54, and the "2-fold" discrimination fits their mean (0.505). Table V prints A8′ = 0.71 ± 0.01 (1/0.71 = 1.4). I cannot resolve this from the pages. B8′ shows no such difference.
4. **Table V against text.** A4/A2 = 3.7 ± 0.4 and B4/B2 = 1.8 ± 0.1 stand beside kcatH/kcatD = 3.4 ± 0.1 and 1.6 ± 0.1. Whether this is an inconsistency depends on the definition of A4 and B4, which is not printed.
5. **pH.** The activity assay is described at pH 7.6 (p. 5940); Table II footnote c, Results and abstract say pH 7.5.
6. **Slope.** The abstract gives "a slope of 0.3" for remaining glyceraldehyde phosphate; Table V has B7′ = 0.21 ± 0.06. Only an inconsistency if B7′ is that slope, which the pages do not say.
7. **Table III, row 0.85.** s = 0.145 ± 0.05 is printed with three decimals in the value and two in the error.
8. **Keq.** Its row stands with the unit "mM" in the unit column; an equilibrium constant from the Haldane relationship of these parameters has no unit. Probably typesetting.

## 4. Open points for the curator

1. DOI is not printed; to be supplied.
2. Species name and UniProt accession of the yeast enzyme are not printed. `ec` is the printed number, not checked against UniProt.
3. Candidates C_S085_R2_01 and _02 (tritium discriminations 2 and 9): decide as set out in 2b.
4. Candidates C_S085_R2_03 to _06 (A3/A1, A4/A2, B3/B1, B4/B2): need the definitions in Albery & Knowles (1976a).
5. Buffer of the 2H kinetic experiments is given only by reference to Leadlay et al. (1976). pH 7.5 and 30 °C are taken from the general statements. If the curator requires the temperature to be printed with the value itself, the two rows fall under rule 11; I read the general statements as sufficient.
6. `kind` of the dihydroxyacetone phosphate value: I coded `observed`. The sentence "A full primary deuterium isotope effect is expected…" could be read as the source identifying 3.4 with the full effect; I read it as a prediction.
7. `heavy_other` 0 rests on the names of the substrates; no deuterium content is printed, and both carry tracer tritium.
8. No rate constants entered: kcat is printed for one temperature only.
9. The meas_id, step_id and enzyme_id values are provisional ids of this reading; I did not look at the data files beyond their headers, so they are not aligned with the collection's numbering.
10. Source inconsistencies 2 and 3 above touch only numbers that are not entered.
