# Italy, painting by painting

**Globe & Atlas · Vatican Gallery of Maps · [v1.2.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.2.0)**

[Download the mosaic · 10.06 MB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/italy-mosaic.tif) · [Source index · 117 kB](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/italy-source-ids.tif) · [Get all 41 GeoTIFFs · 108 MB ZIP](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/vatican-gallery-geotiffs-v1.2.0.zip)

Open the mosaic in QGIS to see how 29 regional paintings meet. Drag in the source index above it, use a palette of unique values and set resampling to nearest neighbor. Select the index with the Identify Features tool to read the painting number under the pointer. A zero means no painting covers that cell. Switch the index off to see the art.

## What changed in v1.2.0

Ten new controls bring the regional total to 588. Four helped refit Friuli (16) around the Venetian lagoon. Nearer Calabria (07) and Campania (09) gained three each. On Sardinia (34) and Sicily (35), wider cuts reveal Cagliari, Marsala and Augusta without moving the previously visible painting. The national grid stays fixed. The 34 other individual files retain their original pixels and placement. Each file carries the new edition and credit link, so use this edition’s checksums.

## Try Brescello

The town appears on two walls. Both [Ferrara](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/14-ferrara.tif) and [Piacenza and Parma](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/31-piacenza-parma.tif) cover the modern reference at **10.51269° E, 44.89531° N**. At that point the index reads **31** (column 1179, row 717, counting from zero). Switch between the two individual paintings to see what the seam hides. The [control register](https://github.com/globe-and-atlas/vatican-gallery-of-maps/blob/v1.2.0/data/controls.csv) keeps both readings, 14-3 and 31-10. The choice of a visible pixel has no effect on either measurement.

## Downloads by painting

The links below retrieve individual GeoTIFFs. The [catalog](catalog.csv) includes their projected extents, transforms, byte counts and download URLs. The [source register](sources.csv) provides titles, credits, source links and terms. The plate numbers belong to this study.

### 29 regional paintings

The mosaic takes its visible pixels from these layers. The last column counts how many cells each layer supplies.

| Plate | GeoTIFF | MB | Image source | Mosaic cells |
|---|---|---:|---|---:|
| 02 | [Territory of Ancona](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/02-ancona-territory.tif) | 2.14 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Anconitanus_Ager_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 1,616 |
| 03 | [Abruzzo](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/03-abruzzo.tif) | 2.49 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Aprutium_-_Galleria_delle_carte_geografiche_-FG.jpg) | 118,738 |
| 04 | [Apulia](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/04-apulia.tif) | 2.09 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Apulia_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 114,067 |
| 06 | [Territory of Bologna](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/06-bologna.tif) | 2.46 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Bononiensis_Ditio,_Galleria_dele_Carte_Geografiche,_Musei_Vaticani_-FG.jpg) | 45,777 |
| 07 | [Nearer Calabria](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/07-nearer-calabria.tif) | 2.25 | [Luca Giarelli](https://commons.wikimedia.org/wiki/File:Calabria_citerior_-_Galleria_delle_carte_geografiche_-_Musei_vaticani_-_Roma_(ph_Luca_Giarelli).jpg) | 81,321 |
| 08 | [Farther Calabria](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/08-farther-calabria.tif) | 1.98 | [Burkhard Mücke](https://commons.wikimedia.org/wiki/File:Vatikanische_Museen_59.jpg) / [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Vatikanische_Museen_59_(perspective_correction_and_improved_colour_rendering).jpg) | 68,432 |
| 09 | [Campania](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/09-campania.tif) | 2.36 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Campania,_Galleria_delle_Carte_Geografiche_-FG.jpg) | 76,397 |
| 12 | [Corsica](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/12-corsica.tif) | 1.51 | [Luca Giarelli](https://commons.wikimedia.org/wiki/File:Corsica_-_Galleria_delle_carte_geografiche_-_Musei_vaticani_-_Roma_(ph_Luca_Giarelli).jpg) | 74,302 |
| 13 | [Etruria](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/13-etruria.tif) | 2.79 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Etruria_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 273,745 |
| 14 | [Duchy of Ferrara](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/14-ferrara.tif) | 2.44 | [Egnazio Danti (painting), David Macchi (photograph metadata)](https://commons.wikimedia.org/wiki/File:Ferrariae_Ducatus.jpg) | 97,005 |
| 15 | [Romagna](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/15-romagna.tif) | 2.03 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Flaminia,_Galleria_delle_Carte_Geografiche_-FG.jpg) | 21,881 |
| 16 | [Friuli](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/16-friuli.tif) | 1.94 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Forum_Iulii,_Galleria_delle_carte_geografiche_-FG.jpg) | 89,472 |
| 21 | [Latium and Sabina](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/21-latium-sabina.tif) | 2.11 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Latium_et_Sabina,_Galleria_delle_Carte_Geografiche,_-FG.jpg) | 50,753 |
| 22 | [Liguria](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/22-liguria.tif) | 0.67 | [George M. Groutas](https://www.flickr.com/photos/jorge-11/48127159847/) | 54,993 |
| 23 | [Lucania](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/23-lucania.tif) | 1.68 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Lucania,_Galleria_delle_Carte_Geografiche_-FG.jpg) | 112,827 |
| 25 | [Duchy of Mantua](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/25-mantua.tif) | 3.25 | [Luca Giarelli](https://commons.wikimedia.org/wiki/File:Mantuae_ducatus_(Ducato_di_Mantova)_-_Galleria_delle_carte_geografiche_-_Musei_vaticani_-_Roma_(ph_Luca_Giarelli).jpg) | 13,082 |
| 26 | [Duchy of Milan](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/26-milan.tif) | 3.19 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Mediolanensis_Ducatus_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 173,323 |
| 27 | [Patrimony of Saint Peter](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/27-saint-peter.tif) | 2.11 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Patrimonium_Sancti_Petri_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 46,564 |
| 28 | [Piedmont and Montferrat](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/28-piedmont.tif) | 2.95 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Pedemontium_et_Monsferratus_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 215,426 |
| 29 | [Perugia and Città di Castello territories](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/29-perugia.tif) | 3.52 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Perusinus_ac_Tifernas_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 3,148 |
| 30 | [Piceno](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/30-piceno.tif) | 2.21 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Picenum_(Marche),_Galleria_delle_Carte_Geografiche_-FG.jpg) | 42,922 |
| 31 | [Duchy of Piacenza and Parma](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/31-piacenza-parma.tif) | 2.99 | [PGS 1984](https://commons.wikimedia.org/wiki/File:Placentiae_et_Parmae_ducatus_(Galleria_delle_carte_geografiche).jpg) | 64,272 |
| 32 | [Salento and the land of Otranto](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/32-salento.tif) | 1.61 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Sallentina_Hydrunti_Terra_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 109,412 |
| 33 | [Principality of Salerno](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/33-salerno.tif) | 2.33 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Principatus_Salerni,_Galleria_delle_Carte_Geografiche_-FG.jpg) | 65,017 |
| 34 | [Sardinia](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/34-sardinia.tif) | 2.23 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Sardinia_-FG.jpg) | 232,896 |
| 35 | [Sicily](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/35-sicily.tif) | 1.64 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Sicilia_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 240,990 |
| 36 | [Venetian territories beyond the Po](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/36-venetian-territories.tif) | 3.46 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Transpadana_Venetorum_Ditio_-_Galleria_delle_Carte_Geografiche_-FG.jpg) | 262,562 |
| 38 | [Umbria](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/38-umbria.tif) | 3.58 | [PGS 1984](https://commons.wikimedia.org/wiki/File:Umbria_(Galleria_delle_carte_geografiche).jpg) | 30,235 |
| 39 | [Duchy of Urbino](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/39-urbino.tif) | 2.67 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Urbini_Ducatus,_Galleria_delle_Carte_Geografiche_-FG.jpg) | 24,453 |

