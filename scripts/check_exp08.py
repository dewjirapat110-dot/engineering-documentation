"""Recompute EXP-08 metrics from the selected and power CSVs."""
import csv
from math import isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs/boost/data"


def load(suffix):
    with (DATA / f"exp-08{suffix}.csv").open(encoding="utf-8") as stream:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]


def calculate(r):
    pin, pout = r["PIN (W)"], r["POUT (W)"]
    gate = r["PGATE_NET (W)"]
    budget = pout / 0.85 - pin
    residual = pin - pout - sum(r[k + " (W)"] for k in (
        "PSOURCE_LOSS", "PL_COPPER", "PCAP_LOSS", "PDIODE"))
    return {
        "Output error (%)": 100 * (r["VOUT_AVG (V)"] - 12) / 12,
        "Battery-to-load efficiency (%)": 100 * pout / pin,
        "Converter-only efficiency (%)": 100 * pout / r["PCONV_IN (W)"],
        "Partial efficiency (%)": 100 * pout / (pin + gate),
        "PAUX_BUDGET (W)": budget,
        "Remaining budget (mW)": 1000 * (budget - gate),
        "Unallocated loss (mW)": 1000 * residual,
    }


def check():
    results = []
    for v, case, point, power in zip(
        (3.0, 3.7, 4.2), "cbd", load("-selected"), load("-power"), strict=True
    ):
        sweep = load(case + "-sweep")[int(point["Selected step"]) - 1]
        assert v == point["Battery voltage (V)"] == power["Battery voltage (V)"]
        row = point | power
        for key in row.keys() & sweep.keys():
            assert row[key] == sweep[key], (v, key)
        metrics = calculate(row)
        for key in metrics.keys() & row.keys():
            if not isclose(metrics[key], row[key], abs_tol=1e-7):
                raise ValueError((v, key, row[key], metrics[key]))
        results.append(metrics)
    return results


if __name__ == "__main__":
    for voltage, metrics in zip((3.0, 3.7, 4.2), check()):
        print(f"{voltage} V")
        for name, value in metrics.items():
            print(f"  {name} = {value:.8f}")
