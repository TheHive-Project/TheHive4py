import pytest

from thehive4py.client import TheHiveApi
from thehive4py.errors import TheHiveError


class TestDescribeEndpoint:
    def test_get(self, thehive: TheHiveApi):
        case_description = thehive.describe.get("case")

        assert case_description["label"] == "case"
        assert case_description["initialQuery"] == "listCase"
        assert case_description["attributes"]

    def test_get_preserves_numeric_enumeration_values(self, thehive: TheHiveApi):
        case_description = thehive.describe.get("case")
        severity = next(
            attribute
            for attribute in case_description["attributes"]
            if attribute["name"] == "severity"
        )

        assert all(type(value) is int for value in severity["values"])

    def test_get_unknown_model(self, thehive: TheHiveApi):
        with pytest.raises(TheHiveError):
            thehive.describe.get("unknown-model")

    def test_get_all(self, thehive: TheHiveApi):
        all_descriptions = thehive.describe.get_all()

        assert all_descriptions["case"] == thehive.describe.get("case")
