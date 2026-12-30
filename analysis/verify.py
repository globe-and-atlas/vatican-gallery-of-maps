"""Check this release with the Python standard library, without refitting the panels."""
from __future__ import annotations

import csv
import json
from collections import Counter
from math import isclose
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]


def table(name: str) -> list[dict]:
    with (ROOT / name).open(encoding="utf-8", newline="") as fp:
        return list(csv.DictReader(fp))


def layer(name: str) -> dict:
    data = json.loads((ROOT / "data" / (name + ".geojson")).read_text(encoding="utf-8"))
    features = {f["id"]: f for f in data["features"]}
    assert data["type"] == "FeatureCollection" and len(features) == len(data["features"])
    return features


def verify() -> None:
    if not __debug__:
        raise RuntimeError("Use standard Python without -O to enable validation.")
    rows = table("data/controls.csv")
    controls = {r["id"]: r for r in rows}
    checks = table("data/checks.csv")
    plates = table("data/paintings.csv")
    assert len(rows) == len(controls) == 699 and len(checks) == 14 and len(plates) == 40
    assert len({r["id"] for r in rows + checks}) == 713
    assert all(r["role"] == "check" and float(r["check_km"]) >= 0 for r in checks)
    assert all(r["role"] == "control" for r in rows)
    assert sum(r["tentative_note"] == "True" for r in rows) == 31
    assert Counter(r["group"] for r in rows) == {"Mosaic": 578, "Separate": 104, "Local perspective": 17}
    assert {r["plate"] for r in plates} == {f"{i:02}" for i in range(1, 41)}
    for p in plates:
        subset = [r for r in rows if r["plate"] == p["plate"]]
        assert len(subset) == int(p["fitted_controls"])
        assert sum(r["plate"] == p["plate"] for r in checks) == int(p["check_n"])
        assert sum(r["tentative_note"] == "True" for r in subset) == int(p["explicit_tentative"])
        for key in ("one_out", "clear25"):
            scores = [float(r[key+"_km"]) for r in subset if r[key+"_km"]]
            assert len(scores) == int(p[key+"_n"])
            if scores:
                assert isclose(median(scores), float(p[key+"_median_km"]), abs_tol=1e-7)
    points = layer("controls")
    assert points.keys() == controls.keys()
    for r in rows + checks:
        assert r["id"] == r["plate"] + "-" + r["mark"]
        assert 0 <= float(r["x_px"]) <= int(r["image_width"])
        assert 0 <= float(r["y_px"]) <= int(r["image_height"])
        for axis in ("x", "y"):
            # Some pixel coordinates were printed to five decimal places.
            px = float(r[axis+"_per_1000_width"]) * int(r["image_width"]) / 1000
            assert isclose(float(r[axis+"_px"]), px, rel_tol=0, abs_tol=0.00000501)
        if r["role"] == "control":
            g = points[r["id"]]["geometry"]
            assert g == {"type":"Point", "coordinates":[float(r["longitude"]), float(r["latitude"])]}
    assert [float(controls["22-3"][k]) for k in ("x_px", "y_px")] == [282, 953]
    regional = [r for r in rows if r["group"] == "Mosaic"]
    assert len({r["geonames_id"] for r in regional}) == 511
    predictions = table("results/regional-predictions.csv")
    assert len(predictions) == 1144
    for test, col, unif, expected in [
        ("one", "one_out_km", "one_uniform_km", (578, 3.87, 6.53)),
        ("clear25", "clear25_km", "clear25_uniform_km", (566, 7.10, 8.34)),
    ]:
        lines = layer("errors-" + test)
        cases = [r for r in predictions if r["test"] == test]
        assert len(lines) == len(cases) == expected[0]
        assert set(lines) == {r["id"] for r in regional if r[col]}
        assert set(lines) == {r["plate"] + "-" + r["mark"] for r in cases}
        for r in cases:
            key = r["plate"] + "-" + r["mark"]
            c = controls[key]
            assert c["name"] == r["name"]
            assert abs(float(c[col]) - float(r["smooth_km"])) < 1e-6
            assert abs(float(c[unif]) - float(r["uniform_km"])) < 1e-6
            start = [float(r["smooth_lon"]), float(r["smooth_lat"])]
            end = points[key]["geometry"]["coordinates"]
            assert lines[key]["geometry"] == {"type":"LineString", "coordinates":[start, end]}
        assert tuple(round(median(float(r[k]) for r in cases), 2)
                     for k in ("smooth_km", "uniform_km")) == expected[1:]
    shore = table("results/shore-pairs.csv")
    assert len(shore) == 5928
    for r in table("results/shore-summary.csv"):
        for method in ["uniform_km", "smoothed_km"]:
            value = median(float(t[r["variant"] + "_" + method]) for t in shore)
            assert abs(value - float(r[method])) < 1e-6
    print("Verified 40 paintings, 699 controls, 14 checks, 1,144 regional predictions and 5,928 shore pairs.")


if __name__ == "__main__":
    verify()
