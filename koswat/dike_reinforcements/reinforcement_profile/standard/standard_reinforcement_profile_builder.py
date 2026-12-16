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

from koswat.configuration.settings import KoswatScenario
from koswat.dike.characteristic_points.characteristic_points import CharacteristicPoints
from koswat.dike.characteristic_points.characteristic_points_builder import (
    CharacteristicPointsBuilder,
)
from koswat.dike.profile.koswat_profile import KoswatProfileBase
from koswat.dike_reinforcements.input_profile import (
    PipingWallInputProfileCalculation,
    SoilInputProfileCalculation,
    StabilityWallCrestInputProfileCalculation,
    StabilityWallToeInputProfileCalculation,
    VPSInputProfileCalculation,
)
from koswat.dike_reinforcements.input_profile.reinforcement_input_profile_calculation_protocol import (
    ReinforcementInputProfileCalculationProtocol,
)
from koswat.dike_reinforcements.input_profile.reinforcement_input_profile_protocol import (
    ReinforcementInputProfileProtocol,
)
from koswat.dike_reinforcements.input_profile.soil_waterside.soil_waterside_input_profile_calculation import (
    SoilWatersideInputProfileCalculation,
)
from koswat.dike_reinforcements.reinforcement_layers.outside_slope_reinforcement_layers_wrapper_builder import (
    OutsideSlopeReinforcementLayersWrapperBuilder,
)
from koswat.dike_reinforcements.reinforcement_layers.reinforcement_layers_wrapper import (
    ReinforcementLayersWrapper,
)
from koswat.dike_reinforcements.reinforcement_layers.standard_reinforcement_layers_wrapper_builder import (
    StandardReinforcementLayersWrapperBuilder,
)
from koswat.dike_reinforcements.reinforcement_profile.reinforcement_profile_builder_base import (
    ReinforcementProfileBuilderBase,
)
from koswat.dike_reinforcements.reinforcement_profile.standard import (
    PipingWallReinforcementProfile,
    SoilReinforcementProfile,
    StabilityWallCrestReinforcementProfile,
    StabilityWallToeReinforcementProfile,
    VPSReinforcementProfile,
)
from koswat.dike_reinforcements.reinforcement_profile.standard.soil_waterside_reinforcement_profile import (
    SoilWatersideReinforcementProfile,
)
from koswat.dike_reinforcements.reinforcement_profile.standard.standard_reinforcement_profile import (
    StandardReinforcementProfile,
)


class StandardReinforcementProfileBuilder(ReinforcementProfileBuilderBase):
    base_profile: KoswatProfileBase
    scenario: KoswatScenario
    reinforcement_profile_type: type[StandardReinforcementProfile]

    @staticmethod
    def get_input_profile_calculator(
        reinforcement_type: type[StandardReinforcementProfile],
    ) -> ReinforcementInputProfileCalculationProtocol:
        """
        Get the input profile calculator for the given reinforcement type.

        Args:
            reinforcement_type (type[StandardReinforcementProfile]): The reinforcement type.

        Raises:
            NotImplementedError: The given reinforcement type is not supported.

        Returns:
            ReinforcementInputProfileCalculationProtocol: The input profile calculator.
        """
        if issubclass(reinforcement_type, SoilReinforcementProfile):
            return SoilInputProfileCalculation()
        if issubclass(reinforcement_type, SoilWatersideReinforcementProfile):
            return SoilWatersideInputProfileCalculation()
        if issubclass(reinforcement_type, VPSReinforcementProfile):
            return VPSInputProfileCalculation()
        if issubclass(reinforcement_type, PipingWallReinforcementProfile):
            return PipingWallInputProfileCalculation()
        if issubclass(reinforcement_type, StabilityWallCrestReinforcementProfile):
            return StabilityWallCrestInputProfileCalculation()
        if issubclass(reinforcement_type, StabilityWallToeReinforcementProfile):
            return StabilityWallToeInputProfileCalculation()
        raise NotImplementedError(f"Type {reinforcement_type} not supported.")

    def _get_reinforcement_layers_wrapper(
        self, profile_points: CharacteristicPoints
    ) -> ReinforcementLayersWrapper:
        _unchanged_outside_slope = (
            self.scenario.waterside_slope
            == self.base_profile.input_data.waterside_slope
        )
        _layers_builder = (
            StandardReinforcementLayersWrapperBuilder()
            if _unchanged_outside_slope
            else OutsideSlopeReinforcementLayersWrapperBuilder()
        )
        _layers_builder.layers_data = self.base_profile.layers_wrapper.as_data_dict()
        _layers_builder.profile_points = profile_points.points
        return _layers_builder.build()

    def _get_characteristic_points(
        self,
        input_profile: ReinforcementInputProfileProtocol,
    ) -> CharacteristicPoints:
        _char_points_builder = CharacteristicPointsBuilder()
        _char_points_builder.input_profile = input_profile
        _char_points_builder.p4_x_coordinate = (
            self.scenario.d_h * self.scenario.waterside_slope
        )
        return _char_points_builder.build()
