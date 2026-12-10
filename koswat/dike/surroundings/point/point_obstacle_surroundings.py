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

from __future__ import annotations

import math
from dataclasses import dataclass

from shapely import Point

from .point_surroundings_protocol import PointSurroundingsProtocol


@dataclass(kw_only=True)
class PointObstacleSurroundings(PointSurroundingsProtocol):
    """
    Object representing a `meter` with `x`, `y` coordinates in a polder (or else),
    extended with obstacle specific properties.
    """

    section: str = ""
    traject_order: int = -1
    location: Point | None = None

    inside_distance: float = math.nan
    outside_distance: float = math.nan
    angle_inside: float = math.nan
    angle_outside: float = math.nan

    def __hash__(self):
        """
        Overriding of the "magic" hash operator required
        so that `PointObstacleSurroundings` can be used as a key in a python dict.
        It cannot be inherited from the parent class as the child class adds new properties.
        """
        return hash(self.traject_order)

    def __eq__(self, value: object) -> bool:
        """
        Overriding of the "magic" equality operator required
        so that `PointSurroundings` can be used as a key in a python dict.
        """
        if not isinstance(value, PointSurroundingsProtocol):
            return False
        return hash(self) == hash(value)

    def merge(self, other: PointSurroundingsProtocol) -> None:
        if not isinstance(other, PointObstacleSurroundings):
            raise TypeError(
                f"Expected an instance of PointObstacleSurroundings, got {type(other)}"
            )

        def _get_min_value(value_1: float, value_2: float) -> float:
            if math.isnan(value_1):
                return value_2
            if math.isnan(value_2):
                return value_1
            return min(value_1, value_2)

        self.inside_distance = _get_min_value(
            self.inside_distance, other.inside_distance
        )
        self.outside_distance = _get_min_value(
            self.outside_distance, other.outside_distance
        )
        self.angle_inside = _get_min_value(self.angle_inside, other.angle_inside)
        self.angle_outside = _get_min_value(self.angle_outside, other.angle_outside)
