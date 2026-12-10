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

import math
from typing import Protocol, runtime_checkable

from koswat.dike.koswat_profile_protocol import KoswatProfileProtocol
from koswat.dike_reinforcements.input_profile.reinforcement_input_profile_protocol import (
    ReinforcementInputProfileProtocol,
)
from koswat.dike_reinforcements.reinforcement_layers.reinforcement_layers_wrapper import (
    ReinforcementLayersWrapper,
)
from koswat.dike_reinforcements.reinforcement_profile.reinforcement_room_calculator import (
    ReinforcementRoomCalculatorProtocol,
)


@runtime_checkable
class ReinforcementProfileProtocol(KoswatProfileProtocol, Protocol):
    """
    Extension of the `KoswatProfileProtocol` to define the properties of a calculated reinforcement.
    """

    output_name: str
    input_data: ReinforcementInputProfileProtocol
    layers_wrapper: ReinforcementLayersWrapper
    old_profile: KoswatProfileProtocol
    new_ground_level_surface: float
    new_ground_waterside: float
    new_ground_polderside: float

    def get_reinforcement_room_calculator(
        self, waterside_allowed: bool
    ) -> ReinforcementRoomCalculatorProtocol:
        """
        Retrieves a calculator that takes into account the available room at the waterside and/or polderside.

        Args:
            waterside_allowed (bool): Whether to take into account the available room at the waterside.

        Returns:
            ReinforcementRoomCalculatorProtocol: The calculator.
        """
        pass

    @property
    def waterside_changed(self) -> bool:
        """
        Check if the waterside part of the reinforced profile is changed compared to the old profile.

        Returns:
            bool: True if the waterside part of the reinforced profile has changed compared to the old profile.
        """
        pass
