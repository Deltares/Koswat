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

from typing import Protocol, runtime_checkable

from shapely import Point


@runtime_checkable
class PointSurroundingsProtocol(Protocol):
    """
    Protocol for classes describing the surroundings on a certain point.
    """

    section: str
    traject_order: int
    location: Point

    def merge(self, other: PointSurroundingsProtocol) -> None:
        """
        Merge 2 instances of `PointSurroundingsProtocol`.

        Args:
            other (PointSurroundingsProtocol): The other instance to merge.
        """
        pass
