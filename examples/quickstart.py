"""MEG-NEN quick start: load the tables, join them, answer one question.

Run from the repository root:   python3 examples/quickstart.py
Needs pandas (pip install pandas).
"""
import pandas as pd

enzymes = pd.read_csv("data/enzymes.csv")
steps = pd.read_csv("data/steps.csv")
measurements = pd.read_csv("data/measurements.csv")
temperature = pd.read_csv("data/temperature.csv")

# Every isotope effect belongs to a step, every step to an enzyme.
kie = measurements.merge(steps, on="step_id", suffixes=("", "_step")).merge(
    enzymes, on="enzyme_id", suffixes=("", "_enzyme")
)
series = temperature.merge(steps, on="step_id", suffixes=("", "_step")).merge(
    enzymes, on="enzyme_id", suffixes=("", "_enzyme")
)

print(f"{len(enzymes)} enzymes and variants, {len(steps)} steps, "
      f"{len(measurements)} isotope effects, {len(temperature)} temperature series")

# Question 1: primary H/D effects of wild-type E. coli dihydrofolate reductase near 25 C.
q1 = kie[
    (kie.enzyme_id == "DHFR_ECOLI_WT")
    & (kie.kie_type == "primary")
    & (kie.isotopes == "H/D")
    & kie.temperature_K.between(296, 300)
]
print("\nPrimary H/D effects, wild-type ecDHFR, 23-27 C:")
print(q1[["meas_id", "kind", "quantity", "value", "error", "temperature_K", "pH", "doi"]]
      .to_string(index=False))

# Question 2: how does the temperature dependence change in the ecDHFR variants?
q2 = series[
    series.enzyme_id.str.startswith("DHFR_ECOLI")
    & (series.kie_type == "primary")
    & (series.isotopes == "H/T")
    & (series.kind == "intrinsic")
].sort_values("dEa_kcal")
print("\nIntrinsic primary H/T effects of ecDHFR and variants (Arrhenius parameters):")
print(q2[["variant", "AH_AX", "AH_AX_error", "dEa_kcal", "dEa_error", "doi"]]
      .to_string(index=False))
