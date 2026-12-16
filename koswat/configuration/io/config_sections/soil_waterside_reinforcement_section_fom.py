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

from typing import Any

from koswat.configuration.io.config_sections.config_section_fom_protocol import (
    ConfigSectionFomProtocol,
)
from koswat.configuration.io.config_sections.config_section_helper import (
    SectionConfigHelper,
)
from koswat.configuration.settings.koswat_general_settings import SurtaxFactorEnum
from koswat.configuration.settings.reinforcements.koswat_soil_waterside_settings import (
    KoswatSoilWatersideSettings,
)


class SoilWatersideReinforcementSectionFom(
    ConfigSectionFomProtocol, KoswatSoilWatersideSettings
):
    @classmethod
    def from_config(
        cls, input_dict: dict[str, Any], set_defaults: bool
    ) -> "SoilWatersideReinforcementSectionFom":
        _section = cls()

        _active = input_dict.get("actief", None)
        if set_defaults:
            _section.active = SectionConfigHelper.get_bool(_active)
        else:
            _section.active = SectionConfigHelper.get_bool_without_default(_active)

        def _get_enum(input_val: str | None) -> SurtaxFactorEnum:
            if set_defaults:
                return SectionConfigHelper.get_enum(input_val)
            return SectionConfigHelper.get_enum_without_default(input_val)

        _section.soil_surtax_factor = _get_enum(
            input_dict.get("opslagfactor_grond", None)
        )
        _section.land_purchase_surtax_factor = _get_enum(
            input_dict.get("opslagfactor_grondaankoop", None)
        )

        def _get_float(input_val: str | None) -> float:
            if set_defaults:
                return SectionConfigHelper.get_float(input_val)
            return SectionConfigHelper.get_float_without_default(input_val)

        _section.min_berm_height = _get_float(input_dict.get("min_bermhoogte", None))
        _section.max_berm_height_factor = _get_float(
            input_dict.get("max_bermhoogte_factor", None)
        )
        _section.factor_increase_berm_height = _get_float(
            input_dict.get("factor_toename_bermhoogte", None)
        )

        return _section
