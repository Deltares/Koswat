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

from typing import Protocol, runtime_checkable

from koswat.strategies.strategy_input import StrategyInput
from koswat.strategies.strategy_output import StrategyOutput


@runtime_checkable
class StrategyProtocol(Protocol):
    """
    Represents a strategy, which is applied invoking the `apply_strategy` method.

    """

    def apply_strategy(
        self,
        strategy_input: StrategyInput,
    ) -> StrategyOutput:
        """
        Applies a specific strategy by matching each location (`PointSurroundingsProtocol`)
         to a valid reinforcement type (`ReinforcementProfileProtocol`).

        Args:
            strategy_input (`StrategyInput`): Input data structure containing locations and available reinforcements for each of them.

        Returns:
            StrategyOutput: Output data structure containing the selected reinforcements for each location.
        """
