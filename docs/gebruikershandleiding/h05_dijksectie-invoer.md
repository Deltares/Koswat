# Dijksectie invoer

De instelling [_[dijksectie_invoer]_](h04_projectdefinitie.md#analyse) in de project-json verwijst naar een map waarin de invoerbestanden per dijksectie zijn opgeslagen in afzonderlijke json-files. Deze json-files hebben een bestandsnaam die exact moet overeenkomen met de unieke dijksectienaam die is vastgelegd in de shapefile, dus {dijksectienaam}.json. De inhoud van de files hieronder beschreven.

```json
{
    "dijkprofiel": {
        "buiten_maaiveld": -0.4,
        "buiten_berm_lengte": 0.0,
        "buiten_berm_hoogte": -0.4,
        "buiten_talud": 2.32,
        "kruin_breedte": 4.71,
        "kruin_hoogte": 2.65,
        "binnen_talud": 2.0,
        "binnen_berm_lengte": 0.0,
        "binnen_berm_hoogte": -0.2,
        "binnen_maaiveld": -0.2,
        "dikte_deklaag": 2.37,
        "grondaankoop_bebouwd": 400,
        "factorzetting": 1.0        
    },
    "grondmaatregelbinnendijks": { … },
    "grondmaatregelbuitendijks": { … },
    "verticalepipingoplossing": { … },
    "kwelscherm": { … },
    "stabiliteitswandteen": { … },
    "stabiliteitswandkruin": { … },
    "kistdam": { … }
}
```

In de json wordt allereerst onder het kopje “dijkprofiel” de aanwezige dwarsdoorsnede gedefinieerd volgens onderstaande afbeelding, zie [Figuur 3](#figuur-3):

<a id="figuur-3"></a>

![Figuur 3](images/figuur3.png)

_Figuur 3 Definitie dwarsdoorsnede dijkprofiel_

Om de evt. benodigde (dam)wandlengtes te bepalen in constructieve versterkingen is ook de dikte van de deklaag _[dikte_deklaag]_ nodig.

Naast de instellingen met betrekking tot het dijkprofiel is het in deze invoerbestanden mogelijk om rekeninstellingen per dijksectie op te geven waarmee specifiek voor deze dijksectie afgeweken wordt van de default project instellingen zoals gedefinieerd in het algemene project-json voor de grondmaatregel (zoals in bovenstaand blok als voorbeeld voor de _[grondaankoop_bebouwd]_ en de _[factorzetting]_ die ook in de algemene project-json zijn gedefinieerd) en de diverse constructieve maatregelen. 

Wanneer deze rekeninstellingen niet worden opgegeven wordt dus uitgegaan van de default. Zo kan bijvoorbeeld opgegeven worden om op deze dijksectie nooit voor een stabiliteitswand te kiezen (“actief”: false), of te rekenen met andere laagdiktes of andere specifieke instellingen. 

Let op: instellingen m.b.t. de toe te passen omgeving(databases) en infrastructuur kunnen niet per dijksectie gevarieerd worden!