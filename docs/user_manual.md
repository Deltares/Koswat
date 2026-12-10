# Koswat user manual

This manual explains the method, inputs and outputs of Koswat. For installation and running a project, see [Getting started](getting_started.md). De uitgebreide [Nederlandse gebruikershandleiding](gebruikershandleiding/h01_intro.md) bevat dezelfde onderwerpen. JSON keys and output filenames are not translated.

The method and configuration below describe the 2025.Q4 release, like the Dutch manual. Settings and measures have changed in newer versions; use the [current example project](https://github.com/Deltares/Koswat/tree/master/examples/basic_case) for current inputs.

## Introduction and method

Deltares redeveloped Koswat's calculation engine in Python for Rijkswaterstaat's water safety instrumentation programme, replacing the 2014 version. The Dutch manual describes the first release at the end of 2025 (2025.Q4). A [validation against HWBP projects](https://www.deltares.nl/expertise/publicaties/bevindingen-uit-validatie-koswat-aan-de-hand-van-projecten-hwbp) informed further improvements.

Koswat builds a bottom-up estimate for each dike section. The user supplies the reinforcement requirements for height (ΔH), inner slope stability (ΔS) and piping (ΔP). Koswat designs an earth reinforcement and structural alternatives that address the same requirements. It calculates quantities and unit costs in €/m using unit prices and surcharges under the Dutch civil engineering cost estimation system, SSK.

![Reinforcement requirements](gebruikershandleiding/images/figuur1.png)

The alternatives include a seepage screen, vertical sand-tight geotextile or coarse sand barrier, stability wall, diaphragm wall and cofferdam. Koswat considers available space using surroundings databases, selects a mix of measures based on their cost and footprint, and accounts for road replacement. The estimates represent a possible solution and are suitable as a budget indication, not necessarily the final design. Spatial amenities such as cycle paths and recreation are outside scope.

![Example mix of measures](gebruikershandleiding/images/figuur2.png)

The original method primarily considers the landward side. The surroundings databases draw on sources including BAG, TOP10NL, the National Road Database and ProRail, and were updated for the 2025 release. Rijkswaterstaat Grote Projecten en Onderhoud (RWS GPO) maintains the unit prices and surcharge factors; the manual describes the 2022 price level indexed to 2023.

## Project definition

A project is defined by a project JSON file and related input files. Paths may be absolute or relative to the project JSON. The [example project](https://github.com/Deltares/Koswat/tree/master/examples/basic_case) provides a starting point. Global settings apply to the project unless overridden in a section file. The [Dutch project chapter](gebruikershandleiding/h04_projectdefinitie.md) includes JSON examples for every block.

The project file contains `analyse`, `dijkprofiel`, `grondmaatregel`, `verticalepipingoplossing`, `kwelscherm`, `stabiliteitswand`, `kistdam`, `omgeving` and `infrastructuur` blocks. For example:

```json
"analyse": {
    "dijksectie_ligging": "dijksectie_ligging/dijksecties.shp",
    "dijksecties_selectie": "dijksecties_selectie.txt",
    "dijksectie_invoer": "dijksectie_invoer",
    "scenario_invoer": "scenarios",
    "eenheidsprijzen": "eenheidsprijzen_2022.json",
    "omgevingsdatabases": "omgeving",
    "uitvoerfolder": "uitvoer",
    "btw": true
}
```

### Analysis (`analyse`)

| Key | Purpose |
| --- | --- |
| `dijksectie_ligging` | Shapefile defining the dike sections. |
| `dijksecties_selectie` | Text file listing section names, one per line; it may select a subset of the shapefile. |
| `dijksectie_invoer` | Directory containing one JSON file per section. |
| `scenario_invoer` | Directory containing one scenario JSON file per section. |
| `eenheidsprijzen` | Unit price JSON file. |
| `omgevingsdatabases` | Directory containing the surroundings databases. |
| `uitvoerfolder` | Output directory for each section and scenario. |
| `btw` | `true` for costs including VAT, `false` for costs excluding VAT. |

Section geometry must correspond to the surroundings databases. Split the supplied trajectory template in a GIS tool, give each section a unique `Dijksectie` name, and recalculate `Lengte` in metres. Do not change `Traject` or `Subtraject`, which identify the corresponding surroundings data. Use letters, digits, hyphens or underscores in section names, without spaces.

### Dike profile (`dijkprofiel`)

Global settings include `dikte_graslaag` and `dikte_kleilaag` for grass and clay layer thickness, and `grondaankoop_bebouwd` and `grondaankoop_onbebouwd` for land purchase prices in built-up and agricultural areas (€/m² excluding surcharges and VAT). Earth measures generally use the agricultural price, heavier structures use the built-up price and a seepage screen uses an average.

`factorzetting` describes the additional height for settlement (1.2 means 20% extra crest height); it is not yet fully implemented. The starting cross-section is defined in each [section input](#section-input).

### Reinforcement settings

Each measure has an `actief` flag and surcharge difficulty settings. `opslagfactor_grond`, `opslagfactor_constructief` and, where applicable, `opslagfactor_grondaankoop` select the surcharge for earthworks, construction and land purchase respectively. Section-specific files can override the project settings.

- `grondmaatregel`: earth reinforcement. `max_bermlengte` limits berm length; `min_bermhoogte`, `max_bermhoogte_factor` and `factor_toename_bermhoogte` control the minimum height, maximum height relative to dike height and increase in piping berm height per metre.
- `verticalepipingoplossing`: a soil-tight, water-permeable filter such as vertical sand-tight geotextile or a coarse sand barrier. `binnen_berm_breedte_vps` sets the width of the associated landward berm. Its naming was planned to change in 2026.
- `kwelscherm`: seepage screen at the toe; it addresses piping but does not provide stability, so inner slope flattening may still be needed. `min_lengte_kwelscherm` and `max_lengte_kwelscherm` bound its length; `overgang_cbwand_damwand` sets the length at which the calculation switches from cement-bentonite to steel sheet piling. A value of 0 selects steel. Plastic screens are not a standard measure.
- `stabiliteitswand`: stability wall extending into the dike and one metre into the bearing sand layer. `min_lengte_stabiliteitswand` and `max_lengte_stabiliteitswand` bound its length, `overgang_damwand_diepwand` selects the transition from sheet pile to diaphragm wall, and `versteiling_binnentalud` limits inner slope steepening (cotangent).
- `kistdam`: double-sided sheet-pile structure for buildings next to or in the dike. It fits within the existing footprint by steepening both slopes; the calculation does not limit that steepening. `min_lengte_kistdam` and `max_lengte_kistdam` bound its length.

The Dutch manual notes that wall length calculation rules and the selection methodology were planned for revision in 2026.

### Surroundings and infrastructure settings

In `omgeving`, `omgevingtypes` lists obstruction layers that limit available space (for example `bebouwing`, `water`, `spoorwegen`). `constructieovergang` sets the transition length on each side of a structural measure. Structures separated by less than `constructieafstand` are combined.

In `infrastructuur`, `actief` enables infrastructure calculations and `opslagfactor_wegen` selects the road surcharge. The `wegen_klasse2_breedte`, `wegen_klasse24_breedte`, `wegen_klasse47_breedte`, `wegen_klasse7_breedte` and `wegen_onbekend_breedte` settings convert road centreline lengths to areas. For crest infrastructure where the dike is reinforced without raising it, `infrakosten_0dh` selects `vervang` (replace), `herstel` (repair) or `geen` (no costs). Roads incur costs but do not constitute a hard spatial boundary.

## Section input

The `dijksectie_invoer` directory contains `{section_name}.json`, with the exact name from the shapefile. Its `dijkprofiel` block defines the existing cross-section: waterside (`buiten`) and landward (`binnen`) ground levels, berm lengths and heights, slopes (`talud`), and crest (`kruin`) width and height. The Pleistocene level (`pleistoceen`) and top of the aquifer (`aquifer`) are needed for structural wall lengths. See the [section input example](gebruikershandleiding/h05_dijksectie-invoer.md) and diagram:

| Profile keys | Meaning |
| --- | --- |
| `buiten_maaiveld`, `binnen_maaiveld` | Waterside and landward ground levels |
| `buiten_berm_lengte`, `binnen_berm_lengte` | Berm lengths |
| `buiten_berm_hoogte`, `binnen_berm_hoogte` | Berm heights |
| `buiten_talud`, `binnen_talud` | Slopes (cotangent) |
| `kruin_breedte`, `kruin_hoogte` | Crest width and height |
| `pleistoceen`, `aquifer` | Pleistocene and aquifer levels |
| `grondaankoop_bebouwd`, `grondaankoop_onbebouwd` | Section-specific land prices |

![Dike cross-section definition](gebruikershandleiding/images/figuur3.png)

The section file can override global profile, earthwork, structural and infrastructure settings; omitted settings use project defaults. For example, `"actief": false` can disable a stability wall for one section. Surroundings databases cannot currently be varied per section. `factorzetting` and `dikte_deklaag` appear in examples but are not yet used in the calculation; `dikte_deklaag` is intended to replace `aquifer`.

## Scenario input

The `scenario_invoer` directory contains `{section_name}.json`. A file can contain multiple named scenarios. Each requires `dh` (height increase), `ds` (additional dike base for stability) and `dp` (additional base for piping). Optionally specify `buitentalud` for the waterside slope as a cotangent (1:x) and `kruinbreedte` for the crest width in metres. Requirements are supplied by the user or another tool such as OKADER, not calculated by Koswat.

```json
{
    "scenario_1": {"dh": 0.5, "ds": 6, "dp": 15},
    "scenario_2": {"dh": 1, "ds": 9, "dp": 25, "buitentalud": 4, "kruinbreedte": 10}
}
```

## Unit prices and SSK costs

The `eenheidsprijzen` file contains price level, earthwork, structural, infrastructure and surcharge entries; see the [unit price file structure](gebruikershandleiding/h07_eenheidsprijzen.md) and [example prices and factors](gebruikershandleiding/h10_sskmethodiek.md). RWS GPO maintains the defaults, but users may choose other values.

SSK investment costs combine construction, real estate, engineering and other additional costs, plus project-wide risks and optionally VAT. Koswat calculates specified direct construction costs (BDBK) and land purchase costs (BDVK) bottom-up from quantities and unit prices; other items are represented by surcharge factors. Different factors apply by measure, cost category and difficulty, including separate factors with and without VAT.

| Measure | Default surcharge difficulty |
| --- | --- |
| Earth reinforcement | Earthworks and land purchase: normal |
| Seepage screen and vertical sand-tight geotextile | Earthworks, construction and land purchase: normal |
| Stability wall | Earthworks and land purchase: difficult; construction: normal |
| Cofferdam | Earthworks and construction: difficult |
| Road infrastructure | Infrastructure: normal |

Koswat estimates investment costs only, not investment strategies, life-cycle costs or maintenance costs.

### Earthworks

The dike consists of grass, clay and a sand core. The existing profile is subtracted from the new profile, accounting for the different treatment of layers: remove and reuse part of the grass as topsoil, remove part of the clay for reuse in the core, add and profile core material, then add clay and grass. Quantities include supplied grass/topsoil, clay and sand, reused topsoil and core material, surplus disposal, profiling and seeding areas, and ground preparation. These are multiplied by unit prices for direct costs per metre and then by surcharges.

![Earthwork volumes](gebruikershandleiding/images/figuur6.png)

### Structural measures and infrastructure

Where earth reinforcement does not fit, Koswat selects an available structural alternative. Structural measures combine earthworks with a structural element. Their direct structural costs use fitted unit cost curves as a function of wall length:

```text
f(x) = cx² + dx + z + fxᵍ
```

Here `x` is wall length and `c`, `d`, `f`, `g` and `z` are constants in the unit price file. The curves include material and execution costs. Roads in the reinforcement zone are replaced or repaired using infrastructure unit prices; the crest treatment depends on `infrakosten_0dh`.

## Surroundings databases

Precomputed databases locate obstructions and infrastructure near dikes. The trajectory lines originate from the NBPW; disconnected parts have subtrajectory codes A, B, C, etc. Lines must run clockwise around the protected area so the landward side is on the right and the waterside on the left. Only category A dikes are considered.

![Direction of trajectory lines](gebruikershandleiding/images/figuur7.png)

The database directory has subdirectories for each trajectory. Files must follow the [documented naming and directory structure](gebruikershandleiding/h08_omgevingsdatabases.md#figuur-4); for example, an added `natura2000` layer for trajectory 10-1 would use `T_10_1_natura2000.csv`.

Obstruction databases are generated from one-metre points on the trajectory and searches perpendicular to both sides, up to 500 m. Their semicolon-separated columns are `Sectie`, `Xcoord`, `Ycoord`, `dist_binnen`, `dist_buiten`, `angle_binnen` and `angle_buiten`. Angles are measured counter-clockwise from the positive x-axis; `Sectie` identifies the subtrajectory.

Road databases use road-width classes (<2 m, 2–4 m, 4–7 m, >7 m and unknown). Instead of a nearest distance, they contain road lengths per distance zone (`afst_5m`, `afst_10m`, etc.). Each road segment is assigned once, to its nearest metre point. The example uses 5 m zones, generally extending to 200 m on each side. The Dutch manual notes that the road classifications were due for review.

## Outputs

Each section/scenario is written under `dike_{section_name}/scenario_{scenario_name}` in `uitvoerfolder`.

- `summary_costs.csv` reports unit quantities, direct costs and costs including surcharges by measure. `Strategy reinforcement order` orders measures by cost and footprint; `-1` indicates a dominated measure. It also reports total measure metres, measure costs, infrastructure costs and total cost per section.
- `summary_locations.csv` reports, per metre, whether each measure fits (1 or 0), the initial selection, the selection after transitions and merging (`Ordered selection`), and the selection optimized for infrastructure (`Optimized selection`).
- The `summary_locations` directory contains shapefiles for the old and new landward toes, final measures and intermediate ordered selection.
- `summary_infrastructure_costs.csv` breaks down road areas and direct costs per metre, measure and road class, distinguishing crest zone A from zone B. It reports the chosen measure and corresponding infrastructure costs.
- PNGs and measure-specific directories show schematic profiles and layers used in the volume calculations for visual checking. The [Dutch output chapter](gebruikershandleiding/h09_uitvoer.md) illustrates the individual earthwork steps.
