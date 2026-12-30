#!/usr/bin/env python3
"""Prints what MEG-NEN contains at the moment. Uses only the standard library.

Run from anywhere:   python3 tools/summary.py
"""
import csv, pathlib
from collections import Counter

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"


def rows(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def counts(table, field):
    return ", ".join(f"{n} {k}" for k, n in Counter(r[field] for r in table).most_common())


enzymes, steps = rows("enzymes.csv"), rows("steps.csv")
meas, temp, rates = rows("measurements.csv"), rows("temperature.csv"), rows("rates.csv")

wild = sum(1 for r in enzymes if r["variant"] == "WT")
kelvin = [float(r["temperature_K"]) for r in meas if r["temperature_K"]]
sources = {r["doi"] for t in (meas, temp, rates) for r in t if r["doi"]}
verified = sum(1 for r in meas if r["status"] == "verified")

print(f"enzyme entries      {len(enzymes)}  ({wild} wild type, {len(enzymes) - wild} variants and other forms)")
print(f"steps               {len(steps)}  ({counts(steps, 'transfer')})")
print(f"isotope effects     {len(meas)}  ({counts(meas, 'isotopes')})")
print(f"                         ({counts(meas, 'kie_type')})")
print(f"                         ({counts(meas, 'kind')})")
print(f"                         {min(kelvin) - 273.15:.0f} to {max(kelvin) - 273.15:.0f} degrees C; "
      f"{verified} verified by two readings")
r17 = sum(1 for r in meas if r["printed_ratio"])
print(f"                         {r17} entered as the reciprocal of a printed heavy/light ratio (rule 17)")
print(f"temperature series  {len(temp)}  ({counts(temp, 'isotopes')})")
print(f"rate constants      {len(rates)}")
print(f"primary sources     {len(sources)}")
