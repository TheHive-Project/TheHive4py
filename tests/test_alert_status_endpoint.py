import pytest

from thehive4py.client import TheHiveApi
from thehive4py.errors import TheHiveError
from thehive4py.query.filters import Eq
from thehive4py.types.alert_status import InputUpdateAlertStatus, OutputAlertStatus


class TestAlertStatusEndpoint:
    def test_create_and_get(self, thehive_admin: TheHiveApi):
        created_alert_status = thehive_admin.alert_status.create(
            alert_status={"value": "my-alert-status", "stage": "InProgress"}
        )

        assert created_alert_status == thehive_admin.alert_status.get(
            created_alert_status["_id"]
        )
        assert created_alert_status == thehive_admin.alert_status.get(
            created_alert_status["value"]
        )

    def test_find(
        self, thehive_admin: TheHiveApi, test_alert_status: OutputAlertStatus
    ):
        found_alert_statuses = thehive_admin.alert_status.find(
            filters=Eq("value", test_alert_status["value"])
        )

        assert found_alert_statuses == [test_alert_status]

    def test_update(
        self, thehive_admin: TheHiveApi, test_alert_status: OutputAlertStatus
    ):
        update_fields: InputUpdateAlertStatus = {
            "order": 42,
            "description": "updated description",
            "hidden": True,
        }
        thehive_admin.alert_status.update(
            alert_status_id_or_value=test_alert_status["value"], fields=update_fields
        )

        updated_alert_status = thehive_admin.alert_status.get(test_alert_status["_id"])
        for key, value in update_fields.items():
            assert updated_alert_status.get(key) == value

    def test_update_clears_field_with_null(
        self, thehive_admin: TheHiveApi, test_alert_status: OutputAlertStatus
    ):
        thehive_admin.alert_status.update(
            alert_status_id_or_value=test_alert_status["_id"],
            fields={"colour": None},
        )

        updated_alert_status = thehive_admin.alert_status.get(test_alert_status["_id"])
        assert "colour" not in updated_alert_status
        assert updated_alert_status["description"] == test_alert_status["description"]

    def test_delete(
        self, thehive_admin: TheHiveApi, test_alert_status: OutputAlertStatus
    ):
        thehive_admin.alert_status.delete(alert_status_id=test_alert_status["_id"])

        with pytest.raises(TheHiveError):
            thehive_admin.alert_status.get(test_alert_status["_id"])
