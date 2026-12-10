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

from dataclasses import dataclass

from koswat.configuration.settings.costs.koswat_costs_settings import (
    KoswatCostsSettings,
)
from koswat.core.protocols import BuilderProtocol
from koswat.cost_report.infrastructure.multi_infrastructure_profile_costs_calculator_builder import (
    MultiInfrastructureProfileCostsCalculatorBuilder,
)
from koswat.cost_report.multi_location_profile.multi_location_profile_cost_report import (
    MultiLocationProfileCostReport,
)
from koswat.cost_report.profile.profile_cost_report_builder import (
    ProfileCostReportBuilder,
)
from koswat.dike.surroundings.wrapper.surroundings_wrapper import SurroundingsWrapper
from koswat.dike_reinforcements.reinforcement_profile.reinforcement_profile_protocol import (
    ReinforcementProfileProtocol,
)


@dataclass
class MultiLocationProfileCostReportBuilder(BuilderProtocol):
    surroundings: SurroundingsWrapper = None
    reinforced_profile: ReinforcementProfileProtocol = None
    koswat_costs_settings: KoswatCostsSettings = None
    waterside_reinforcement_allowed: bool = False

    def build(self) -> MultiLocationProfileCostReport:

        # Profile cost report builder
        _profile_cost_report_builder = ProfileCostReportBuilder(
            reinforced_profile=self.reinforced_profile,
            koswat_costs_settings=self.koswat_costs_settings,
        )

        _infra_calculator = MultiInfrastructureProfileCostsCalculatorBuilder(
            reinforced_profile=self.reinforced_profile,
            infrastructure_wrapper=self.surroundings.infrastructure_surroundings_wrapper,
            surtax_cost_settings=self.koswat_costs_settings.surtax_costs,
        ).build()

        # Multi-location profile cost report
        _room_calculator = self.reinforced_profile.get_reinforcement_room_calculator(
            self.waterside_reinforcement_allowed
        )

        return MultiLocationProfileCostReport(
            report_locations=self.surroundings.get_locations_at_safe_distance(
                _room_calculator
            ),
            profile_cost_report=_profile_cost_report_builder.build(),
            infra_multilocation_profile_cost_report=_infra_calculator.calculate(
                self.reinforced_profile
            ),
        )
