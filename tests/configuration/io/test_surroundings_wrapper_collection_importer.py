import shutil
import string
from collections.abc import Iterator
from pathlib import Path
from random import choices

import pytest

from koswat.configuration.io.config_sections import (
    InfrastructureSectionFom,
    SurroundingsSectionFom,
)
from koswat.configuration.io.surroundings_wrapper_collection_importer import (
    SurroundingsWrapperCollectionImporter,
)
from koswat.configuration.settings.costs.infastructure_costs_settings import (
    InfrastructureCostsSettings,
)
from koswat.configuration.settings.koswat_general_settings import (
    InfraCostsEnum,
    SurtaxFactorEnum,
)
from koswat.core.protocols.builder_protocol import BuilderProtocol
from koswat.dike.surroundings.wrapper.infrastructure_surroundings_wrapper import (
    InfrastructureSurroundingsWrapper,
)
from koswat.dike.surroundings.wrapper.obstacle_surroundings_wrapper import (
    ObstacleSurroundingsWrapper,
)
from koswat.dike.surroundings.wrapper.surroundings_wrapper import SurroundingsWrapper
from tests import get_fixturerequest_case_name, test_data, test_results


def get_surroundings_test_cases(surroundings_dir: Path) -> list[pytest.param]:
    return [
        pytest.param(_sap, id=f"Case - {_sap.stem}")
        for _sap in surroundings_dir.glob("*")
        if _sap.is_dir()
    ]


_surroundings_test_cases = get_surroundings_test_cases(
    test_data.joinpath("acceptance", "surroundings_analysis")
)
_surroundings_test_case_params = [
    pytest.param(_stc.values[0], id=_stc.id) for _stc in _surroundings_test_cases
]


