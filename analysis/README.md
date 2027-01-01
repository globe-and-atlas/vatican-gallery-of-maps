# Refit the 29 regional paintings

From the repository root, in a Python environment with NumPy, SciPy, Pillow and pyproj, run

```sh
python3 -m pip install -r analysis/requirements.txt
python3 -B analysis/verify.py
python3 -B analysis/replay.py
python3 -B analysis/replay.py --omit-tentative
python3 -B analysis/omissions.py
```

The two replay runs use only [the control register](../data/controls.csv) and [the 29 panel boundaries and scale values](panels.json). They need no photographs or internet connection once the dependencies are installed. The reference run used Python 3.13, NumPy 2.5.3, SciPy 1.17.1, Pillow 12.3.0 and pyproj 3.7.2. The file check in `verify.py` uses only the standard library.

| Controls | Test | Predictions | Smoothed median (km) | Uniform median (km) | Paintings favoring smoothing |
|---|---|---:|---:|---:|---:|
| Full | One mark | 588 | 3.91786 | 6.61480 | 21 of 29 |
| Full | Within 25 km | 576 | 7.06403 | 8.42694 | 18 of 29 |
| Omit tentative | One mark | 577 | 3.94182 | 6.65327 | 23 of 29 |
| Omit tentative | Within 25 km | 553 | 7.09347 | 8.51928 | 18 of 28 |

For a table of predictions, run `python3 -B analysis/replay.py --output predictions.csv`. Choose a new output filename for each run. Each row identifies the painting, mark, test, number of training points, retained spline fraction, two predicted WGS84 longitude/latitude pairs in degrees and the two errors in kilometres. The full run checks the 25 km exclusion lists and compares each new error to the corresponding register value to within 0.000001 km. The tolerance checks numerical agreement only. Both runs check prediction counts, medians rounded to 0.01 km and counts of paintings won.

`omissions.py` checks the regional rows of the [tentative exclusions](../results/tentative-exclusions.csv), [sensitivity tests](../results/sensitivity.csv), [group exclusions](../results/group-exclusions.csv) and [eastern Sardinia test](../results/eastern-sardinia.csv). Each comparison matches predictions by painting and original mark. The three separate-map sensitivity rows remain outside the regional replay.

For example, excluding the 11 tentative controls leaves 553 scorable neighborhood predictions. On those same 553 marks the smoothed median moves from 7.03 km to 7.09 km. The 7.06 km median in the full row also includes 23 predictions absent from that comparison.

## What is being estimated?

1. Use the regional controls in each painting independently. Both image axes use thousandths of the photograph **width**, increasing rightward and downward. Check the normalized coordinates against the raw pixels. Project WGS84 targets into Lambert conformal conic, with standard parallels 38° and 46° N and origin 42° N, 12.5° E. Convert metres to kilometres and reverse northing to match the image axis.
2. Remove the selected mark (`one`) or remove it together with the same painting’s controls within 25 km of its modern target (`clear25`). Distances use geodesics on the WGS84 ellipsoid. Keep at least four training marks with a small-to-large singular value ratio of at least 0.025 in the centered image coordinates. Cases that fail these conditions have no prediction.
3. Fit a translation, rotation and uniform scale by least squares. Independently fit a degree-one thin-plate spline with smoothing 0.03. Multiply both source axes by the panel’s `km_per_unit` divided by 100 before fitting the spline. Twenty-five scales come from the earlier fixed mosaic. For paintings 12, 16, 22 and 34 the stored value is null and each training subset supplies its own uniform scale.
4. Sample a grid at nine-unit intervals inside the panel’s `boundary`, in the same normalized image coordinates. Pillow rasterizes these study polygons. Reduce the spline contribution in tenths until the signed local area relative to the uniform fit is at least 0.04 at each sampled point. The remaining contribution comes from the uniform fit. This screen cannot rule out deformation between samples. The boundary only defines the sampling area. A control outside the outline can still contribute to a fit.
5. Predict the withheld painted position with both fits, transform the predictions to WGS84 and measure the geodesic misses. Pool the individual misses for each regional median. Separately, count paintings where the smoothed median is smaller. Published errors never enter either fit.

The controls represent painted appearances. The same modern town can occur on more than one painting. Omitting tentative controls removes them from both training and evaluation and may make additional predictions impossible. Direct differences between rows with different counts also reflect that sample change. The script does not re-identify towns, reconstruct the earlier mosaic, or score the separate paintings, perspective views or shoreline.
