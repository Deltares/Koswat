# Software, installatie en gebruik

De KOSWAT-software is geschreven in Python en beschikbaar via [GitHub](https://github.com/Deltares/Koswat) en [PyPI](https://pypi.org/project/koswat/). KOSWAT ondersteunt Python 3.11 tot en met 3.14. De onderstaande commando's gaan uit van Windows; op andere systemen kunnen paden en commando's verschillen.

Start met het creëren van een Python omgeving waarin pip geïnstalleerd is.

```console
conda create -n koswat_env python==3.13 pip
```

Activeer de omgeving en installeer de nieuwste versie van PyPI:

```console
pip install koswat
```

Voor een specifieke versie gebruik je `pip install koswat=={versienummer}`. Installatie vanuit GitHub kan ook met `pip install git+https://github.com/Deltares/Koswat.git` (de laatste versie op `master`); voeg `@{versietag}` toe voor een [specifieke release](https://github.com/Deltares/Koswat/releases), bijvoorbeeld `@v0.16.0`.

Controleer de installatie en versie met:

```console
pip show koswat
python -m koswat --version
```

<a id="berekening"></a>
Wanneer de installatie geslaagd is kan een KOSWAT-project doorgerekend worden. Dit project wordt gedefinieerd in een *.json bestand (zie het onderdeel [Definitie van een KOSWAT project](h04_projectdefinitie.md)) en kan gedraaid worden via de command line met het volgende commando:

```console
python -m koswat --input_file path\to\your\koswat.json --log_output path\to\your\output\dir
```

`--input_file` is het absolute pad naar de project-json. `--log_output` is optioneel en geeft de map voor `koswat.log` op; standaard komt dit bestand in de huidige werkmap. Met `python -m koswat --help` bekijk je alle opties.

## Docker of Podman

KOSWAT kan ook in een container worden gebruikt. Onderstaande commando's gebruiken Podman; vervang `podman` door `docker` voor Docker. Bouw de image vanuit een lokale checkout of gebruik de bestaande image:

```console
cd {lokale_koswat_checkout}
podman build -t koswat .
```

Kopieer bijvoorbeeld `examples/basic_case` naar een lokale map. Mount deze map en gebruik relatieve paden in `koswat_general.json`, zodat de container de invoer kan vinden:

```console
podman run -it -v {lokale_datamap}:/run_data koswat --input_file /run_data/koswat_general.json
```

Vervang `koswat` door `containers.deltares.nl/gfs/koswat:latest` om de remote image te gebruiken. Deze kan ook vooraf met `podman pull containers.deltares.nl/gfs/koswat:latest` worden opgehaald.

## Python en voorbeelden

KOSWAT kan ook vanuit een Python-script worden gebruikt. Voor voorbeelden, waaronder commandoregelgebruik en een Python-notebook, zie de [voorbeelden op Binder](https://mybinder.org/v2/gh/Deltares/koswat/jupyter-binder) en de [voorbeeldbestanden](https://github.com/Deltares/Koswat/tree/jupyter-binder). De [ontwikkelaarsreferentie](../reference/koswat_architecture.md) is alleen in het Engels beschikbaar.
