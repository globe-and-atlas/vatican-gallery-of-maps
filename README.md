# The Vatican Gallery of Maps

**Globe & Atlas · [Coastal edition v1.2.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.2.0) · 40 paintings · 709 control points**

[Fly from Florence to Etna in 3D](https://zeropagelabs.com/experiments/painted-italy/#tour) · [Explore the flat mosaic](https://globe-and-atlas.github.io/vatican-gallery-of-maps/) · [Download the controls CSV](https://raw.githubusercontent.com/globe-and-atlas/vatican-gallery-of-maps/v1.2.0/data/controls.csv) · [Research and code ZIP](https://github.com/globe-and-atlas/vatican-gallery-of-maps/archive/refs/tags/v1.2.0.zip)

How well can we place a town on a Renaissance map if we hide its modern location? We matched painted towns to modern coordinates, fitted each painting separately and measured how far each prediction landed from the town.

The Italy mosaic joins **29 regional paintings using 588 control points**. Those painted marks represent **520 distinct places**. [Narni appears four times](https://zeropagelabs.com/experiments/painted-italy/#narni). Find `13-7`, `21-2`, `27-7` and `38-2` in the [register](data/controls.csv) to see how four symbols on different walls share one modern coordinate. The other 121 controls belong to eight separate studies and three perspective views.

## Download the georeferenced paintings

[Italy mosaic · 10.06 MB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/italy-mosaic.tif) · [Source index · 117 kB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/italy-source-ids.tif) · [All 41 GeoTIFFs · 108 MB ZIP](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/vatican-gallery-geotiffs-v1.2.0.zip) · [Individual paintings](geotiffs/README.md) · [Image credits](geotiffs/sources.csv)

The index identifies the painting behind each visible pixel. The archive contains the mosaic, its index and 39 individual images. Elba’s photograph is rights reserved and stays out of the image release. Use the GeoTIFF ZIP for imagery. GitHub’s source ZIP contains the data, viewer, documentation and code.

## What changed on the coasts

Four new controls bring Friuli down to the Venetian lagoon. Three more on Nearer Calabria and three on Campania bring the total to 709. Changing the crop on Sardinia and Sicily recovered Cagliari, Marsala and Augusta without moving their control points.

[Hide Venice](https://zeropagelabs.com/experiments/painted-italy/#point=16-16&mode=one) to see where the other towns place it. The miss is 2.10 km. [Hide nearby Chioggia as well](https://zeropagelabs.com/experiments/painted-italy/#point=16-16&mode=clear25) and the miss grows to 3.93 km. The [coastal comparisons](coastal/README.md) show where the new controls helped and where inland predictions got worse.

## What the measurements say

The uniform model translates, rotates and scales a painting while preserving its shape. The second model also allows local stretching with a screened thin-plate spline. Both use the same towns in each test and an Italy-centered Lambert conformal conic projection. We measured the final distances on the WGS84 ellipsoid.

| Withheld from the fit | Predictions | Uniform median | Smoothed median | Paintings favoring smoothing |
|---|---:|---:|---:|---:|
| One mark | 588 | 6.61 km | 3.92 km | 21 of 29 |
| The mark and its neighbors within 25 km | 576 | 8.43 km | 7.06 km | 18 of 29 |

Each median pools individual predictions. In twelve neighborhood tests, too few well-spaced controls survived. Excluding the eleven explicitly tentative regional marks gives smoothed medians of 3.94 km and 7.09 km on smaller samples. [Compare the same surviving marks](results/tentative-exclusions.csv).

With every regional control included, stretching [moved the marks](coastal/shifts-coasts.csv) a median of **5.04 km** relative to uniform placement. Of the 588 marks, 117 moved more than 10 km. This describes how much the mosaic changed shape. The prediction tests above measure what we can infer about a hidden town.

A miss combines the painting, camera angle, choice of symbol and modern reference. A harbor can change and a town center can move. The distance alone cannot assign an error to the original mapmaker.

## Try it with Arcola

Find **22-3** in the [register](data/controls.csv). On [George M. Groutas’s photograph of Liguria](https://www.flickr.com/photos/jorge-11/48127159847/), look near the fork of the river on the left. At the study size of 2,048 × 1,365 pixels, the roofs at (288, 973) belong to Vezzano. Arcola is one cluster higher, at (282, 953).

Moving that single point reduced Arcola’s own prediction error from 5.30 to 3.41 km. It also made the prediction for nearby Brugnato worse, from 2.61 to 4.49 km. The [paired measurements](results/ferrara-liguria.csv) show what changed for the other towns.

## Open the maps

| File | What it contains |
|---|---|
| [Paintings](data/paintings.csv) | One row for each of 40 paintings with source, credit, working dimensions and median errors |
| [Controls](data/controls.csv) · [GeoJSON](data/controls.geojson) | 709 image and ground pairs, including 31 explicitly tentative identifications |
| [Checks](data/checks.csv) | 14 original checks kept out of the corresponding fits, separate from the [15 coastal checks](coastal/README.md) |
| [One mark withheld](data/errors-one.geojson) | 588 lines from the smoothed prediction to the modern reference |
| [Neighborhood withheld](data/errors-clear25.geojson) | 576 lines after removing marks within 25 km |
| [Predictions](results/regional-predictions.csv) | Endpoints and misses for both placement methods |
| [Analysis](analysis/README.md) | A reproducible refit of the 29 regional paintings, including a test omitting tentative controls |

In QGIS, drag in the three GeoJSON files. Select features by `plate` or `id`. Use the line layers one at a time and color by `smooth_km`. The arrows you can add to the line ends will point toward the modern targets. For GIS programs that read delimited text, use longitude as X, latitude as Y and WGS84 (EPSG:4326). The photograph’s pixel coordinates live in a separate coordinate system.

## Check the study

Run `python3 -B analysis/verify.py` with the standard library to check the public files. To refit the paintings, follow the [replay instructions](analysis/README.md). With the same dependencies, run `python3 -B coastal/verify.py` to repeat the paired coastal tests and calculate movement. No source photographs are required. The [field guide](DATA.md) covers coastline measurements, exclusion tests, coordinate conventions and limitations.

## Citation and reuse

Globe & Atlas (2027). *The Vatican Gallery of Maps. Control points, georeferencing tests and Italy mosaic*, [version 1.2.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.2.0). Image adaptations use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Include the [image credits and reuse notes](geotiffs/README.md#credit-and-reuse).

Earlier editions remain available as [the original 699-point study · v1.0.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/tree/v1.0.0) and [the first GeoTIFF release · v1.1.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.1.0).

This exploratory study used AI assistance for reading, analysis and verification. Corrections are welcome. Please identify the painting, mark and supporting visual evidence.

Globe & Atlas’s original measurements and writing are available under [CC BY 4.0](LICENSE). The analysis code uses the [MIT License](LICENSE-CODE). The combined database is available under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Includes [GeoNames](https://www.geonames.org/), [ISPRA](https://sinacloud.isprambiente.it/arcgisadv/rest/services/coste/Assetto_costiero_anno_2020/FeatureServer) and [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright). See [credits and scope](SOURCES.md). The linked photographs remain with their respective creators.
