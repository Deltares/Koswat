# Software, installatie en gebruik

De KOSWAT-software is geschreven in Python en beschikbaar via de Github omgeving van Deltares op [https://github.com/Deltares/Koswat](https://github.com/Deltares/Koswat). Voor de installatie van KOSWAT kan bijvoorbeeld de Python Package Index PyPi gebruikt worden, of er kan gebruik gemaakt worden van een Docker container. Bij de installatie en het gebruik van KOSWAT wordt een zekere basiskennis van het werken met Python verondersteld. 

De installatie wordt beschreven in de sectie [Installation](https://deltares.github.io/Koswat/latest/installation.html) via het menu aan de linkerzijde.

<a id="berekening"></a>
Wanneer de installatie geslaagd is kan een KOSWAT-project doorgerekend worden. Dit project wordt gedefinieerd in een *.json bestand (zie het onderdeel [Definitie van een KOSWAT project](h04_projectdefinitie.md)). Uitvoer van het rekenhart wordt weggeschreven in een logbestand. De analyse kan gedraaid worden via de command line met het volgende commando:

```console
python -m koswat --input_file path\to\your\koswat.json --log_output path\to\your\output\dir
```

Een eenvoudig script om direct vanuit Python de berekening te starten ziet er als volgt uit:

```console
from koswat.koswat_handler import KoswatHandler

_path_json = "c:/KOSWAT_project/my_project.json"
_path_log = "c:/KOSWAT_project"

with KoswatHandler(_path_log) as _handler:
    _handler.run_analysis(_path_json)
```