class TestSurroundingsWrapperCollectionImporter:
    def test_initialize(self):
        # !. Define dummy importer.
        _importer = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=None,
            infrastructure_section_fom=None,
            surroundings_section_fom=None,
            traject_loc_shp_file=None,
            selected_locations=[],
            infrastructure_costs=None,
        )

        # 2. Validate expectations.
        assert isinstance(_importer, SurroundingsWrapperCollectionImporter)
        assert isinstance(_importer, BuilderProtocol)
        assert not _importer.traject_loc_shp_file
        assert not _importer.selected_locations
        assert not _importer.surroundings_section_fom
        assert not _importer.infrastructure_section_fom

    def _create_local_surroundings_dir_copy(
        self, request: pytest.FixtureRequest, surroundings_path: Path
    ) -> Path:
        # Create a copy of the directory in a temporary location
        _case_name = get_fixturerequest_case_name(request)
        # Add randomizer to prevent name clashes
        _case_name = (
            _case_name
            + "_"
            + "".join(choices(string.ascii_uppercase + string.digits, k=4))
        )
        _temp_dir = test_results.joinpath(_case_name, surroundings_path.stem)
        if _temp_dir.parent.exists():
            shutil.rmtree(_temp_dir.parent)
        shutil.copytree(surroundings_path, _temp_dir)
        return _temp_dir

    @pytest.fixture(name="local_surroundings_dir_copy_fixture")
    def _get_local_surroundings_dir_copy_fixture(
        self, request: pytest.FixtureRequest
    ) -> Iterator[Path]:
        # Remember! The database dir is the parent as in theory more
        # traject's surroundings are available in said dir.
        _temp_dir = self._create_local_surroundings_dir_copy(request, request.param)

        yield _temp_dir.parent

        # Remove the temporary directory.
        shutil.rmtree(_temp_dir.parent)

    @pytest.fixture(
        name="local_one_side_infra_fixture",
        params=[True, False],
        ids=["Polderside only", "Waterside only"],
    )
    def _get_local_one_side_infra_dir_(
        self, request: pytest.FixtureRequest
    ) -> Iterator[tuple[Path, bool]]:
        _temp_dir = self._create_local_surroundings_dir_copy(
            request, _surroundings_test_cases[0].values[0]
        )

        # Remove other side
        _remove_pattern = "_binnendijks_"
        if request.param:
            _remove_pattern = "_buitendijks_"

        for _file in (_temp_dir).glob(f"*{_remove_pattern}*"):
            _file.unlink()

        yield (_temp_dir.parent, request.param)
        shutil.rmtree(_temp_dir.parent)

    @pytest.fixture(
        name="surroundings_section_fom_fixture",
    )
    def _get_surroundings_section_fom_fixture(
        self,
    ) -> Iterator[SurroundingsSectionFom]:
        # Yield the surroundings section.
        yield SurroundingsSectionFom(
            construction_distance=50,
            construction_buffer=10,
            allow_waterside_reinforcement=True,
            max_polderside_extension=None,
            max_waterside_extension=None,
            obstacle_types={"bebouwing": 5, "spoorwegen": 10, "water": 0},
        )

    @pytest.fixture(name="infrastructure_section_fom_fixture")
    def _get_infrastructure_section_fom(self) -> Iterator[InfrastructureSectionFom]:
        yield InfrastructureSectionFom(
            active=True,
            surtax_factor_roads=SurtaxFactorEnum.NORMAAL,
            infrastructure_costs_0dh=InfraCostsEnum.GEEN,
            buffer_crest_waterside=0.42,
            roads_class2_width=2.4,
            roads_class24_width=4.2,
            roads_class47_width=24,
            roads_class7_width=42,
            roads_unknown_width=0.67,
        )

    @pytest.fixture(name="infrastructure_costs_settings_fixture")
    def _get_infrastructure_costs_settings(
        self,
    ) -> Iterator[InfrastructureCostsSettings]:
        yield InfrastructureCostsSettings(
            removing_roads_klasse2=1.0,
            removing_roads_klasse24=2.0,
            removing_roads_klasse47=3.0,
            removing_roads_klasse7=4.0,
            removing_roads_unknown=5.0,
            adding_roads_klasse2=2.0,
            adding_roads_klasse24=4.0,
            adding_roads_klasse47=5.0,
            adding_roads_klasse7=6.0,
            adding_roads_unknown=10.0,
        )

    @pytest.mark.parametrize(
        "local_surroundings_dir_copy_fixture",
        _surroundings_test_case_params,
        indirect=True,
    )
    def test_given_valid_surroundings_path_when_build_returns_surrounding_wrapper(
        self,
        local_surroundings_dir_copy_fixture: Path,
        surroundings_section_fom_fixture: SurroundingsSectionFom,
        infrastructure_section_fom_fixture: InfrastructureSectionFom,
        infrastructure_costs_settings_fixture: InfrastructureCostsSettings,
    ):
        # 1. Define test data.
        assert isinstance(surroundings_section_fom_fixture, SurroundingsSectionFom)

        _shp_file = test_data.joinpath("acceptance", "shp", "dike_locations.shp")
        assert _shp_file.is_file()

        _builder = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=local_surroundings_dir_copy_fixture,
            surroundings_section_fom=surroundings_section_fom_fixture,
            infrastructure_section_fom=infrastructure_section_fom_fixture,
            infrastructure_costs=infrastructure_costs_settings_fixture,
            traject_loc_shp_file=_shp_file,
            selected_locations=[
                # For traject 10-1
                "10-1-3-C-1-D-1",
                "10-1-3-C-1-A",
                # For traject 10-2
                "10-1-4-C-1-B",
                "10-1-4-B-1-B-1",
                # For traject 10-3
                "10-1-2-A-1-A",
                "10-1-1-A-1-A",
            ],
        )

        # 2. Run test.
        _surroundings_wrapper_list = _builder.build()

        # 3. Verify expectations (specific for the case present in the test data).
        assert len(_surroundings_wrapper_list) == 2
        for _sw in _surroundings_wrapper_list:
            assert isinstance(_sw, SurroundingsWrapper)

            # Obstacle Surroundings
            assert isinstance(
                _sw.obstacle_surroundings_wrapper, ObstacleSurroundingsWrapper
            )
            assert any(_sw.obstacle_surroundings_wrapper.obstacles.points)

            # Infrastructure Surroundings
            assert isinstance(
                _sw.infrastructure_surroundings_wrapper,
                InfrastructureSurroundingsWrapper,
            )

            def assert_infrastructure_type(
                infra_wrapper: InfrastructureSurroundingsWrapper,
                infrastructure_name: str,
            ):
                return (
                    infrastructure_name in infra_wrapper.infrastructures_collection
                    and any(
                        infra_wrapper.infrastructures_collection[
                            infrastructure_name
                        ].points
                    )
                )

            assert all(
                assert_infrastructure_type(_sw.infrastructure_surroundings_wrapper, _it)
                for _it in _sw.infrastructure_surroundings_wrapper.infrastructures_collection
            )

    @pytest.mark.parametrize(
        "local_surroundings_dir_copy_fixture",
        [_surroundings_test_case_params[0]],
        indirect=True,
    )
    def test_when_build_given_both_sides_with_only_waterside_values_then_merge_properly(
        self,
        local_surroundings_dir_copy_fixture: Path,
        surroundings_section_fom_fixture: SurroundingsSectionFom,
        infrastructure_section_fom_fixture: InfrastructureSectionFom,
        infrastructure_costs_settings_fixture: InfrastructureCostsSettings,
    ):
        # 1. Define test data.
        assert isinstance(surroundings_section_fom_fixture, SurroundingsSectionFom)

        _shp_file = test_data.joinpath("acceptance", "shp", "dike_locations.shp")
        assert _shp_file.is_file()

        _builder = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=local_surroundings_dir_copy_fixture,
            surroundings_section_fom=surroundings_section_fom_fixture,
            infrastructure_section_fom=infrastructure_section_fom_fixture,
            infrastructure_costs=infrastructure_costs_settings_fixture,
            traject_loc_shp_file=_shp_file,
            selected_locations=[
                # For traject 10-1
                "10-1-3-C-1-D-1",
                "10-1-3-C-1-A",
                # For traject 10-2
                "10-1-4-C-1-B",
                "10-1-4-B-1-B-1",
                # For traject 10-3
                "10-1-2-A-1-A",
                "10-1-1-A-1-A",
            ],
        )

        # 2. Run test.
        _surroundings_wrapper_list = _builder.build()

        # 3. Verify expectations
        _point_to_validate = next(
            (
                x
                for x in _surroundings_wrapper_list[0]
                .infrastructure_surroundings_wrapper.infrastructures_collection[
                    "roads_class_2"
                ]
                .points
                if x.traject_order == 14987
            ),
            None,
        )
        assert _point_to_validate is not None
        assert _point_to_validate.polderside_surroundings is None
        assert _point_to_validate.waterside_surroundings is not None

    def test_when_build_given_only_waterside_or_polderside_then_return_wrapper_with_one_infra_side(
        self,
        local_one_side_infra_fixture: tuple[Path, bool],
        surroundings_section_fom_fixture: SurroundingsSectionFom,
        infrastructure_section_fom_fixture: InfrastructureSectionFom,
        infrastructure_costs_settings_fixture: InfrastructureCostsSettings,
    ):
        # 1. Define test data.
        assert isinstance(surroundings_section_fom_fixture, SurroundingsSectionFom)

        _shp_file = test_data.joinpath("acceptance", "shp", "dike_locations.shp")
        assert _shp_file.is_file()

        _builder = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=local_one_side_infra_fixture[0],
            surroundings_section_fom=surroundings_section_fom_fixture,
            infrastructure_section_fom=infrastructure_section_fom_fixture,
            infrastructure_costs=infrastructure_costs_settings_fixture,
            traject_loc_shp_file=_shp_file,
            selected_locations=[
                # For traject 10-1
                "10-1-3-C-1-D-1",
                "10-1-3-C-1-A",
            ],
        )

        _is_polderside = local_one_side_infra_fixture[1]

        # 2. Run test.
        _surroundings_wrapper_list = _builder.build()

        # 3. Verify expectations (specific for the case present in the test data).
        assert len(_surroundings_wrapper_list) == 2

        _first_infra_point = next(
            (
                _point
                for _point in _surroundings_wrapper_list[0]
                .infrastructure_surroundings_wrapper.infrastructures_collection[
                    "roads_class_2"
                ]
                .points
                if bool(_point.polderside_surroundings)
                or bool(_point.waterside_surroundings)
            ),
            None,
        )
        assert _first_infra_point is not None

        assert bool(_first_infra_point.polderside_surroundings) == _is_polderside
        assert bool(_first_infra_point.waterside_surroundings) != _is_polderside

    def test_when_build_given_location_mismatch_then_exception_raised(
        self,
        infrastructure_section_fom_fixture: InfrastructureSectionFom,
    ):
        # 1. Define test data.
        _csv_dir = Path.joinpath(test_data, "acceptance", "surroundings_analysis")
        _surroundings_section_fom = SurroundingsSectionFom(
            construction_distance=None,
            construction_buffer=None,
            allow_waterside_reinforcement=None,
            max_polderside_extension=None,
            max_waterside_extension=None,
            obstacle_types={"bebouwing_mismatch": 5, "spoorwegen": 10, "water": 0},
        )
        _shp_file = test_data.joinpath("acceptance", "shp", "dike_locations.shp")

        _builder = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=_csv_dir,
            surroundings_section_fom=_surroundings_section_fom,
            infrastructure_section_fom=infrastructure_section_fom_fixture,
            traject_loc_shp_file=_shp_file,
            selected_locations=[
                # For traject 10-3
                "10-1-2-A-1-A",
                "10-1-1-A-1-A",
            ],
            infrastructure_costs=InfrastructureCostsSettings(),
        )

        # 2. Execute test and verify exception.
        with pytest.raises(ValueError, match="Location mismatch"):
            _builder.build()

    @pytest.mark.parametrize(
        "local_surroundings_dir_copy_fixture",
        _surroundings_test_case_params,
        indirect=True,
    )
    def test_given_no_matching_obstacle_files_when_build_then_no_wrappers_returned(
        self,
        local_surroundings_dir_copy_fixture: Path,
        infrastructure_section_fom_fixture: InfrastructureSectionFom,
    ):
        # 1. Define test data.
        _surroundings_section_fom = SurroundingsSectionFom(
            construction_distance=50,
            construction_buffer=10,
            allow_waterside_reinforcement=True,
            max_polderside_extension=None,
            max_waterside_extension=None,
            obstacle_types={"non_existing_obstacle_type": 0},
        )

        _shp_file = test_data.joinpath("acceptance", "shp", "dike_locations.shp")
        assert _shp_file.is_file()

        _builder = SurroundingsWrapperCollectionImporter(
            surroundings_database_dir=local_surroundings_dir_copy_fixture,
            surroundings_section_fom=_surroundings_section_fom,
            infrastructure_section_fom=infrastructure_section_fom_fixture,
            traject_loc_shp_file=_shp_file,
            selected_locations=[
                # For traject 10-1
                "10-1-3-C-1-D-1",
                "10-1-3-C-1-A",
                # For traject 10-2
                "10-1-4-C-1-B",
                "10-1-4-B-1-B-1",
                # For traject 10-3
                "10-1-2-A-1-A",
                "10-1-1-A-1-A",
            ],
            infrastructure_costs=InfrastructureCostsSettings(),
        )

        # 2. Run test.
        _surroundings_wrapper_list = _builder.build()

        # 3. Verify expectations
        assert len(_surroundings_wrapper_list) == 0
