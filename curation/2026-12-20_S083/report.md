# S083 — Lans et al. 2010, Anabaena ferredoxin-NADP+ reductase Tyr303Ser — 20 December 2026

Source: Lans, Peregrina, Medina, Garcia-Viloca, González-Lafont, Lluch, J. Phys. Chem. B 114 (2010) 3368–3379,
doi:10.1021/jp912034m.
File read: a paper copy obtained through interlibrary loan, photographed by the author on 20 December 2026; all
twelve pages, five of them twice. Page 3371 (computational methods) is out of focus and nothing was taken from it.
The supporting information (Figure S1, Tables S2 and S3: reaction scheme and calculations) is not in hand.

- `S083_Lans2010_JPCB_p3368_title.jpg`, 691,855 bytes, SHA-256 4b685c5d7374216e4554c8beebaa32bbf86fa6d61a63d9e25afd74d678cce596
- `S083_Lans2010_JPCB_p3368_title_b.jpg`, 731,181 bytes, SHA-256 15baf0c30c148bd9fcab2db3e593f32d4fa0d2cd90e9c5c1a9437ab4b0a30300
- `S083_Lans2010_JPCB_p3369_methods.jpg`, 655,833 bytes, SHA-256 26ac7a93f06286455d1b62d631dda1c37b271d0b70025ed2319547e5b6090804
- `S083_Lans2010_JPCB_p3369_methods_b.jpg`, 506,606 bytes, SHA-256 00f395735b34bc6820bbc718cf23a4fed7e1e9da07a1edae8c42902f50eca27e
- `S083_Lans2010_JPCB_p3370.jpg`, 773,453 bytes, SHA-256 ac1c2cd13fc7c8a861e329c8b6c93f1a460b2a27e7ef5f20840c656d6ec78c0f
- `S083_Lans2010_JPCB_p3370_b.jpg`, 580,178 bytes, SHA-256 19e63594935e8ec86dc82fc7ac7970c22213c810a20c5cde6a080af120eb54fd
- `S083_Lans2010_JPCB_p3371_blurred.jpg`, 449,318 bytes, SHA-256 39cebc7a1658905515f592f1b7ebd6cbdcec43132c5ee4a89d4abe3ba7d0c2d5
- `S083_Lans2010_JPCB_p3372_results.jpg`, 740,702 bytes, SHA-256 82d3830ba227d6a732e9ff21217caafbf9aeddc244ed5ee81c28f9607bcfbb71
- `S083_Lans2010_JPCB_p3373_results.jpg`, 773,545 bytes, SHA-256 a421196d38e4d9133d92137a6486707c6bd9ee173f865eb55d5b9e9f5792f988
- `S083_Lans2010_JPCB_p3374.jpg`, 735,800 bytes, SHA-256 62155516379f62aab5f7cab57b693cfab75029d6748a5c9230f36856645ddd71
- `S083_Lans2010_JPCB_p3374_b.jpg`, 675,139 bytes, SHA-256 5dd01206bc3401ef7df7cdb89c539d2b96661529637ac02d8c4394c79341025e
- `S083_Lans2010_JPCB_p3375.jpg`, 736,308 bytes, SHA-256 3d8c44c26b25d7084adb4d7d8e1ec5834ee2f1f80c69fdcb011c02b53a5c51b7
- `S083_Lans2010_JPCB_p3376.jpg`, 707,094 bytes, SHA-256 b52608ed9b447c832900fb98aa0ff449d2c631fee0657bf38e4682dae24df6b6
- `S083_Lans2010_JPCB_p3377_table2.jpg`, 767,106 bytes, SHA-256 82b10d5f586a056bb6e6bae2bdbab2080fac5d74c817709f0d4eebd9c7f83b8e
- `S083_Lans2010_JPCB_p3378.jpg`, 694,386 bytes, SHA-256 c7032688157eb53cbe8619308d435cc48923d289a936bb619ca9fcc01ae65c29
- `S083_Lans2010_JPCB_p3378_b.jpg`, 676,121 bytes, SHA-256 c1daba338d1d425fda75387029212573edf36a80ad8c742bf5cf194b25a91e2e
- `S083_Lans2010_JPCB_p3379.jpg`, 501,864 bytes, SHA-256 ea146a6303b7599415eaa0e2ebe5a35ff332bcdac652a57c8632fa3893b8e936

The photographs are the copies as received for the reading (1353 × 2576 pixels each), as kept with the author; sizes
and checksums are those of the kept files. In the readings they are named without the middle part of the file name.