### 7 separate studies

These studies stand on their own. The [Elba photograph](https://www.flickr.com/photos/timohannukkala/9097580125/) by Timo Hannukkala is marked all rights reserved. Plate 18 remains in the measurement tables only.

| Plate | GeoTIFF | MB | Image source |
|---|---|---:|---|
| 05 | [Avignon and the Comtat Venaissin](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/05-avignon.tif) | 2.60 | [Egnatio Danti](https://commons.wikimedia.org/wiki/File:Map_of_Avignon_and_Comtat_Venaissin_in_the_Gallery_of_Geographical_Maps_(Vatican_Museums).jpg) |
| 11 | [Corfu and the Battle of Lepanto](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/11-corfu.tif) | 2.21 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Corf%C3%B9_e_la_battaglia_di_Lepanto,_Galleria_delle_Carte_Geografiche_-FG.jpg) |
| 17 | [Genoa](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/17-genoa.tif) | 2.25 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Genua,_Galleria_delle_Carte_Geografiche,_Musei_Vaticani_-FG.jpg) |
| 19 | [Ancient Italy](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/19-ancient-italy.tif) | 3.38 | [Luca Giarelli](https://commons.wikimedia.org/wiki/File:Italia_antiqua_-_Galleria_delle_carte_geografiche_-_Musei_vaticani_-_Roma_(ph_Luca_Giarelli).jpg) |
| 20 | [Italy of the modern era as depicted in the gallery](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/20-italia-nova.tif) | 3.52 | [Luca Giarelli](https://commons.wikimedia.org/wiki/File:Italia_nova_-_Galleria_delle_carte_geografiche_-_Musei_vaticani_-_Roma_(ph_Luca_Giarelli).jpg) |
| 24 | [Malta and the siege of 1565](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/24-malta.tif) | 1.95 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Malta._Galleria_delle_Carte_Geografiche,_Musei_Vaticani_-FG1.jpg) |
| 40 | [Venice](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/40-venice.tif) | 2.59 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Venetiae_civitas._Galleria_delle_Carte_Geografiche_-FG.jpg) |

### 3 perspective details

Each view uses its fitted detail crop. The rotated grid preserves the study’s uniform placement. Oblique views do not have a consistent ground scale across the picture.

