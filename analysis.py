"""Summarize the selected Fusion-DC supporting experiments."""
import csv
from collections import defaultdict
from math import dist, isclose
from pathlib import Path
from statistics import mean, stdev


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def mesh_summary(folder):
    groups = defaultdict(list)
    for row in records(folder / "case_metrics.csv"):
        groups[row["forward_elements"], row["method"]].append(row)
    archived = records(folder / "mean_metrics.csv")
    assert len(groups) == len(archived) == 18
    for row in archived:
        group = groups[row["forward_elements"], row["method"]]
        assert len(group) == len({r["id"] for r in group}) == 4
        for metric in ("ssim", "cc", "psnr", "re", "r_rel", "r_abs"):
            value = mean(float(case[metric]) for case in group)
            assert isclose(value, float(row[metric]), rel_tol=1e-12, abs_tol=1e-12)
    return [row for row in archived if row["method"] == "Fusion-DC"]


def fixed_placement(folder):
    groups = defaultdict(list)
    for row in records(folder / "acquisitions.csv"):
        with (folder / row["file"]).open(newline="") as stream:
            voltage = [float(values[2]) for values in csv.reader(stream)]
        assert len(voltage) == 208
        assert int(row["repeat"]) == len(groups[row["group"]]) + 1
        groups[row["group"]].append(voltage)
    assert len(groups["empty"]) == len(groups["target"]) == 5
    reference = [mean(channel) for channel in zip(*groups["empty"])]
    norms = [dist(row, reference) for row in groups["target"]]
    archived = records(folder / "voltage_norms.csv")
    assert len(archived) == len(norms)
    assert all(isclose(value, float(row["norm"]), rel_tol=1e-12)
               for value, row in zip(norms, archived))
    return mean(norms), stdev(norms)
