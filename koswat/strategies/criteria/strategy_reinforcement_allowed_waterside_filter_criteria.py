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

from koswat.dike_reinforcements.reinforcement_profile.standard.soil_waterside_reinforcement_profile import (
    SoilWatersideReinforcementProfile,
)
from koswat.strategies.strategy_reinforcement_filter_criteria_protocol import (
    StrategyReinforcementFilterCriteriaProtocol,
)
from koswat.strategies.strategy_reinforcement_input import (
    StrategyReinforcementInputProtocol,
)


class StrategyReinforcementAllowedWatersideFilterCriteria(
    StrategyReinforcementFilterCriteriaProtocol
):
    """
    This class is used to filter reinforcement profiles based on whether waterside reinforcements are allowed.
    It allows only reinforcements that are not of type `SoilWatersideReinforcementProfile` to pass the filter
    when waterside reinforcements are not allowed.
    """

    def __init__(self, waterside_reinforcement_allowed: bool) -> None:
        self._allowed_waterside_reinforcement = waterside_reinforcement_allowed

    def criteria_met_by(
        self, strategy_reinforcement: StrategyReinforcementInputProtocol
    ) -> bool:
        return (
            self._allowed_waterside_reinforcement
            or strategy_reinforcement.reinforcement_type
            != SoilWatersideReinforcementProfile
        )