| Plate | GeoTIFF | MB | Image source |
|---|---|---:|---|
| 01 | [Port of Ancona](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/01-ancona-port.tif) | 0.80 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Ancona_-_Galleria_delle_Carte_Geografiche_-FG1.jpg) |
| 10 | [Civitavecchia](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/10-civitavecchia.tif) | 4.33 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Civitas_Vetus,_Galleria_delle_Carte_Geografiche,_Musei_Vaticani_-FG.jpg) |
| 37 | [Tremiti Islands](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/download/v1.2.0/37-tremiti.tif) | 5.39 | [Fabrizio Garrisi](https://commons.wikimedia.org/wiki/File:Tremitae_insulae._Galleria_delle_carte_geografiche,_Musei_Vaticani_-FG.jpg) |

## How to read the grid

These are the georeferenced study images at their working resolutions. The 36 map layers preserve the study’s smoothed fits, crops, color adjustments and transparent cutlines. The three local details retain rotated RGB grids. The GeoTIFF encoding is lossless, with internal tiles and reduced-resolution overviews. The source photographs and book pages are outside this release.

The embedded projection is Lambert conformal conic on WGS 84. Easting and northing are in meters.

```text
+proj=lcc +lat_0=42 +lon_0=12.5 +lat_1=38 +lat_2=46 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs
```

The mosaic and index share a 3,300 × 3,516 grid. The northwest corner is (−550,000, 562,000) m. Cells span 1,000/3 m per side. For a zero-based column and row, the catalog gives the corner as `E = a × column + b × row + c`, `N = d × column + e × row + f`. Add 0.5 to each index for the center.

Each regional layer is resampled to that grid. Where layers overlap, the study selects one painting using distance from the cut edge, support from nearby controls and sheet extent. The index records that choice. Gaps and seams reflect the cuts and available coverage. No modern coastline, labels or control markers have been added to the imagery.

**Grid spacing describes sampling density.** When each of 588 regional marks was withheld in turn, the median prediction missed its modern target by 3.92 km. With neighbors within 25 km withheld too, the median miss was 7.06 km across 576 predictions. Neither test estimates the error at an arbitrary pixel.

## Verify your copy

After unzipping, run `python3 verify.py` in the extracted folder. It checks each file against the catalog by byte size and SHA-256, and confirms the eligible painting numbers and checksums match the supplied registers. For one download, compare its digest with [SHA256SUMS](SHA256SUMS).

With Rasterio, NumPy and Pillow installed, `python3 verify.py --pixels` checks the 41 grids against the catalog and sums the regional control counts. It also compares the coverage, source counts and RGB values of all 2,805,628 painted cells against the indexed layers after Lanczos resampling. Tested with Rasterio 1.5.0, NumPy 2.5.3 and Pillow 12.3.0. This recovers the visible composite given the supplied index. The separate [analysis](https://github.com/globe-and-atlas/vatican-gallery-of-maps/tree/v1.2.0/analysis) repeats the regional prediction tests.

## Credit and reuse

Credit **Globe & Atlas, The Vatican Gallery of Maps, [v1.2.0](https://github.com/globe-and-atlas/vatican-gallery-of-maps/releases/tag/v1.2.0)** for georeferencing and assembly. Include the source credits and links from [sources.csv](sources.csv) for the paintings used, retain license notices and describe your changes. For the full mosaic, include the 29 regional credits. Each file also carries its image credits in the `sources` tag.

Globe & Atlas releases its image adaptations, including the mosaic, under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Share adaptations of those images on the same terms. The source index and Globe & Atlas documentation are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [verification code](https://github.com/globe-and-atlas/vatican-gallery-of-maps/blob/v1.2.0/LICENSE-CODE) is MIT licensed. Original works retain their own terms. These licenses only cover rights the contributors hold.

* **08, Farther Calabria.** [Burkhard Mücke’s photograph](https://commons.wikimedia.org/wiki/File:Vatikanische_Museen_59.jpg) is CC BY-SA 4.0. [Fabrizio Garrisi’s perspective and color correction](https://commons.wikimedia.org/wiki/File:Vatikanische_Museen_59_(perspective_correction_and_improved_colour_rendering).jpg) carries a [CC0 dedication](https://creativecommons.org/publicdomain/zero/1.0/).
* **05, Avignon, and 14, Ferrara.** Commons marks these reproductions as public domain. The [Ferrara record](https://commons.wikimedia.org/wiki/File:Ferrariae_Ducatus.jpg) credits David Macchi in the photograph metadata and notes that countries outside the United States may treat the reproduction differently. This matters for reuse of the mosaic as well.
* **22, Liguria.** George M. Groutas, [Vatican Gallery of Maps](https://www.flickr.com/photos/jorge-11/48127159847/), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).

Modern reference data come from [GeoNames](https://www.geonames.org/), [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) and [ISPRA](https://sinacloud.isprambiente.it/arcgisadv/rest/services/coste/Assetto_costiero_anno_2020/FeatureServer). See the [source and database terms](https://github.com/globe-and-atlas/vatican-gallery-of-maps/blob/v1.2.0/SOURCES.md).
