"""
                GNU GENERAL PUBLIC LICENSE
                  Version 3, 29 June 2007

KOSWAT, from the Dutch combination of words 'Kosten van Waterkeringen' (costs of dike reinforcements)
Copyright (C) 2025 Stichting Deltares

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
"""

from dataclasses import dataclass, field

from koswat.configuration.koswat_config_protocol import KoswatConfigProtocol
from koswat.configuration.settings.reinforcements.koswat_cofferdam_settings import (
    KoswatCofferdamSettings,
)
from koswat.configuration.settings.reinforcements.koswat_piping_wall_settings import (
    KoswatPipingWallSettings,
)
from koswat.configuration.settings.reinforcements.koswat_soil_settings import (
    KoswatSoilSettings,
)
from koswat.configuration.settings.reinforcements.koswat_soil_waterside_settings import (
    KoswatSoilWatersideSettings,
)
from koswat.configuration.settings.reinforcements.koswat_stability_wall_crest_settings import (
    KoswatStabilityWallCrestSettings,
)
from koswat.configuration.settings.reinforcements.koswat_stability_wall_toe_settings import (
    KoswatStabilityWallToeSettings,
)
from koswat.configuration.settings.reinforcements.koswat_vps_settings import (
    KoswatVPSSettings,
)


@dataclass
class KoswatReinforcementSettings(KoswatConfigProtocol):
    """
    Wrapper of all settings per reinforcement.
    """

    soil_settings: KoswatSoilSettings = field(default_factory=KoswatSoilSettings)
    soil_waterside_settings: KoswatSoilWatersideSettings = field(
        default_factory=KoswatSoilWatersideSettings
    )
    vps_settings: KoswatVPSSettings = field(default_factory=KoswatVPSSettings)
    piping_wall_settings: KoswatPipingWallSettings = field(
        default_factory=KoswatPipingWallSettings
    )
    stability_wall_toe_settings: KoswatStabilityWallToeSettings = field(
        default_factory=KoswatStabilityWallToeSettings
    )
    stability_wall_crest_settings: KoswatStabilityWallCrestSettings = field(
        default_factory=KoswatStabilityWallCrestSettings
    )
    cofferdam_settings: KoswatCofferdamSettings = field(
        default_factory=KoswatCofferdamSettings
    )

    # By definition set to None to force its explicit definition.
    allow_waterside_reinforcement: bool = None

    def is_valid(self) -> bool:
        return True
