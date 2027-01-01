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
    assert len(rows) == len(controls) == 709 and len(checks) == 14 and len(plates) == 40
    assert len({r["id"] for r in rows + checks}) == 723
    assert Counter(r["plate"] for r in checks) == {"01": 2, "10": 2, "18": 6, "22": 2, "37": 2}
    assert all(r["role"] == "check" and float(r["check_km"]) >= 0 for r in checks)
    assert all(r["role"] == "control" for r in rows)
    assert sum(r["tentative_note"] == "True" for r in rows) == 31
    assert Counter(r["group"] for r in rows) == {"Mosaic": 588, "Separate": 104, "Local perspective": 17}
    assert Counter(r["inside_cut"] for r in rows) == {"True": 676, "False": 16, "": 17}
    assert Counter(r["metric"] for r in rows) == {"smoothed": 692, "uniform": 17}
    assert {r["plate"] for r in plates} == {f"{i:02}" for i in range(1, 41)}
    for p in plates:
        subset = [r for r in rows if r["plate"] == p["plate"]]
        assert len(subset) == int(p["fitted_controls"])
        assert sum(r["plate"] == p["plate"] for r in checks) == int(p["check_n"])
        assert sum(r["tentative_note"] == "True" for r in subset) == int(p["explicit_tentative"])
        assert sum(r["inside_cut"] == "False" for r in subset) == int(p["outside_cut"] or 0)
        for field in ("subject", "group", "metric", "image_width", "image_height"):
            assert all(r[field] == p[field] for r in subset)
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
            feature = points[r["id"]]
            g = feature["geometry"]
            assert g == {"type":"Point", "coordinates":[float(r["longitude"]), float(r["latitude"])]}
            props = feature["properties"]
            for field in ("id", "plate", "mark", "name", "subject", "group", "metric", "geonames_id", "note"):
                assert props[field] == r[field]
            assert props["tentative"] == (r["tentative_note"] == "True")
            assert props["inside_cut"] == {"True": True, "False": False, "": None}[r["inside_cut"]]
            for field in ("image_width", "image_height", "x_px", "y_px", "one_out_km",
                          "one_uniform_km", "clear25_km", "clear25_uniform_km"):
                assert props[field] == (float(r[field]) if r[field] else None)
    assert [float(controls["22-3"][k]) for k in ("x_px", "y_px")] == [282, 953]
    regional = [r for r in rows if r["group"] == "Mosaic"]
    places = Counter(r["geonames_id"] for r in regional)
    assert "" not in places and len(places) == 520 and sum(n > 1 for n in places.values()) == 61
    assert len({(r["longitude"], r["latitude"]) for r in regional}) == 520
    assert sum(r["tentative_note"] == "True" for r in regional) == 11
    counts = Counter(r["plate"] for r in regional)
    assert len(counts) == 29 and (counts["07"], counts["09"], counts["16"]) == (19, 27, 19)
    for mark, town in (("34-1", "Cagliari"), ("35-5", "Augusta"), ("35-8", "Marsala")):
        assert controls[mark]["name"] == town and controls[mark]["inside_cut"] == "True"
    predictions = table("results/regional-predictions.csv")
    assert len(predictions) == 1164
    for test, col, unif, expected in [
        ("one", "one_out_km", "one_uniform_km", (588, 3.92, 6.61)),
        ("clear25", "clear25_km", "clear25_uniform_km", (576, 7.06, 8.43)),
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
            excluded = 1 if test == "one" else len(c["clear25_excluded_numbers"].split())
            assert int(r["training_count"]) == counts[c["plate"]] - excluded
            props = lines[key]["properties"]
            assert props["id"] == key and props["tentative"] == (c["tentative_note"] == "True")
            for field in ("plate", "mark", "name", "test"):
                assert props[field] == r[field]
            for field in ("training_count", "spline_fraction", "smooth_km", "uniform_km"):
                assert props[field] == float(r[field])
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
    print("Verified 40 paintings, 709 controls, 14 checks, 1,164 regional predictions and 5,928 shore pairs.")


if __name__ == "__main__":
    verify()
