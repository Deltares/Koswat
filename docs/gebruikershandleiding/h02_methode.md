# De KOSWAT-methode

Kostenramingen in KOSWAT worden per dijksectie bottom-up opgebouwd. Vanuit het huidig dijkprofiel en de dijkversterkingsopgave ten aanzien van de faalmechanismen hoogte (ΔH), macrostabiliteit binnenwaarts (ΔS) en piping (ΔP) worden allereerst de dimensies van een dijkversterking in grond bepaald (zie [Figuur 1](#figuur-1)).

<a id="figuur-1"></a>

![Figuur 1](images/figuur1.png)

_Figuur 1 Ontwerpopgave dijkversterking KOSWAT in grond._

Daarnaast beschouwen we in KOSWAT ook een aantal alternatieve maatregelen[^1] waarmee hetzelfde veiligheidsprobleem wordt opgelost, die vaak minder ruimte kosten maar wel veelal duurder zijn. Voor alle uitgewerkte maatregelen, in grond en constructief, worden aan de hand van de benodigde hoeveelheden (klei, zand, staal, etc.) met behulp van eenheidsprijzen en opslagfactoren de eenheidskosten (€/m) bepaald volgens de [SSK-systematiek](https://www.crow.nl/kennisproducten/rekenmodel-ssk-2018/); de Standaard Systematiek voor Kostenramingen in de GWW-sector. In de opslagfactoren die in de raming worden toegepast worden zaken als engineering, winst en risico, algemene kosten, vergunningen, e.d. aan de hand van percentages aan de ramingen toegevoegd.

Als laatste stap wordt bepaald welke maatregel (in grond of constructief) op welke plaats in de omgeving kan worden ingepast. Hierbij kan naar keuze ook de buitendijkse ruimte worden benut. Er wordt geoptimaliseerd op basis van de eenheidskosten van de maatregelen om zodoende de totale versterkingskosten op de dijksectie te minimaliseren. KOSWAT maakt hierbij gebruik van databases[^2] met gegevens over de omgeving van de dijk, waarin is vastgelegd op welke plek bijvoorbeeld bebouwing, spoorwegen en grote waterpartijen een grens stellen aan de beschikbare ruimte. Deze database bevat eveneens gegevens over weginfrastructuur die in geval van een versterking vervangen dient te worden. Op plaatsen waar (weg)infrastructuur direct achter de dijk ligt kan het model kiezen om bepaalde constructieve maatregelen toe te passen omdat deze goedkoper zijn dan het vervangen van de weg. Op een dijksectie wordt zodoende vaak een mix van maatregelen gevonden waarbij vervolgens de totale kosten worden bepaald (zie [Figuur 2](#figuur-2)).

<a id="figuur-2"></a>

![Figuur 2](images/figuur2.png)

_Figuur 2 Voorbeeld KOSWAT mix van maatregelen op een dijksectie. Naar keuze kunnen hierbij ook buitendijkse maatregelen worden geselecteerd._

Om voldoende vertrouwen in de raming te krijgen wordt getracht om de basis van de raming (dus het ontwerp) zo goed mogelijk aan te laten sluiten bij de uitvoeringspraktijk, maar we moeten ons daarbij realiseren dat KOSWAT de kosten behorend bij een mógelijke oplossing raamt, en niet per definitie bij dé oplossing die uiteindelijk ook daadwerkelijk aangelegd wordt. De raming van KOSWAT kan daarmee gezien worden als een budgetraming, het geeft een richting aan het bedrag dat nodig is om de betreffende dijk vanuit waterveiligheidsoogpunt[^3] te versterken.

De KOSWAT-kostendatabases (eenheidsprijzen en opslagfactoren) zijn opgesteld door Rijkswaterstaat Grote Projecten en Onderhoud (RWS GPO) en worden door RWS-GPO regelmatig van een update[^4] voorzien. Hierbij worden inzichten en gegevens uit een groot aantal referentieprojecten gebruikt. Ook de uitgevoerde validatie aan de hand van uitgevoerde HWBP projecten dient hierbij als input.

[^1]: In KOSWAT aanwezige maatregelen naast de traditionele (binnendijkse) grondmaatregel zijn een buitendijkse grondmaatregel, een kwelscherm, een (innovatieve) maatregel tegen piping (Verticaal Zanddicht Geotextiel (VZG) of een Grof-Zand-Barrière (GZB)), een (onverankerde) stabiliteitswand in de dijkteen of een zelfkerende (verankerde damwand of diepwand) tot in de kruin, en tenslotte een kistdam.

[^2]: De database in KOSWAT is gebaseerd op de BAG, TOP10NL, het Nationaal WegenBestand, ProRail Spoorbaandelen, en andere bestanden en is met de release van KOSWAT geüpdatet eind 2025.

[^3]: Het toevoegen van ruimtelijke kwaliteit (fietspaden, recreatie, etc.) valt buiten de scope van KOSWAT.

[^4]: Laatste update die heeft plaatsgevonden is prijspeil 2022, met een indexatie naar 2023.