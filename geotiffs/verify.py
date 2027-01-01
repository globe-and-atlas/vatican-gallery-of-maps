"""Verify the extracted Gallery GeoTIFFs locally against the adjacent catalog.csv."""

from __future__ import annotations

import argparse
import csv
import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
MOSAIC = "italy-mosaic.tif"
INDEX = "italy-source-ids.tif"


def verify_files(folder: Path) -> list[dict]:
    with (HERE / "catalog.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    names = {row["filename"] for row in rows}
    if len(rows) != 41 or len(names) != 41 or not {MOSAIC, INDEX} <= names:
        raise ValueError("Expected 39 painting files, a mosaic and a source index")
    with (HERE / "sources.csv").open(encoding="utf-8", newline="") as stream:
        eligible = {r["plate"] for r in csv.DictReader(stream) if r["image_in_release"] == "yes"}
    if eligible != {f"{i:02d}" for i in range(1, 41) if i != 18}:
        raise ValueError("Unexpected image permissions")
    if {r["plate"] for r in rows if r["filename"] not in (MOSAIC, INDEX)} != eligible:
        raise ValueError("Unexpected painting numbers")
    manifest = "".join(f"{r['sha256']}  {r['filename']}\n" for r in rows)
    if manifest != (HERE / "SHA256SUMS").read_text(encoding="utf-8"):
        raise ValueError("SHA256SUMS disagrees with catalog.csv")
    for row in rows:
        name = row["filename"]
        if Path(name).name != name or not name.endswith(".tif"):
            raise ValueError(f"Invalid catalog filename {name!r}")
        path = folder / name
        if path.stat().st_size != int(row["bytes"]):
            raise ValueError(f"{name} has the wrong file size")
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"{name} failed SHA-256 verification")
    print(f"Verified byte sizes and SHA-256 digests for {len(rows)} GeoTIFFs.")
    return rows


def verify_pixels(folder: Path, rows: list[dict]) -> None:
    import numpy as np
    import rasterio
    from PIL import Image

    with rasterio.open(folder / MOSAIC) as mosaic, rasterio.open(folder / INDEX) as index:
        grid, crs = mosaic.transform, mosaic.crs
        if not crs or (grid, crs, mosaic.shape) != (index.transform, index.crs, index.shape):
            raise ValueError("Mosaic and source index grids differ")
        if index.nodata != 0 or index.count != 1 or mosaic.count != 4:
            raise ValueError("Expected an RGBA mosaic and one index band with zero as NoData")
        if mosaic.tags().get("controls") != "588":
            raise ValueError("Expected 588 regional controls")
        ids = index.read()[0]
        rgba = mosaic.read().transpose(1, 2, 0)
    if not np.array_equal(rgba[:, :, 3], (ids != 0) * 255):
        raise ValueError("Mosaic opacity disagrees with source coverage")

    sources = {int(r["plate"]): r for r in rows if r["group"] == "Mosaic"}
    if len(sources) != 29 or set(np.unique(ids)) != set(sources) | {0}:
        raise ValueError("Source IDs differ from the 29 regional painting numbers")
    counts = np.bincount(ids.ravel())
    if counts[1:].sum() != 2_805_628:
        raise ValueError("Unexpected national coverage")

    controls = 0
    for row in rows:
        name = row["filename"]
        with rasterio.open(folder / name) as layer:
            affine = tuple(float(row[f"affine_{k}"]) for k in "abcdef")
            shape = tuple(int(row[k]) for k in ("bands", "height", "width"))
            if (layer.crs != crs or (layer.count, *layer.shape) != shape
                    or not np.allclose(layer.transform[:6], affine, atol=1e-8, rtol=0)):
                raise ValueError(f"{name} disagrees with the catalog grid")
            tags = layer.tags()
            if tags.get("edition") != "v1.2.0" or tags.get("plate", "") != row["plate"]:
                raise ValueError(f"{name} has incorrect edition or plate metadata")
            if row["group"] == "Mosaic":
                controls += int(tags["controls"])
    if controls != 588:
        raise ValueError("Regional control counts differ from the mosaic")

    coverage = np.zeros_like(ids, dtype=bool)
    for plate, row in sources.items():
        name = row["filename"]
        with rasterio.open(folder / name) as source:
            if source.crs != crs or source.count != 4 or source.tags()["plate"] != row["plate"]:
                raise ValueError(f"{name} has inconsistent source metadata")
            # The article rounds the origin and size independently on the mosaic grid.
            transform = ~grid * source.transform
            x, y = round(transform.c), round(transform.f)
            w, h = round(transform.a * source.width), round(transform.e * source.height)
            image = Image.fromarray(source.read().transpose(1, 2, 0))
        area = np.s_[y : y + h, x : x + w]
        selected = ids[area] == plate
        expected = int(row["source_pixels_in_mosaic"])
        if counts[plate] != expected or selected.sum() != expected:
            raise ValueError(f"{name} has an unexpected pixel count or footprint")
        resized = np.asarray(image.resize((w, h), Image.Resampling.LANCZOS))
        coverage[area] |= resized[:, :, 3] > 127
        pixels = resized[selected]
        matches = np.array_equal(pixels[:, :3], rgba[area][selected, :3])
        if np.any(pixels[:, 3] <= 127) or not matches:
            raise ValueError(f"{name} disagrees with the visible mosaic pixels")
    if not np.array_equal(coverage, ids != 0):
        raise ValueError("The regional cutlines do not cover precisely the indexed cells")
    print(f"Matched {counts[1:].sum():,} visible mosaic pixels to {len(sources)} paintings.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=HERE,
                        help="directory containing the TIFFs (defaults to this script's directory)")
    parser.add_argument("--pixels", action="store_true",
                        help="compare source pixels using Rasterio, NumPy and Pillow")
    args = parser.parse_args()
    try:
        rows = verify_files(args.folder)
        if args.pixels:
            verify_pixels(args.folder, rows)
    except (OSError, ValueError, KeyError, ImportError) as error:
        parser.exit(1, f"Verification failed. {error}\n")


if __name__ == "__main__":
    main()
