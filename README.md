# The Vatican Gallery of Maps

**Globe & Atlas · 40 paintings · 699 control points · 14 additional checks**

How much of Italy can we recover from the towns painted on the Vatican’s walls? This is the data companion to *What shape was Italy on the walls of the Vatican?* It pairs a mark on a photograph with a proposed modern location, then asks how closely the other marks predict it.

[Original study data · v1.0.0 ZIP](https://github.com/globe-and-atlas/vatican-gallery-of-maps/archive/refs/tags/v1.0.0.zip) · [Download the control CSV](https://raw.githubusercontent.com/globe-and-atlas/vatican-gallery-of-maps/v1.1.0/data/controls.csv) · [Explore the points](data/controls.geojson) · [Read the field guide](DATA.md)

## Download the georeferenced paintings

[Italy mosaic · 10 MB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.1.0/italy-mosaic.tif) · [Source index · 116 kB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.1.0/italy-source-ids.tif) · [All 41 GeoTIFFs · 107 MB ZIP](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.1.0/vatican-gallery-geotiffs-v1.1.0.zip)

[Choose an individual painting](geotiffs/README.md) or [check its credits](geotiffs/sources.csv). The mosaic joins 29 regional paintings. The index identifies the painting behind each visible pixel. Seven separate maps and three perspective details are also available. Elba’s photograph is rights reserved and stays out of the image release.

The GeoTIFFs live in the [v1.1.0 release](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.1.0). GitHub’s automatic source archives contain the measurements, documentation and code. For the images, use the links above.

## Try it with Arcola

Find **22-3** in the [register](data/controls.csv). On [George M. Groutas’s photograph of Liguria](https://www.flickr.com/photos/jorge-11/48127159847/), look near the fork of the river on the left. At the study size of 2,048 × 1,365 pixels, the roofs at (288, 973) belong to Vezzano. Arcola is one cluster higher, at (282, 953).

Moving that single point reduced Arcola’s own prediction error from 5.30 to 3.41 km. It also made the prediction for nearby Brugnato worse, from 2.61 to 4.49 km. The [paired measurements](results/ferrara-liguria.csv) show what changed for the other towns.

## Open the maps

| File | What it contains |
|---|---|
| [Paintings](data/paintings.csv) | One row for each of 40 paintings with source, credit, working dimensions and median errors |
| [Controls](data/controls.csv) · [GeoJSON](data/controls.geojson) | 699 image and ground pairs, including 31 explicitly tentative identifications |
| [Checks](data/checks.csv) | 14 marks kept out of the corresponding fits |
| [One mark withheld](data/errors-one.geojson) | 578 lines from the smoothed prediction to the modern reference |
| [Neighborhood withheld](data/errors-clear25.geojson) | 566 lines after removing marks within 25 km |
| [Predictions](results/regional-predictions.csv) | Endpoints and misses for both placement methods |
| [Analysis](analysis/README.md) | A reproducible refit of the 29 regional paintings, including a test omitting tentative controls |

In QGIS, drag in the three GeoJSON files. Select features by `plate` or `id`. Use the line layers one at a time and color by `smooth_km`. The arrows you can add to the line ends will point toward the modern targets. For GIS programs that read delimited text, use longitude as X, latitude as Y and WGS84 (EPSG:4326). The photograph’s pixel coordinates live in a separate coordinate system.

## What the measurements say

The regional mosaic uses 578 painted appearances of 511 distinct modern places. Each painting has its own fit. The additional 104 controls on eight separate studies and 17 controls on three perspective views stay outside these regional numbers.

| Withheld from the fit | Predictions | Uniform median | Smoothed median | Paintings favoring smoothing |
|---|---:|---:|---:|---:|
| One mark | 578 | 6.53 km | 3.87 km | 21 of 29 |
| The mark and its neighbors within 25 km | 566 | 8.34 km | 7.10 km | 18 of 29 |

Each median pools individual predictions. In twelve neighborhood tests, too few well-spaced controls survived. Excluding the eleven explicitly tentative regional marks gives smoothed medians of 3.93 km and 7.10 km on smaller samples. [Compare the same surviving marks](results/tentative-exclusions.csv).

A median miss measures our ability to place a painted feature using the other marks. It combines the painting, camera angle, choice of symbol and modern reference. A harbor can change and a town center can move. The distance alone cannot assign an error to the original mapmaker.

## Check the study

Run `python3 analysis/verify.py` with the standard library to check the public files. To refit the regional paintings from the control pairs, follow the [replay instructions](analysis/README.md). No source photographs are required. The [field guide](DATA.md) covers the coastline measurements, exclusion tests, coordinate conventions and limitations.

## Citation and reuse

Globe & Atlas (2026). *The Vatican Gallery of Maps. Georeferenced paintings and regional mosaic*, [version 1.1.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.1.0). Image adaptations use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Include the [image credits and reuse notes](geotiffs/README.md#credit-and-reuse).

Globe & Atlas (2026). *The Vatican Gallery of Maps. Control points and georeferencing tests*, version 1.0.0. [Permanent edition](https://github.com/globe-and-atlas/vatican-gallery-of-maps/tree/v1.0.0).

This exploratory study used AI assistance for reading, analysis and verification. Corrections are welcome. Please identify the painting, mark and supporting visual evidence.

Globe & Atlas’s original measurements and writing are available under [CC BY 4.0](LICENSE). The analysis code uses the [MIT License](LICENSE-CODE). The combined database is available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Includes [GeoNames](https://www.geonames.org/), [ISPRA](https://sinacloud.isprambiente.it/arcgisadv/rest/services/coste/Assetto_costiero_anno_2020/FeatureServer) and [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright). See [credits and scope](SOURCES.md). The linked photographs remain with their respective creators.
