"""Refit the 29 regional paintings and check the held-out town predictions."""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

try:
    import numpy as np
    from PIL import Image, ImageDraw
    from pyproj import CRS, Geod, Transformer
    from scipy.interpolate import RBFInterpolator
except ImportError as exc:
    raise SystemExit("Install the packages in analysis/requirements.txt first.") from exc

HERE = Path(__file__).resolve().parent
LAMBERT = CRS.from_proj4(
    "+proj=lcc +lat_0=42 +lon_0=12.5 +lat_1=38 +lat_2=46 "
    "+x_0=0 +y_0=0 +ellps=WGS84 +datum=WGS84 +units=m +no_defs"
)
PROJECT = Transformer.from_crs(4326, LAMBERT, always_xy=True)
INVERT = Transformer.from_crs(LAMBERT, 4326, always_xy=True)
EARTH = Geod(ellps="WGS84")
TESTS = {"one": ("one_out_km", "one_uniform_km"),
         "clear25": ("clear25_km", "clear25_uniform_km")}


def xy(z: np.ndarray) -> np.ndarray:
    """Convert a right/down complex vector into an n × 2 matrix."""
    return np.stack((z.real, z.imag), axis=-1)


def lonlat(z: complex) -> tuple[float, float]:
    return INVERT.transform(float(z.real) * 1000, -float(z.imag) * 1000)


def distance(a: complex, b: complex) -> float:
    return EARTH.inv(*lonlat(a), *lonlat(b))[2] / 1000


def sample_grid(boundary: list[list[float]], step: int = 9) -> np.ndarray:
    """Sample within the original hand-drawn outline in 1/1000-width units."""
    height = 1 + max(1000, int(max(p[1] for p in boundary)))
    mask = Image.new("L", (1001, height))
    ImageDraw.Draw(mask).polygon([tuple(p) for p in boundary], fill=1)
    y, x = np.nonzero(np.asarray(mask)[::step, ::step])
    return step * (x + 1j * y)


