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

from __future__ import annotations

from dataclasses import dataclass, field

from koswat.configuration.io.csv.koswat_surroundings_csv_fom import (
    KoswatSurroundingsCsvFom,
)
from koswat.dike.surroundings.point.point_infrastructure_surroundings import (
    PointInfrastructureSurroundings,
)


@dataclass
class KoswatInfrastructureSurroundingsCsvFom(KoswatSurroundingsCsvFom):
    """
    Specialized subclass for infrastructure surroundings.
    """

    points_surroundings_list: list[PointInfrastructureSurroundings] = field(
        default_factory=list
    )
    traject: str = ""

    def set_polderside_infrastructure(self) -> None:
        """
        Set the infrastructure surroundings for polderside.
        """
        for _point in self.points_surroundings_list:
            _point.set_polderside()

    def set_waterside_infrastructure(self) -> None:
        """
        Set the infrastructure surroundings for waterside.
        """
        for _point in self.points_surroundings_list:
            _point.set_waterside()
