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

from dataclasses import dataclass, field

from koswat.dike.surroundings.point import PointObstacleSurroundings
from koswat.dike.surroundings.wrapper.infrastructure_surroundings_wrapper import (
    InfrastructureSurroundingsWrapper,
)
from koswat.dike.surroundings.wrapper.obstacle_surroundings_wrapper import (
    ObstacleSurroundingsWrapper,
)
from koswat.dike_reinforcements.reinforcement_profile.reinforcement_room_calculator import (
    ReinforcementRoomCalculatorProtocol,
)


@dataclass
class SurroundingsWrapper:
    dike_section: str = ""
    traject: str = ""
    subtraject: str = ""
    max_polderside_extension: float = float("nan")
    max_waterside_extension: float = float("nan")
    buffer_crest_waterside: float = float("nan")

    obstacle_surroundings_wrapper: ObstacleSurroundingsWrapper = field(
        default_factory=ObstacleSurroundingsWrapper
    )
    infrastructure_surroundings_wrapper: InfrastructureSurroundingsWrapper = field(
        default_factory=InfrastructureSurroundingsWrapper
    )

    def get_locations_at_safe_distance(
        self, room_calculator: ReinforcementRoomCalculatorProtocol
    ) -> list[PointObstacleSurroundings]:
        """
        Gets all locations which are safe from obstacle surroundings in a radius of `distance`.

        Args:
            room_calculator (ReinforcementRoomCalculatorProtocol): Room calculator to determine safe distances.

        Returns:
            list[PointObstacleSurroundings]: List of safe locations (points with surroundings).
        """
        return self.obstacle_surroundings_wrapper.get_locations_at_safe_distance(
            room_calculator
        )