Two readings, the second blind (rule 2): `reading1_*.csv` (ai-1) and `reading2_*.csv` with `reading2_report.md`
(ai-2). In the repository copy of reading 2 the working directory is written `<workdir>`, the photo folder `<photo>`
and the copy of the rules `<repo>`; its values and decisions are as delivered. The rows entered are in
`rows_entered_*.csv`.

The paper combines stopped-flow measurements with a QM/MM and EA-VTST/MT calculation. Only the measurements are
entered (rules 4 and 16).

## Comparison
- Both readings produced the same rows: 1 enzyme, 1 step, 1 isotope effect, 1 temperature series, no rate constant.
- Agree in every value and coded field: the approximate observed H/D effect on the reduction of oxidised Tyr303Ser
  FNR by NADPH/NADPD at 279 K, pH 8.0, anaerobic, printed "∼10" (M0857; `single_turnover`, noncompetitive, observed,
  `ratio`, error_type none, heavy_other 0), and the series T0222 (278.35–290.35 K, AH/AD 12.51, Ea(H) 10.73 kcal/mol,
  dEa −0.05 kcal/mol, no errors, n_temperatures empty).
- Sign (rule 10): the source prints Ea 10.73 (H) and 10.68 (D) kcal/mol and their difference without sign
  ("0.05 kcal/mol"). Both readings entered Ea(D) − Ea(H) = −0.05 from the two printed energies. Recomputed
  12.51·exp(dEa/RT) at 279 K: 11.4 with −0.05, 13.7 with +0.05, against the printed temperature-independent KIE of
  11.6; the source also says the prefactor ratio is "slightly greater" than the KIE, which holds for the negative sign.
- Both readings left the KIE of 11.6 out as a single value: it is printed for "the range of temperatures analyzed",
  not for one temperature (rule 11); it is quoted in the notes of T0222.
- Rate constants (rule 4b): none. kHT 190 s−1 and kDT "up to 20 s−1" are printed for 279 K only.

## Settled outside the two readings
- Enzyme id, ec, uniprot: reading 2 wrote FNR_ANABAENA_Y303S and left ec and uniprot empty, the source printing
  neither. Entered as in reading 1: FNR_NOSSO_Y303S, P21890 (FENR_NOSSO, Nostoc sp. PCC 7119 (Anabaena sp.), which
  lists the PDB entry 2BSA that the source prints), looked up on UniProt on 20 December 2026, with the origin in
  `notes`; the organism is written as the source names it, "Anabaena", the strain not being named in the text read.
- Solvent of the heavy reaction (open point 2 of reading 2): the methods give "50 mM Tris/HCl, pH 8.0 (or pD 8.0 for
  deuteride-transfer measurements)". If this covers NADPD with FNRox, the effect combines substrate and solvent. The
  source says D2O in words only for the preparation of D-FNRrd. Following reading 2 and SCHEMA.md, `kie_type` stays
  primary, `heavy_solvent` is empty, and the sentence is quoted in `conditions` and `notes` of M0857 and T0222.
- `oxygen` anaerobic on the series: the source states anaerobic conditions for the stopped-flow measurements at 279 K
  and does not restate them for the temperature runs; entered as anaerobic for both rows.
- The approximate value "∼10" is entered as 10 with the tilde kept in `as_printed`; the schema has no flag for it.

## Not entered (both readings)
- Everything calculated: Table 2 (free-energy barriers, transmission coefficients, EA-VTST/MT rate constants 92.76,
  3.52, 2.24 × 10^−10 s−1), the predicted KIE of 26.33, distances and angles (rules 4, 16).
- Values attributed to earlier work (rule 1): wild-type kHT 270 s−1 (ref. 18), the Kd values (ref. 14), the
  morphinone reductase KIEs 15.4 and 4.6 (ref. 71). Wild-type kHT-1 285 s−1: one temperature, and no isotope effect.
- The physiological direction (FNRrd to NADP+): "kHT-1 ∼ 0", no deuteride transfer observed.
- Points of Fig. 4 (rule 4).

## Inconsistencies of the source (also in `SOURCE_INCONSISTENCIES.md`)
- Two experimental H/D effects: "∼10" at 279 K and 11.6 for 278.35–290.35 K, a range that contains 279 K.
- AH/AD: 4.40 × 10^10 / 3.51 × 10^9 = 12.54; printed 12.51.
- The printed Arrhenius parameters give kobs of about 173 s−1 (H) and 15 s−1 (D) at 279 K, against the printed
  kHT 190 s−1 and kDT "up to 20 s−1" (global analysis; errors of rate constants given as ±15 %).

Ferredoxin-NADP+ reductase is one of the families assigned on 15 December 2026, before any of its values was read,
to the part of the collection open to analyses; that designation is kept outside this repository and does not change
any row.
