import pytest

from thehive4py.client import TheHiveApi
from thehive4py.errors import TheHiveError
from thehive4py.query.filters import Eq
from thehive4py.types.case_status import InputUpdateCaseStatus, OutputCaseStatus


class TestCaseStatusEndpoint:
    def test_create_and_get(self, thehive_admin: TheHiveApi):
        created_case_status = thehive_admin.case_status.create(
            case_status={"value": "my-case-status", "stage": "InProgress"}
        )

        assert created_case_status == thehive_admin.case_status.get(
            created_case_status["_id"]
        )

    def test_find(self, thehive_admin: TheHiveApi, test_case_status: OutputCaseStatus):
        found_case_statuses = thehive_admin.case_status.find(
            filters=Eq("value", test_case_status["value"])
        )

        assert found_case_statuses == [test_case_status]

    def test_update(
        self, thehive_admin: TheHiveApi, test_case_status: OutputCaseStatus
    ):
        update_fields: InputUpdateCaseStatus = {
            "order": 42,
            "description": "updated description",
            "hidden": True,
        }
        thehive_admin.case_status.update(
            case_status_id=test_case_status["_id"], fields=update_fields
        )

        updated_case_status = thehive_admin.case_status.get(test_case_status["_id"])
        for key, value in update_fields.items():
            assert updated_case_status.get(key) == value

    def test_update_clears_field_with_null(
        self, thehive_admin: TheHiveApi, test_case_status: OutputCaseStatus
    ):
        thehive_admin.case_status.update(
            case_status_id=test_case_status["_id"],
            fields={"colour": None},
        )

        updated_case_status = thehive_admin.case_status.get(test_case_status["_id"])
        assert "colour" not in updated_case_status
        assert updated_case_status["description"] == test_case_status["description"]

    def test_delete(
        self, thehive_admin: TheHiveApi, test_case_status: OutputCaseStatus
    ):
        thehive_admin.case_status.delete(case_status_id=test_case_status["_id"])

        with pytest.raises(TheHiveError):
            thehive_admin.case_status.get(test_case_status["_id"])
