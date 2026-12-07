"""
                GNU GENERAL PUBLIC LICENSE
                  Version 3, 29 June 2007

KOSWAT, from the dutch combination of words `Kosts-Wat` (what are the costs)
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

from __future__ import annotations

from dataclasses import dataclass, field

from koswat.core.io.csv.koswat_csv_fom_protocol import KoswatCsvFomProtocol
from koswat.dike.surroundings.point import PointSurroundingsProtocol


@dataclass
class KoswatSurroundingsCsvFom(KoswatCsvFomProtocol):
    points_surroundings_list: list[PointSurroundingsProtocol] = field(
        default_factory=lambda: []
    )
    traject: str = ""

    def is_valid(self) -> bool:
        return any(self.points_surroundings_list)

    def locations_identical(self, other: KoswatSurroundingsCsvFom) -> bool:
        """
        Check if the locations are identical.

        Args:
            other (KoswatSurroundingsCsvFom): The other KoswatSurroundingsCsvFom to compare.

        Returns:
            bool: True if the locations are identical, False otherwise.
        """
        if len(self.points_surroundings_list) != len(other.points_surroundings_list):
            return False

        current_locations = {point.location for point in self.points_surroundings_list}
        other_locations = {point.location for point in other.points_surroundings_list}

        return current_locations == other_locations

    def merge(self, other: KoswatSurroundingsCsvFom) -> None:
        """
        Merge another KoswatSurroundingsCsvFom into this one.

        Args:
            other (KoswatSurroundingsCsvFom): The other KoswatSurroundingsCsvFom to merge.

        Raises:
            ValueError: If the trajects of the two objects do not match.
        """
        if other.traject != self.traject:
            raise ValueError("Cannot merge surroundings fom with different trajects.")

        # Note: Suboptimal, but sufficient for now.
        _as_dict = {point.location: point for point in self.points_surroundings_list}
        if len(_as_dict) != len(self.points_surroundings_list):
            raise ValueError(
                "Duplicate locations detected in the current surroundings file."
            )

        for _point in other.points_surroundings_list:
            if _point.location not in _as_dict:
                self.points_surroundings_list.append(_point)
            else:
                _as_dict[_point.location].merge(_point)

    def set_polderside_infrastructure(self) -> None:
        """
        Set the infrastructure surroundings for polderside.
        """
        if isinstance(self.points_surroundings_list[0], PointSurroundingsProtocol):
            raise TypeError("Expected PointInfrastructureSurroundings")

        for _point in self.points_surroundings_list:
            _point.set_polderside()

    def set_waterside_infrastructure(self) -> None:
        """
        Set the infrastructure surroundings for waterside.
        """
        if isinstance(self.points_surroundings_list[0], PointSurroundingsProtocol):
            raise TypeError("Expected PointInfrastructureSurroundings")

        for _point in self.points_surroundings_list:
            _point.set_waterside()
