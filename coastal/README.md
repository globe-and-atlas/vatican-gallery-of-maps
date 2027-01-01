# Ten more controls along the Italian coast

A pale strip separated the painting of Friuli from the modern Venetian lagoon. The original 15 controls left Venice outside the area they enclosed. The fit placed its painted center about 26 km too far north and the crop cut it off. We added four towns and followed the painted barrier islands farther south to Chioggia. The modern shoreline supplied no controls.

[Inspect Venice in the mosaic](https://zeropagelabs.com/experiments/painted-italy/#place=Venice) · [Withhold Venice](https://zeropagelabs.com/experiments/painted-italy/#point=16-16&mode=one) · [Withhold its neighbors too](https://zeropagelabs.com/experiments/painted-italy/#point=16-16&mode=clear25)

## New matches

| Painting | New IDs in the [register](../data/controls.csv), in order | Earlier → current count |
|---|---|---:|
| 16 · Friuli | 16-16 Venice, 16-17 Chioggia, 16-18 San Donà di Piave, 16-19 Motta di Livenza | 15 → 19 |
| 07 · Nearer Calabria | 07-17 Trebisacce, 07-18 Cassano All’Ionio, 07-19 Rocca Imperiale | 16 → 19 |
| 09 · Campania | 09-25 Terracina, 09-26 San Felice Circeo, 09-27 Cori | 24 → 27 |

Rocca Imperiale already appears on Lucania. The ten new marks add nine distinct places to the regional sample. The 29 paintings now have 588 controls at 520 distinct places. The full 40-painting study has 709 controls.

## What changed for the same towns?

We selected 15 other marks to investigate visible gaps. Each stayed out of both the earlier and revised fits on its painting. All 15 landed closer to their modern references. We inspected these places while deciding which corrections to keep, so these are local diagnostics. They cannot represent accuracy across Italy. They are separate from the [14 original checks](../data/checks.csv).

| Local checks | Towns | Median miss before | Median miss after |
|---|---:|---:|---:|
| [Friuli](lagoon.csv) | 5 | 15.33 km | 4.35 km |
| [Nearer Calabria](checks.csv) | 4 | 21.14 km | 7.82 km |
| [Campania](checks.csv) | 6 | 14.12 km | 5.80 km |

The ten new controls themselves have two kinds of measurement. Venice lands 0.61 km from its target when we use it to fit the map. The miss grows to 2.10 km when we hide it and 3.93 km when we hide Chioggia as well. A broad painted city symbol leaves room for judgment about where to click.

The paired tables below evaluate the original controls twice. Each test hides the target alone or also hides its neighbors within 25 km. These are medians for the smoothed fit, holding the towns scored in each row fixed.

| Painting | Original towns | One hidden, before → after | Neighborhood hidden, before → after |
|---|---:|---:|---:|
| [Friuli](friuli-paired.csv) | 15 | 4.35 → 3.94 km | 10.64 → 11.23 km |
| [Nearer Calabria](coasts-paired.csv) | 16 | 5.02 → 4.85 km | 17.00 → 19.09 km |
| [Campania](coasts-paired.csv) | 24 | 4.36 → 4.21 km | 4.68 → 4.51 km |

### Why two modern towns still fall outside Calabria

At [Morano Calabro](https://zeropagelabs.com/experiments/painted-italy/#point=07-16&mode=clear25), the neighborhood miss grew from 2.32 to 13.54 km. Nine of the original 16 towns did worse in that test. Including the three new controls in the towns we score lowers the new median to 14.26 km. That changes the sample.

The painted symbols for Roseto Capo Spulico and Amendolara are visible. Their modern centers fall 4.33 and 1.67 km beyond the nearest painted cell. Both locations map back into painted water on the uncut photograph. We tested adding the two symbols as extra controls. On the same 19 towns, the neighborhood median rose from 14.26 to 19.10 km. We kept the 19-point fit and left both towns as checks.

### Where the crop mattered

On Sardinia and Sicily we changed the cutlines to retain Cagliari, Marsala and Augusta. Both the painted centers and the modern references now fall on the mosaic. The predictions on these two paintings stayed the same. The [source index](../geotiffs/README.md) records the visible painting wherever two pieces overlap.

## Files and reproduction

After installing the [analysis dependencies](../analysis/README.md), run `python3 -B coastal/verify.py` from the repository root. This replays the 25 coastal marks, the 110 paired comparisons, the extra Calabria trial and the 588 full-fit movements. It needs no photographs or network access.

* [lagoon.csv](lagoon.csv) uses native pixels on the 3,840 × 3,299 photograph. The four `anchor` rows became controls. The five `withheld` rows stayed out.
* [checks.csv](checks.csv) includes native image dimensions. The six `trial` rows became controls. The ten `check` rows stayed out. The owner columns describe which painting appeared in the earlier mosaic at the target and predicted locations.
* Both tables give WGS84 targets and predicted coordinates before and after the refit. Distances on rows that became controls include those points in the new fit. Use [regional-predictions.csv](../results/regional-predictions.csv) for their withheld errors. Both pixel axes are normalized by photograph width.
* [previous-panels.json](previous-panels.json) preserves the original [v1.1.0 Friuli boundary and scale](https://github.com/globe-and-atlas/vatican-gallery-of-maps/blob/v1.1.0/analysis/panels.json). Nearer Calabria and Campania kept the same boundaries. The old fits omit the added IDs above.
* [shifts-coasts.csv](shifts-coasts.csv) measures movement in kilometers from uniform placement to the screened spline using the full controls. The median shift is 5.04 km and 117 marks move more than 10 km.
* [town-coverage.csv](town-coverage.csv) compares the intermediate mosaic after the Venice revision with the final mosaic. `target` samples the modern point and `painted` samples the fitted symbol. Positive values identify paintings, zero means blank and empty means untested. Gaps measure grid distance to paint. The `screened` flag records membership in the GeoNames population screen.

See [source credits and licenses](../SOURCES.md). The [national study](../README.md#what-the-measurements-say) measures how well other controls predict a hidden town. Neither a painted edge nor a modern shoreline can establish the historical coastline on its own.