def spline_fraction(knots: np.ndarray, values: np.ndarray, grid: np.ndarray,
                    scale: float, slope: complex) -> float:
    """Keep the largest tenth whose sampled relative area stays at least 4%."""
    # Recover radial and affine coefficients from the smoothed knot values.
    r = np.linalg.norm(knots[:, None] - knots[None, :], axis=-1)
    kernel = r**2 * np.log(np.where(r > 0, r, 1.0))
    tail = np.column_stack((np.ones(len(knots)), knots))
    system = np.block([[kernel, tail], [tail.T, np.zeros((3, 3))]])
    coef = np.linalg.solve(system, np.vstack((values, np.zeros((3, 2)))))

    # A thin-plate kernel r² log(r) has gradient (1 + log(r²)) * displacement.
    derivatives = []
    for batch in np.array_split(grid, 1 + len(grid) // 5000):
        delta = xy(batch)[:, None] * scale - knots
        r2 = np.sum(delta**2, axis=2)
        gradient = delta * (1 + np.log(np.where(r2 > 0, r2, 1.0)))[..., None]
        jac = (gradient.transpose(0, 2, 1) @ coef[:-3] + coef[-2:]) * scale
        derivatives.append((jac[..., 0] + 1j * jac[..., 1]) / slope)
    dx, dy = np.vstack(derivatives).T
    for tenth in range(10, -1, -1):
        t = tenth / 10
        area = (((1 - t) + dx * t).conjugate() * ((1 - t) * 1j + dy * t)).imag
        if area.min() >= 0.04:
            return t
    raise ArithmeticError("Could not compute the sampled area.")


def predict(x: np.ndarray, y: np.ndarray, query: complex, grid: np.ndarray,
            unit: float | None) -> tuple[complex, complex, float]:
    """Fit on training pairs only. Return smoothed and uniform positions."""
    u, v = x.mean(), y.mean()
    slope = np.vdot(x - u, y - v) / np.vdot(x - u, x - u).real
    uniform = slope * query + (v - slope * u)
    scale = (abs(slope) if unit is None else unit) / 100
    knots = xy(x) * scale
    spline = RBFInterpolator(knots, xy(y), kernel="thin_plate_spline",
                             degree=1, smoothing=0.03)
    fraction = spline_fraction(knots, spline(knots), grid, scale, slope)
    raw = complex(*spline(xy(np.array([query])) * scale)[0])
    return fraction * raw + (1 - fraction) * uniform, uniform, fraction


def score_panel(rows: list[dict], panel: dict, check: bool) -> list[dict]:
    x = np.array([complex(float(r["x_per_1000_width"]), float(r["y_per_1000_width"]))
                  for r in rows])
    targets = [PROJECT.transform(float(r["longitude"]), float(r["latitude"])) for r in rows]
    y = np.array([(east - 1j * north) / 1000 for east, north in targets])
    grid = sample_grid(panel["boundary"])
    scores = []
    for j, row in enumerate(rows):
        distances = np.array([distance(z, y[j]) for z in y])
        if check:
            excluded = [r["mark"] for r, d in zip(rows, distances) if d <= 25]
            if excluded != row["clear25_excluded_numbers"].split():
                raise ValueError(f"Incorrect 25 km exclusions at {row['id']}")
        for test, fields in TESTS.items():
            train = np.arange(len(rows)) != j if test == "one" else distances > 25
            eligible = train.sum() >= 4
            if eligible:
                centered = xy(x[train] - x[train].mean())
                spread = np.linalg.svd(centered, compute_uv=False)
                eligible = spread[0] > 0 and spread[-1] / spread[0] >= 0.025
            if not eligible:
                if check and any(row[f] for f in fields):
                    raise ValueError(f"Unexpected missing fit at {row['plate']}-{row['mark']} {test}")
                continue
            smooth, uniform, fraction = predict(x[train], y[train], x[j], grid, panel["km_per_unit"])
            errors = distance(smooth, y[j]), distance(uniform, y[j])
            # Stored errors are comparisons only. None enter the fit.
            if check:
                for field, value in zip(fields, errors):
                    if not row[field] or not np.isclose(value, float(row[field]), rtol=0, atol=1e-6):
                        raise ValueError(f"Mismatch at {row['plate']}-{row['mark']} {field}: {value}")
            lon, lat = lonlat(smooth)
            ulon, ulat = lonlat(uniform)
            scores.append(dict(plate=row["plate"], mark=row["mark"], name=row["name"],
                               test=test, training_count=int(train.sum()), spline_fraction=fraction,
                               smooth_lon=lon, smooth_lat=lat, uniform_lon=ulon, uniform_lat=ulat,
                               smooth_km=errors[0], uniform_km=errors[1]))
    return scores


def inputs(controls: Path, omit_tentative: bool = False) -> tuple[dict, dict]:
    """Read the regional inventory in plate and mark order."""
    panels = json.loads((HERE / "panels.json").read_text(encoding="utf-8"))
    by_plate = defaultdict(list)
    seen = set()
    with controls.open(encoding="utf-8-sig", newline="") as fp:
        for row in csv.DictReader(fp):
            if row["group"] == "Mosaic" and row["role"] == "control":
                key = int(row["plate"]), int(row["mark"])
                if key in seen:
                    raise ValueError(f"Duplicate plate and mark {key}")
                seen.add(key)
                width = float(row["image_width"])
                for axis in ("x", "y"):
                    raw = float(row[axis + "_px"]) * 1000 / width
                    normalized = float(row[axis + "_per_1000_width"])
                    if not np.isclose(raw, normalized, rtol=0, atol=1e-6):
                        raise ValueError(f"Inconsistent {axis} coordinate at {key}")
                if omit_tentative and row["tentative_note"].lower() == "true":
                    continue
                by_plate[str(int(row["plate"]))].append(row)
    if set(by_plate) != set(panels) or len(seen) != 588:
        raise ValueError("Regional paintings differ from the study inventory.")
    for rows in by_plate.values():
        rows.sort(key=lambda r: int(r["mark"]))
    return by_plate, panels


def prediction_order(row: dict) -> tuple[str, int, str]:
    """Use the same row order as the coastal edition downloads."""
    return row["plate"], int(row["mark"]), row["test"]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, default=HERE.parent / "data" / "controls.csv")
    parser.add_argument("--output", type=Path, help="Write predictions to a new CSV file.")
    parser.add_argument("--omit-tentative", action="store_true",
                        help="Omit tentative regional controls and refit the reduced sample.")
    args = parser.parse_args()
    by_plate, panels = inputs(args.controls, args.omit_tentative)
    scores = []
    for key, panel in panels.items():
        scores.extend(score_panel(by_plate[key], panel, check=not args.omit_tentative))
    expected = ([(577, 3.94, 6.65, 23, 29), (553, 7.09, 8.52, 18, 28)] if args.omit_tentative
                else [(588, 3.92, 6.61, 21, 29), (576, 7.06, 8.43, 18, 29)])
    for test, target in zip(TESTS, expected):
        subset = [r for r in scores if r["test"] == test]
        smoothed = median(r["smooth_km"] for r in subset)
        uniform = median(r["uniform_km"] for r in subset)
        codes = sorted({r["plate"] for r in subset})
        wins = 0
        for code in codes:
            local = [r for r in subset if r["plate"] == code]
            wins += median(r["smooth_km"] for r in local) < median(r["uniform_km"] for r in local)
        print(f"{test:7}  {len(subset)} predictions   smoothed {smoothed:.5f} km   "
              f"uniform {uniform:.5f} km   smoothed wins {wins}/{len(codes)}")
        if (len(subset), round(smoothed, 2), round(uniform, 2), wins, len(codes)) != target:
            raise ValueError(f"{test} differs from the reference results.")
    if args.output:
        with args.output.open("x", encoding="utf-8", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=list(scores[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(sorted(scores, key=prediction_order))


if __name__ == "__main__":
    main()
