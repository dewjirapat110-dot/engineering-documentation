"""Recalculate EXP-09 metrics from reported values, without running LTspice."""

import csv
from math import isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs" / "boost" / "data"


def load(name, count):
    with (DATA / f"exp-09-{name}.csv").open(encoding="utf-8") as stream:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]
    if len(rows) != count:
        raise ValueError(name)
    return rows


def check(label, actual, expected, tolerance=1e-7):
    if not isclose(actual, expected, abs_tol=tolerance, rel_tol=0):
        raise ValueError(f"{label}: {actual} vs {expected}")


def main():
    sweeps = load("duty-sweeps", 12)
    for r in sweeps:
        check("Duty sweep error", 100 * (r["VOUT_AVG_V"] / 12 - 1),
              r["VOUT_ERROR_PCT"], 5e-6)
    for r in load("sensitivity", 4):
        check("Sensitivity mW", 62 * r["IL_RMS_A"] ** 2, r["PL_COPPER_mW"], 0.0006)

    for r, voltage in zip(load("selected", 3), (3.0, 3.7, 4.2)):
        check("Battery", r["VBAT_V"], voltage)
        cases = [x for x in sweeps if x["VBAT_V"] == voltage]
        best = min(cases, key=lambda x: abs(x["VOUT_AVG_V"] - 12))
        check("Duty", r["DUTY"], best["DUTY"])
        vin, out = r["VIN_AVG_V"], r["VOUT_AVG_V"]
        pin, pout = r["PIN_W"], r["POUT_W"]
        supplied = pin + r["PGATE_NET_W"]
        ripple = 100 * (r["IL_MAX_A"] - r["IL_MIN_A"]) / r["IL_AVG_A"]
        check("Error", 100 * (out / 12 - 1), r["VOUT_ERROR_PCT"])
        check("Gain", out / vin, r["GAIN_ACTUAL"])
        check("Ripple", ripple, r["IL_RIPPLE_PCT"], 2e-7)
        check("Copper", .062 * r["IL_RMS_A"] ** 2, r["PL_COPPER_W"])
        check("Battery efficiency", 100 * pout / pin, r["ETA_BATTERY_PCT"])
        check("Partial efficiency", 100 * pout / supplied, r["ETA_PARTIAL_PCT"])
        check("Loss", supplied - pout, r["TOTAL_LOSS_W"])
        check("Budget", pout / .85 - supplied, r["PAUX_REMAIN_W"])
        # No voltage maxima supplied. Normalize the reported peak-to-peak spans.
        for node, mean, limit in (("VIN", vin, .030), ("VOUT", out, .120)):
            pp = r[node + "_PP_V"]
            if not 0 <= pp <= limit:
                raise ValueError(node)
            print(f"{voltage} V {node} ripple: {100 * pp / mean:.5f}%")
    saving = 483.14 - 102.11
    check("THB", saving, 381.03)
    check("Savings %", 100 * saving / 483.14, 78.86534, 1e-5)
    print("EXP-09 checks passed.")


if __name__ == "__main__":
    main()
