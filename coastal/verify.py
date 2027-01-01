"""Recover the paired coastal comparisons and full-fit movements from the public points."""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "analysis"))
import replay as r

# Last original mark, additions, local checks.
COUNTS = {"16": (15, 4, 5), "7": (16, 3, 4), "9": (24, 3, 6)}


def read(name: str) -> list[dict]:
    with (HERE / name).open(encoding="utf-8", newline="") as fp:
        return list(csv.DictReader(fp))


def require(test: bool, label: str):
    if not test:
        raise ValueError(label)


def equal(a, b, label: str):
    require(math.isclose(float(a), float(b), rel_tol=0, abs_tol=1e-6), f"{label}: {a} vs {b}")


def ground(lon, lat) -> complex:
    east, north = r.PROJECT.transform(float(lon), float(lat))
    return (east - 1j * north) / 1000


def fit(rows, panel):
    x = r.np.array([complex(float(p["x_per_1000_width"]), float(p["y_per_1000_width"])) for p in rows])
    y = r.np.array([ground(p["longitude"], p["latitude"]) for p in rows])
    grid = r.sample_grid(panel["boundary"])
    return lambda q: r.predict(x, y, q, grid, panel["km_per_unit"])


def inspect(code, rows, panel, original):
    n, additions, checks = COUNTS[code]
    lagoon = code == "16"
    full = fit(rows, panel)
    previous = fit(rows[:n], original)
    require(len(rows) == n + additions, code)
    records = read("lagoon.csv") if lagoon else [p for p in read("checks.csv") if p["plate"] == code]
    x, y = ("native_x", "native_y") if lagoon else ("x", "y")
    old, new = ("old_km", "new_km") if lagoon else ("before_km", "after_km")
    tested, added = {}, {}
    for p in records:
        name = p["name"]
        width = 3840 if lagoon else float(p["width"])
        q = complex(float(p[x]), float(p[y])) * 1000 / width
        target = ground(p["lon"], p["lat"])
        distances = []
        for model, prefix, field in ((previous, "old", old), (full, "new", new)):
            predicted = model(q)[0]
            for key, value in zip(("lon", "lat"), r.lonlat(predicted)):
                equal(value, p[prefix + "_" + key], name + " " + prefix + " " + key)
            distances.append(r.distance(predicted, target))
            equal(distances[-1], p[field], name + " " + field)
        linked = [a for a in rows if a["geonames_id"] == p["geonames_id"]]
        if p["role"] == ("anchor" if lagoon else "trial"):
            require(len(linked) == 1 and linked[0] in rows[n:], name)
            a = linked[0]
            require(a["name"] == name, name)
            equal(q.real, a["x_per_1000_width"], name + " x")
            equal(q.imag, a["y_per_1000_width"], name + " y")
            equal(a["longitude"], p["lon"], name + " lon")
            equal(a["latitude"], p["lat"], name + " lat")
            added[a["id"]] = name
        else:
            require(p["role"] == ("withheld" if lagoon else "check") and not linked, name)
            require(distances[1] < distances[0], name)
            tested[name] = distances
    require((len(records), len(added), len(tested)) == (additions + checks, additions, checks), code)

    pairs = read("friuli-paired.csv") if lagoon else [
        p for p in read("coasts-paired.csv") if int(p["plate"]) == int(code)]
    paired = {(p["name"], p["test"]): p for p in pairs}
    require(len(paired) == len(pairs) == 2 * n, code)
    for prefix, training, geometry in (("old", rows[:n], original), ("new", rows, panel)):
        scores = r.score_panel(training, geometry, False)
        matched = [s for s in scores if int(s["mark"]) <= n]
        require(len(matched) == len(paired), code + " missing scores")
        for score in matched:
            record = paired[score["name"], score["test"]]
            if not lagoon:
                require(score["mark"] == record["mark"], score["name"])
            for field in ("smooth_km", "uniform_km"):
                equal(score[field], record[prefix + "_" + field], score["name"] + " " + field)
    a, b = map(median, zip(*tested.values()))
    print(f"Plate {int(code):02d}: +{len(added)} controls, {len(paired)} paired tests, "
          f"{checks} local checks, median {a:.2f} to {b:.2f} km")


def calabria_trial(rows, panel):
    """Test the two additional symbols, scoring only the same 19 original towns."""
    trial = list(rows)
    for p in read("checks.csv"):
        if p["plate"] != "7" or p["name"] not in {"Roseto Capo Spulico", "Amendolara"}:
            continue
        trial.append(dict(plate="07", mark=str(len(trial) + 1), name=p["name"],
                          x_per_1000_width=1000 * float(p["x"]) / float(p["width"]),
                          y_per_1000_width=1000 * float(p["y"]) / float(p["width"]),
                          longitude=p["lon"], latitude=p["lat"]))
    require(len(trial) == 21, "Calabria trial inventory")
    scores = r.score_panel(trial, panel, False)
    same = [s["smooth_km"] for s in scores if int(s["mark"]) <= 19 and s["test"] == "clear25"]
    require(len(same) == 19 and round(median(same), 2) == 19.10, "Calabria trial")
    current = median(float(p["clear25_km"]) for p in rows)
    print(f"Calabria trial, same 19 neighborhood tests: {current:.2f} to {median(same):.2f} km")


def main():
    groups, panels = r.inputs(HERE.parent / "data" / "controls.csv")
    earlier = json.loads((HERE / "previous-panels.json").read_text(encoding="utf-8"))
    for code in COUNTS:
        inspect(code, groups[code], panels[code], earlier.get(code, panels[code]))
    calabria_trial(groups["7"], panels["7"])
    shifts = read("shifts-coasts.csv")
    remaining = {p["id"]: float(p["km"]) for p in shifts}
    require(len(shifts) == len(remaining) == 588, "Movement table size")
    for code, rows in groups.items():
        model = fit(rows, panels[code])
        for row in rows:
            q = complex(float(row["x_per_1000_width"]), float(row["y_per_1000_width"]))
            smooth, uniform, _ = model(q)
            equal(r.distance(smooth, uniform), remaining.pop(row["id"]), row["id"])
    require(not remaining, "Unmatched movements")
    values = [float(p["km"]) for p in shifts]
    print(f"{len(values)} movements, median {median(values):.2f} km, {sum(x > 10 for x in values)} over 10 km")


if __name__ == "__main__":
    main()
