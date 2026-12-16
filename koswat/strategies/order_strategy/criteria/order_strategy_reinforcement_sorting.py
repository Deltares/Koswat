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

from koswat.dike_reinforcements.reinforcement_profile.outside_slope.cofferdam_reinforcement_profile import (
    CofferdamReinforcementProfile,
)
from koswat.dike_reinforcements.reinforcement_profile.standard.soil_reinforcement_profile import (
    SoilReinforcementProfile,
)
from koswat.strategies.order_strategy.criteria.order_strategy_reinforcement_sort_criteria import (
    OrderStrategyReinforcementSortCriteria,
)
from koswat.strategies.strategy_reinforcement_input import (
    StrategyReinforcementInputProtocol,
)


class OrderStrategyReinforcementSorting:
    """
    Orders a list of strategy reinforcements based on the criteria from
    `OrderStrategyReinforcementFilterCriteria`
    """

    def sort(
        self, strategy_reinforcements: list[StrategyReinforcementInputProtocol]
    ) -> list[StrategyReinforcementInputProtocol]:
        """
        Sorts the strategy reinforcements input based on their descending ground level surface
        and associated costs.
        """
        # Get the eligible strategies based on the skip criteria
        if not strategy_reinforcements:
            return []

        # SoilReinforcement, if active
        _reinforcement_as_head = (
            strategy_reinforcements[0].reinforcement_type == SoilReinforcementProfile
        )

        # Cofferdam, if present
        _reinforcement_as_tail = (
            strategy_reinforcements[-1].reinforcement_type
            == CofferdamReinforcementProfile
        )

        # Always skip from sorting the last item (Cofferdam).
        _list_to_sort = (
            strategy_reinforcements[1:]
            if _reinforcement_as_head
            else strategy_reinforcements
        )
        _list_to_sort = _list_to_sort[:-1] if _reinforcement_as_tail else _list_to_sort

        _sorted_list = OrderStrategyReinforcementSortCriteria().sort(_list_to_sort)

        # Reappend the first and last items to the sorted list, if applicable
        if _reinforcement_as_head:
            _sorted_list.insert(0, strategy_reinforcements[0])
        if _reinforcement_as_tail:
            _sorted_list.append(strategy_reinforcements[-1])

        return _sorted_list
