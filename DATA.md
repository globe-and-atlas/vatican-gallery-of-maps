# Field guide

All tables are UTF-8 CSV files with headers. Import `plate` and `mark` as text to preserve leading zeros and lettered checks. Empty numerical cells mean unavailable or inapplicable. Distances are in kilometers unless the column names specify another unit.

## Trace a mosaic pixel

Open the [georeferenced mosaic and its index](geotiffs/README.md) together. The index stores one unsigned byte per cell. Zero means uncovered. Convert a positive value to a two-digit plate number to join to [paintings.csv](data/paintings.csv) or [sources.csv](geotiffs/sources.csv). Use nearest-neighbor resampling for the index. The [raster catalog](geotiffs/catalog.csv) records the grid and how many visible cells each painting contributes. Measurements refer to the original working photographs. Their pixel positions change after warping and cropping.

## Read a control

The [register](data/controls.csv) contains the points used to place the paintings. The [checks](data/checks.csv) have a separate role. Their marks never trained their respective fits. A check near a related control can still share its location or interpretation. Earlier pilots, repeat photographs, historical joins, alternative identifications and rejected candidates stay out of both tables.

| Field | Interpretation |
|---|---|
| `id`, `plate`, `mark` | Stable key for this edition, study number, symbol number or letter. Join on both plate and mark, or use the combined ID. A repeated town on another wall is another observation. |
| `subject`, `group`, `role` | Painting, study family and control or check. Only the Mosaic group enters the regional comparison. |
| `name`, `note`, `tentative_note` | Proposed identity, reading evidence and explicit uncertainty flag. False still permits uncertainty about lettering, symbol center or modern target. |
| `longitude`, `latitude`, `geonames_id`, `target_reference` | Modern target in decimal degrees on WGS84, optional GeoNames ID and source URL. |
| `source`, `credit`, `license`, `measurement` | Photograph record, attribution, image terms and measurement context. See [sources](SOURCES.md). |
| `image_width`, `image_height`, `x_px`, `y_px` | Working image dimensions and coordinates in pixels, from top left, positive right and down. Fractional pixels can reflect resizing or transfer. |
| `x_per_1000_width`, `y_per_1000_width` | Multiply each pixel coordinate by 1,000 and divide by image width. The vertical axis also uses width. |
| `inside_cut` | Whether the mark falls inside the display outline. Sixteen controls beyond the cut still participate. Blank for local perspectives. |
| `metric`, `one_out_km`, `one_uniform_km` | Primary method, miss when the mark is withheld and corresponding uniform miss. The 17 perspective controls use uniform placement in both columns. The other 692 use smoothing as primary. |
| `clear25_km`, `clear25_uniform_km`, `clear25_excluded_numbers` | Misses after also withholding neighbors within 25 km of the modern target on that painting. The space-separated list includes the tested mark. An exclusion list can exist even if the fit failed. |
| `check_km` | Distance to the reference under the primary method for a mark in the checks table. |

The [paintings table](data/paintings.csv) provides the title, wall, photo credit, point counts and medians for each study. The archive uses 01 for the view of Ancona’s port and 02 for the surrounding territory. Select the photograph by its URL, not just the town name.

### Using a different image size

First match the photograph, including the orientation, edges and crop. The register records the working size, often smaller than the original download. For the same frame uniformly resized to width W, use `x = x_per_1000_width × W / 1000` and `y = y_per_1000_width × W / 1000`. For example, Taranto on plate 20 goes from approximately (950.47, 611.30) at 1,100 pixels wide to (1659, 1067) at 1,920 pixels wide. Check multiple landmarks before fitting. A different crop, camera viewpoint or perspective correction requires a fresh alignment.

## Read a prediction

The points in [controls.geojson](data/controls.geojson) represent the **modern references**. The [one-mark](data/errors-one.geojson) and [25 km](data/errors-clear25.geojson) lines start at the smoothed prediction and end at that reference. Coordinates are longitude then latitude. A line is a residual, not a route. Use the stored geodesic misses for distance.

The [prediction table](results/regional-predictions.csv) gives the number of controls retained, the fraction of spline adjustment retained after screening the fit, and each model’s predicted coordinates and error. Join by `plate` and `mark` after selecting a test. Each available pair of predictions shares the same training set. [Replay the regional tests](analysis/README.md).

## Additional tables

| File | How to interpret it |
|---|---|
| [Coastal revision](coastal/README.md) | Ten added controls and 15 local checks kept apart from the original 14 checks. Includes paired fits, the 588 movements and the coverage changes. |
| [Tentative exclusions](results/tentative-exclusions.csv) | Full and reduced samples. Compare the two matched rows to keep the evaluated marks fixed. |
| [Sensitivity](results/sensitivity.csv) | Nineteen omission scenarios. The one and clear columns give shared counts, lost cases, paired medians, largest absolute change, affected town and pooled result where applicable. |
| [Eastern Sardinia](results/eastern-sardinia.csv) | Omit Orosei and Galtellì together as a sensitivity test. The main study retains their working identities. |
| [Group exclusions](results/group-exclusions.csv) | Within this edition, compare the same remaining towns before and after each specified group is removed. Five supported Ferrara controls allow a one-mark test only. |
| [Edition comparison](results/edition-comparison.csv) | Historical comparison of the original 578 regional marks before and after moving Arcola on plate 22. These rows preserve the earlier sample. Use the coastal tables for v1.2.0. In these tables one and clear refer to the primary method, uniform and uniformClear to the comparison, and fit to in-sample distance. |
| [Ferrara and Liguria](results/ferrara-liguria.csv) | Per-mark changes. The x and y columns are thousandths of working width. Deltas are revised minus earlier. |
| [Elba](results/elba-5km.csv) | Plate 18 uses a separate 5 km diagnostic called near. Its id is the mark number. It contributes no regional scores. |
| [Shoreline summary](results/shore-summary.csv) and [paired gaps](results/shore-pairs.csv) | Nearest mainland shore for the same 5,928 locations on plate 22 before and after the correction. Photo positions are working pixels. Nearby stations share information. |
| [Gulf reach](results/gulf-reach.csv) | Separate border-based geometry. The rows archive, first, pete and modern correspond to the four [source views](SOURCES.md). |

For the gulf, join the shoreline positions nearest Savona and Sestri Levante. Divide the largest perpendicular inland distance by the length of that baseline. The position from Savona is measured along the baseline. The Genoa columns use the corresponding three town symbols. Each ratio is expressed as a percentage. The border-based reach is independent of the Arcola relocation. The town-based fit of the painted shoreline is sensitive to that relocation.
