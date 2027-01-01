# Sources and reuse

## Image coordinates

The [paintings table](data/paintings.csv) identifies the working image’s source, creator or credited author, dimensions and recorded image license for each plate. The controls repeat these references. The original photographs, book pages and interactive article are outside this dataset. In particular, Elba’s measurements refer to a photograph by Timo Hannukkala marked all rights reserved.

[The Vatican Museums](https://www.museivaticani.va/content/museivaticani/en/collezioni/musei/galleria-carte-geografiche.html) provide historical context for the gallery. Volume II figure references in the reading notes identify book details used to distinguish labels and nearby symbols. Plate numbers refer to our study. Figure numbers refer to the book. The revised Liguria reading uses figures 36 and 43. The Brescello and Bondeno readings use figures 278 and 285.

The separate Gulf of Genoa comparison uses a [Museo Galileo photograph provisionally dated 1929](https://opac.museogalileo.it/imss/resourceXsl?uri=6770), [George M. Groutas’s 2019 photograph](https://www.flickr.com/photos/jorge-11/48127159847/) and [Pete’s 2022 photograph](https://www.flickr.com/photos/sipes23/52236851933/). The latter two have [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) credits. The gulf table records numerical observations. The Liguria GeoTIFF uses the Groutas photograph.

## Georeferenced images

The [image register](geotiffs/sources.csv) gives one row per study. Read the original credit and rights fields alongside the corrected-image record for plate 08. Plate 14 carries the territorial caution from Wikimedia Commons. The index contains only regional plate numbers. Plate 18 has no image in this edition.

Globe & Atlas’s image adaptations, including the 29-painting mosaic, use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The source index uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read the [credits and exceptions](geotiffs/README.md#credit-and-reuse) before reuse.

## Modern targets

The following counts apply to the 709 fitted controls. Each row provides its own target link. The 14 original checks retain separate references. The [coastal records](coastal/README.md) use the same GeoNames snapshot. Resolve a coastal ID by substituting it into the [Venice example](https://www.geonames.org/3164603/).

* [GeoNames](https://www.geonames.org/export/) supplies 692 modern targets under [Creative Commons Attribution](https://creativecommons.org/licenses/by/4.0/). The name chosen for the painted feature can differ from the modern entry. IDs allow the reader to follow that choice. The coordinates in the study are fixed for reproducibility.
* [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright) supply the reference features for 16 local targets under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The points summarize selected features. Use the individual way and relation links to inspect the modern outlines.
* [ISPRA, Assetto costiero 2020](https://sinacloud.isprambiente.it/arcgisadv/rest/services/coste/Assetto_costiero_anno_2020/FeatureServer) supplies the reference for the Darsena Romana target in Civitavecchia and the modern coast comparison, credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The study selected locations and measured gaps to the mainland route. Its connections across openings form part of that comparison.

## Reuse

* The combined database in this repository is available under the [Open Data Commons Open Database License v1.0](https://opendatacommons.org/licenses/odbl/1-0/). Preserve attribution to © OpenStreetMap contributors and the source notices when sharing the database or an adaptation.
* [CC BY 4.0](LICENSE) covers Globe & Atlas’s own measurements, notes, analysis results and documentation. Please credit Globe & Atlas, link to the edition and license, and indicate your changes. Original third-party inputs retain their source terms.
* The original Python software in `analysis/`, `coastal/` and `geotiffs/` uses the [MIT License](LICENSE-CODE). The dependencies retain their own licenses.
* A row’s `license` describes the referenced photograph or reproduction. Consult the source record before reusing the image.
