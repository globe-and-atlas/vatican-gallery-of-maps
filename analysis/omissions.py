"""Recompute the four regional omission tables from the control pairs."""
from __future__ import annotations

import csv
from math import isclose
from statistics import median

import replay

TESTS = {"one": "one", "clear25": "clear"}


def index(scores: list[dict], test: str) -> dict:
    return {(r["plate"], r["mark"]): r for r in scores if r["test"] == test}


def middle(cases: dict, keys: set, column: str = "smooth_km") -> float:
    return median(cases[key][column] for key in keys)


def largest(a: dict, b: dict, shared: set) -> tuple[float, str]:
    return max((abs(a[k]["smooth_km"] - b[k]["smooth_km"]), a[k]["name"]) for k in shared)


def tables(groups: dict, panels: dict, scores: list[dict]) -> dict[str, list[dict]]:
    """Refit only the affected plates. Match test cases by plate and original mark."""
    full = {key: [r for r in scores if int(r["plate"]) == int(key)] for key in panels}
    flagged = {key: [r["mark"] for r in rows if r["tentative_note"] == "True"]
               for key, rows in groups.items()}

    def omit(plate: str, marks: list[str]) -> list[dict]:
        rows = [r for r in groups[plate] if r["mark"] not in marks]
        if len(groups[plate]) - len(rows) != len(marks):
            raise ValueError(f"Unknown or repeated mark in {plate}: {marks}")
        return replay.score_panel(rows, panels[plate], check=False)

    reduced = [case for k in panels
               for case in (omit(k, flagged[k]) if flagged[k] else full[k])]
    sardinia = omit("34", ["8", "15"])  # Orosei and Galtellì
    tentative, east, sensitivity, grouped = [], [], [], []
    for test, label in TESTS.items():
        a, b = index(scores, test), index(reduced, test)
        same = a.keys() & b.keys()
        for sample, cases, keys in [
            ("full", a, set(a)), ("matched full", a, same),
            ("matched reduced", b, same), ("reduced", b, set(b)),
        ]:
            tentative.append(dict(test=label, sample=sample, paintings=len({p for p, _ in keys}),
                                  n=len(keys), smoothed_km=middle(cases, keys),
                                  uniform_km=middle(cases, keys, "uniform_km")))
        for base, area, before in [
            ("full", "regional", a), ("full", "Sardinia", index(full["34"], test)),
            ("reduced", "regional", b),
        ]:
            after = {k: r for k, r in before.items() if k[0] != "34"} | index(sardinia, test)
            keys = before.keys() & after.keys()
            east.append(dict(test=label, base=base, area=area, n=len(keys),
                             same_before_km=middle(before, keys),
                             same_without_km=middle(after, keys),
                             same_without_uniform_km=middle(after, keys, "uniform_km")))

    # In addition to individual tentative marks, test six Liguria marks together
    # and four individual island towns. The grouped table uses specific subsets.
    six = ["1", "2", "3", "4", "5", "6"]
    extra = {"22": [six], "34": [["8"], ["15"], ["27"]], "35": [["1"]]}
    group_trials = {"14": [flagged["14"]], "22": [["1", "5", "6"], six, ["3"]]}
    for plate in panels:
        singles = [[x] for x in flagged[plate]] + extra.get(plate, [])
        trials = group_trials.get(plate, [])
        for drop in trials + [marks for marks in singles if marks not in trials]:
            omitted = omit(plate, drop)
            names = ", ".join(r["name"] for r in groups[plate] if r["mark"] in drop)
            row = dict(plate=plate.zfill(2), excluded=names, series="Mosaic", count_removed=len(drop))
            for test, label in TESTS.items():
                before = {k: r for k, r in index(full[plate], test).items() if k[1] not in drop}
                after = index(omitted, test)
                shared = before.keys() & after.keys()
                lost = len(before.keys() - after.keys())
                original = middle(before, shared) if shared else ""
                revised = middle(after, shared) if shared else ""
                delta, town = largest(before, after, shared) if shared else ("", "")
                if drop in trials:
                    grouped.append(dict(
                        plate=row["plate"], omit=names, test=label, n=len(shared), before=original,
                        before_uniform=middle(before, shared, "uniform_km") if shared else "",
                        after=revised, after_uniform=middle(after, shared, "uniform_km") if shared else "",
                        unscorable=lost, largest_delta_km=delta, most_affected=town))
                if drop in singles:
                    other = [r["smooth_km"] for r in scores
                             if r["test"] == test and r["plate"] != row["plate"]]
                    pooled = median(other + [r["smooth_km"] for r in after.values()])
                    values = dict(common=len(shared), lost=lost, before=original, without=revised,
                                  change=revised - original, largest_abs_change=delta, where=town,
                                  regional_without=pooled)
                    row.update({label + "_" + k: v for k, v in values.items()})
            if drop in singles:
                sensitivity.append(row)
    return {"tentative-exclusions": tentative, "eastern-sardinia": east,
            "sensitivity": sensitivity, "group-exclusions": grouped}


def main() -> None:
    root = replay.HERE.parent
    groups, panels = replay.inputs(root / "data" / "controls.csv")
    scores = [case for k in panels for case in replay.score_panel(groups[k], panels[k], True)]
    for name, rows in tables(groups, panels, scores).items():
        with (root / "results" / (name + ".csv")).open(encoding="utf-8", newline="") as fp:
            saved = [r for r in csv.DictReader(fp) if r.get("series", "Mosaic") == "Mosaic"]
        for actual, reference in zip(rows, saved, strict=True):
            for key, value in actual.items():
                if isinstance(value, float):
                    match = isclose(value, float(reference[key]), abs_tol=1e-6, rel_tol=0)
                else:
                    match = str(value) == reference[key]
                if not match:
                    raise ValueError(f"{name}, {key}: expected {reference[key]}, got {value}")
        print(f"{name}: verified {len(rows)} regional rows")


if __name__ == "__main__":
    main()
