"""
                GNU GENERAL PUBLIC LICENSE
                  Version 3, 29 June 2007

KOSWAT, from the Dutch combination of words 'Kosten van Waterkeringen' (costs of dike reinforcements)
Copyright (C) 2026 Stichting Deltares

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

from dataclasses import dataclass
from typing import Any

from koswat.configuration.koswat_config_protocol import KoswatConfigProtocol
from koswat.configuration.settings.koswat_general_settings import SurtaxFactorEnum


@dataclass
class KoswatSoilWatersideSettings(KoswatConfigProtocol):
    """
    Settings related to Waterside soil reinforcement
    """

    active: bool = True
    soil_surtax_factor: SurtaxFactorEnum = SurtaxFactorEnum.MOEILIJK
    land_purchase_surtax_factor: SurtaxFactorEnum = SurtaxFactorEnum.MOEILIJK
    min_berm_height: float = 0.5
    max_berm_height_factor: float = 0.4
    factor_increase_berm_height: float = 0.05

    def is_valid(self) -> bool:
        return True

    def set_defaults(
        self, other: "KoswatSoilWatersideSettings"
    ) -> "KoswatSoilWatersideSettings":
        """
        Add the defaults from another KoswatSoilWatersideSettings instance to this instance, if not set.

        Args:
            other (KoswatSoilWatersideSettings): The other instance to get defaults from.

        Raises:
            TypeError: If the other instance has a different type.

        Returns:
            KoswatSoilWatersideSettings: The instance with defaults set.
        """
        if not isinstance(other, KoswatSoilWatersideSettings):
            raise TypeError(
                "Can only merge with another KoswatSoilWatersideSettings instance."
            )

        def _set_default(this_value: Any, other_value: Any) -> Any:
            if this_value is None:
                return other_value
            return this_value

        self.active = _set_default(self.active, other.active)
        self.soil_surtax_factor = _set_default(
            self.soil_surtax_factor, other.soil_surtax_factor
        )
        self.land_purchase_surtax_factor = _set_default(
            self.land_purchase_surtax_factor, other.land_purchase_surtax_factor
        )
        self.min_berm_height = _set_default(self.min_berm_height, other.min_berm_height)
        self.max_berm_height_factor = _set_default(
            self.max_berm_height_factor, other.max_berm_height_factor
        )
        self.factor_increase_berm_height = _set_default(
            self.factor_increase_berm_height, other.factor_increase_berm_height
        )

        return self
