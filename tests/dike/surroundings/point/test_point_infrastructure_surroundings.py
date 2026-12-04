from collections.abc import Callable

import pytest

from koswat.dike.surroundings.point import (
    PointInfrastructureSurroundings,
    PointObstacleSurroundings,
    PointSurroundingsProtocol,
)
from tests.conftest import PointSurroundingsTestCase


class TestPointInfrastructureSurroundings:
    def test_initialize_point_surroundings(self):
        _p_s = PointInfrastructureSurroundings()
        assert isinstance(_p_s, PointInfrastructureSurroundings)
        assert isinstance(_p_s, PointSurroundingsProtocol)
        assert not _p_s.section
        assert not _p_s.location
        assert not _p_s.polderside_surroundings

    @pytest.mark.parametrize(
        "obstacle_type", [PointObstacleSurroundings, PointInfrastructureSurroundings]
    )
    def test_when_testing_equality_given_comparable_type_then_return_true(
        self, obstacle_type: type[PointSurroundingsProtocol]
    ):
        # Given
        _traject_order = 123
        _this = PointInfrastructureSurroundings(traject_order=_traject_order)
        _other = obstacle_type()
        _other.traject_order = _traject_order

        # When/Then
        assert _this == _other

    @pytest.mark.parametrize("is_polderside", [True, False])
    def test_when_set_infrastructure_given_is_polderside_then_sets_the_correct_surroundings(
        self, is_polderside: bool
    ):
        # 1. Define test data.
        _ps = PointInfrastructureSurroundings(imported_surroundings={1: 1})

        # 2. Run test.
        _ps.set_infrastructure(is_polderside)

        # 3. Verify expectations.
        assert any(_ps.polderside_surroundings) == is_polderside
        assert any(_ps.waterside_surroundings) == (not is_polderside)

    @pytest.mark.parametrize("is_polderside", [True, False])
    def test_when_merge_given_valid_input_then_merges_correctly(
        self, is_polderside: bool
    ):
        # 1. Define test data.
        _this_surroundings = {10.0: 1.0, 20.0: 2.0}
        _this = PointInfrastructureSurroundings(
            imported_surroundings=_this_surroundings
        )
        _this.set_infrastructure(is_polderside)

        _other_surroundings = {50.0: 5.0, 60.0: 6.0}
        _other = PointInfrastructureSurroundings(
            imported_surroundings=_other_surroundings
        )

        # 2. Run test.
        _this.merge(_other)

        # 3. Verify expectations.
        assert (_this.polderside_surroundings == _this_surroundings) == is_polderside
        assert (_this.waterside_surroundings == _other_surroundings) == is_polderside

    def test_when_merge_given_invalid_input_then_raises_type_error(self):
        _polderside = PointInfrastructureSurroundings()
        _waterside = PointObstacleSurroundings()
        with pytest.raises(TypeError):
            _polderside.merge(_waterside)

    def test_get_total_infrastructure_per_zone_with_costs_calculator_case(
        self,
        point_surroundings_for_zones_builder_fixture: tuple[
            Callable[[], PointInfrastructureSurroundings], PointSurroundingsTestCase
        ],
    ):
        # 1. Define test data.
        (
            _point_surroundings_builder,
            _point_surroundings_case,
        ) = point_surroundings_for_zones_builder_fixture
        _ps = _point_surroundings_builder()
        assert isinstance(_ps, PointInfrastructureSurroundings)
        assert isinstance(_ps, PointSurroundingsProtocol)

        # 2. Run test.
        _result = _ps.get_total_infrastructure_per_zone(
            _point_surroundings_case.zone_a_limits,
            _point_surroundings_case.zone_b_limits,
            _point_surroundings_case.zone_c_limits,
        )

        # 3. Verify expectations.
        assert _result == _point_surroundings_case.expected_total_lengths

    @pytest.mark.parametrize(
        "zones, polderside_surroundings, expected_values",
        [
            pytest.param(
                [(-5, 0), (0, 5), (5, 25)],
                {30: 0, 35: 5},
                [0.0, 0.0, 0.0],
                id="No infra in zone A, B or C.",
            ),
            pytest.param(
                [(-5, 0), (0, 8), (8, 76)],
                {5.0: 0.0, 10.0: 1.0, 20.0: 0.0, 25.0: 1.0},
                [0.0, 1.0, 1.0],
                id="Overlapping distances.",
            ),
        ],
    )
    def test_get_total_infrastructure_per_zone_given_zones_and_surround_matrix(
        self,
        zones: list[tuple[float, float]],
        polderside_surroundings: dict[float, float],
        expected_values: list[float],
    ):
        # 1. Define test data.
        _ps = PointInfrastructureSurroundings(
            polderside_surroundings=polderside_surroundings
        )

        # 2. Run test.
        _total_infra = _ps.get_total_infrastructure_per_zone(*zones)

        # 3. Verify expectations.
        assert _total_infra == expected_values

    @pytest.fixture(
        params=[True, False],
        ids=["Polderside", "No polderside"],
        name="polderside_surroundings",
    )
    def _get_polderside_surroundings(self, request) -> tuple[dict, bool]:
        if request.param:
            return {0: 0}, True
        return {}, False

    @pytest.fixture(
        params=[True, False],
        ids=["Waterside", "No waterside"],
        name="waterside_surroundings",
    )
    def _get_waterside_surroundings(self, request) -> tuple[dict, bool]:
        if request.param:
            return {0: 0}, True
        return {}, False

    @pytest.fixture(name="infrastructure_surroundings")
    def _get_infrastructure_surroundings(
        self,
        polderside_surroundings: tuple[dict, bool],
        waterside_surroundings: tuple[dict, bool],
    ):
        return (
            PointInfrastructureSurroundings(
                polderside_surroundings=polderside_surroundings[0],
                waterside_surroundings=waterside_surroundings[0],
            ),
            polderside_surroundings[1] or waterside_surroundings[1],
        )

    def test_when_has_surroundings_given_surroundings_then_returns_expected_value(
        self, infrastructure_surroundings: tuple[PointInfrastructureSurroundings, bool]
    ):
        # 1. Define test data.
        _infrastructure_surroundings = infrastructure_surroundings[0]
        _expected_result = infrastructure_surroundings[1]

        # 2. Run test.
        _result = _infrastructure_surroundings.has_surroundings

        # 3. Verify.
        assert _result == _expected_result
