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
from koswat.configuration.settings.koswat_general_settings import ConstructionTypeEnum
from koswat.configuration.settings.reinforcements.koswat_reinforcement_settings import (
    KoswatReinforcementSettings,
)
from koswat.configuration.settings.reinforcements.koswat_stability_wall_crest_settings import (
    KoswatStabilityWallCrestSettings,
)
from koswat.dike.koswat_input_profile_protocol import KoswatInputProfileProtocol
from koswat.dike.koswat_profile_protocol import KoswatProfileProtocol
from koswat.dike_reinforcements.input_profile.input_profile_enum import InputProfileEnum
from koswat.dike_reinforcements.input_profile.reinforcement_input_profile_calculation_base import (
    ReinforcementInputProfileCalculationBase,
)
from koswat.dike_reinforcements.input_profile.reinforcement_input_profile_calculation_protocol import (
    ReinforcementInputProfileCalculationProtocol,
)
from koswat.dike_reinforcements.input_profile.stability_wall_crest.stability_wall_crest_input_profile import (
    StabilityWallCrestInputProfile,
)
from koswat.dike_reinforcements.reinforcement_profile.berm_calculator.berm_calculated_factors import (
    BermCalculatedFactors,
)
from koswat.dike_reinforcements.reinforcement_profile.berm_calculator.berm_calculator_factory import (
    BermCalculatorFactory,
)
from koswat.dike_reinforcements.reinforcement_profile.berm_calculator.no_berm_calculator import (
    NoBermCalculator,
)


class StabilityWallCrestInputProfileCalculation(
    ReinforcementInputProfileCalculationBase,
    ReinforcementInputProfileCalculationProtocol,
):
    base_profile: KoswatProfileProtocol
    reinforcement_settings: KoswatReinforcementSettings
    scenario: KoswatScenario

    def __init__(self) -> None:
        self.base_profile = None
        self.scenario = None

    @staticmethod
    def _calculate_length_stability_wall(
        old_data: KoswatInputProfileProtocol,
        stability_wall_settings: KoswatStabilityWallCrestSettings,
        seepage_length: float,
        stab_wall: bool,
        new_crest_height: float,
    ) -> float:
        if stab_wall:
            _dike_height = (new_crest_height - 0.5) - old_data.polderside_ground_level
            _length_stability = (_dike_height + old_data.thickness_cover_layer) * 3
            if seepage_length == 0:
                # Length of wall is not determined by piping.
                _length_piping = 0.0
            else:
                _length_piping = (
                    (seepage_length / 6)
                    + old_data.thickness_cover_layer
                    + (new_crest_height - 0.5)
                    - old_data.polderside_ground_level
                )
        else:
            _length_stability = 0
            if seepage_length == 0:
                # Length of wall is not determined by piping.
                _length_piping = 0.0
            else:
                # Length of wall zoals bij kwelscherm
                _length_piping = (
                    (seepage_length / 6)
                    + old_data.thickness_cover_layer
                    + 1  # 1 m in bestaande dijklichaam
                )

        return round(
            min(
                max(
                    _length_piping,
                    _length_stability,
                    stability_wall_settings.min_length_stability_wall,
                ),
                stability_wall_settings.max_length_stability_wall,
            ),
            1,
        )

    @staticmethod
    def _determine_construction_type(
        transition: float,
        construction_length: float,
    ) -> ConstructionTypeEnum | None:
        if construction_length == 0.0:
            return None
        if construction_length <= transition:
            return ConstructionTypeEnum.DAMWAND_VERANKERD
        return ConstructionTypeEnum.DIEPWAND

    def build(self) -> StabilityWallCrestInputProfile:
        _reinforced_data = self._get_reinforcement_profile(
            StabilityWallCrestInputProfile, self.base_profile.input_data, self.scenario
        )
        assert isinstance(_reinforced_data, StabilityWallCrestInputProfile)

        _reinforced_data.active = (
            self.reinforcement_settings.stability_wall_crest_settings.active
        )

        # Berm calculation
        _calculated_factors = BermCalculatedFactors.from_calculation_input(
            self.base_profile.input_data,
            _reinforced_data,
            self.reinforcement_settings,
            self.scenario,
        )
        _polderside_berm_calculator = (
            BermCalculatorFactory.get_polderside_berm_calculator(
                InputProfileEnum.STABILITY_WALL_CREST, _calculated_factors
            )
        )
        _calculator_result = _polderside_berm_calculator.calculate(
            self.base_profile.input_data, _reinforced_data
        )
        _reinforced_data.polderside_berm_width = _calculator_result.berm_width
        _reinforced_data.polderside_berm_height = _calculator_result.berm_height
        _reinforced_data.polderside_slope = _calculator_result.slope

        # Construction calculations
        _dikebase_piping_realized = (
            self.scenario.d_h * _reinforced_data.waterside_slope
            + _reinforced_data.crest_width
            + _polderside_berm_calculator.dike_height_new
            * _reinforced_data.polderside_slope
            + _reinforced_data.polderside_berm_width
        )
        _dikebase_piping_needed = (
            _polderside_berm_calculator.dikebase_piping_old + self.scenario.d_p
        )
        _seepage_length = max(_dikebase_piping_needed - _dikebase_piping_realized, 0)
        _stab_wall = isinstance(_polderside_berm_calculator, NoBermCalculator)
        _reinforced_data.construction_length = self._calculate_length_stability_wall(
            self.base_profile.input_data,
            self.reinforcement_settings.stability_wall_crest_settings,
            _seepage_length,
            _stab_wall,
            _reinforced_data.crest_height,
        )
        _reinforced_data.construction_type = self._determine_construction_type(
            self.reinforcement_settings.stability_wall_crest_settings.transition_sheetpile_diaphragm_wall,
            _reinforced_data.construction_length,
        )

        # Settings
        _reinforced_data.soil_surtax_factor = (
            self.reinforcement_settings.stability_wall_crest_settings.soil_surtax_factor
        )
        _reinforced_data.constructive_surtax_factor = (
            self.reinforcement_settings.stability_wall_crest_settings.constructive_surtax_factor
        )
        _reinforced_data.land_purchase_surtax_factor = (
            self.reinforcement_settings.stability_wall_crest_settings.land_purchase_surtax_factor
        )

        return _reinforced_data
