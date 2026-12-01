from typing import List, Optional

from thehive4py.endpoints._base import EndpointBase
from thehive4py.errors import TheHiveError
from thehive4py.query import QueryExpr
from thehive4py.query.filters import FilterExpr
from thehive4py.query.page import Paginate
from thehive4py.query.sort import SortExpr
from thehive4py.types.alert_status import (
    InputAlertStatus,
    InputUpdateAlertStatus,
    OutputAlertStatus,
)


class AlertStatusEndpoint(EndpointBase):
    def create(self, alert_status: InputAlertStatus) -> OutputAlertStatus:
        """Create a custom alert status.


        Args:
            alert_status: The body of the alert status.

        Returns:
            The created alert status.
        """
        return self._session.make_request(
            "POST", path="/api/v1/alertStatus", json=alert_status
        )

    def get(self, alert_status_id_or_value: str) -> OutputAlertStatus:
        """Get an alert status by id or value.

        Args:
            alert_status_id_or_value: The id or the value of the alert status.

        Returns:
            The alert status specified by the id or value.
        """
        query: QueryExpr = [
            {
                "_name": "getAlertStatus",
                "idOrName": alert_status_id_or_value,
            }
        ]
        alert_statuses = self._session.make_request(
            "POST",
            path="/api/v1/query",
            params={"name": "alertStatus"},
            json={"query": query},
        )

        if not alert_statuses:
            raise TheHiveError("404 - Alert Status Not Found")

        return alert_statuses[0]

    def update(
        self, alert_status_id_or_value: str, fields: InputUpdateAlertStatus
    ) -> None:
        """Update an alert status.


        Args:
            alert_status_id_or_value: The id or the value of the alert status.
            fields: The fields of the alert status to update.

        Returns:
            N/A
        """
        return self._session.make_request(
            "PATCH",
            path=f"/api/v1/alertStatus/{alert_status_id_or_value}",
            json=fields,
        )

    def delete(self, alert_status_id: str) -> None:
        """Delete an alert status.

        Predefined statuses and statuses still assigned to alerts cannot be
        deleted, hide them instead with `update(..., {"hidden": True})`.

        Args:
            alert_status_id: The id of the alert status.

        Returns:
            N/A
        """
        return self._session.make_request(
            "DELETE", path=f"/api/v1/alertStatus/{alert_status_id}"
        )

    def find(
        self,
        filters: Optional[FilterExpr] = None,
        sortby: Optional[SortExpr] = None,
        paginate: Optional[Paginate] = None,
    ) -> List[OutputAlertStatus]:
        """Find multiple alert statuses.

        Args:
            filters: The filter expressions to apply in the query.
            sortby: The sort expressions to apply in the query.
            paginate: The pagination expression to apply in the query.

        Returns:
            The list of alert statuses matched by the query or an empty list.
        """
        query: QueryExpr = [
            {"_name": "listAlertStatus"},
            *self._build_subquery(filters=filters, sortby=sortby, paginate=paginate),
        ]

        return self._session.make_request(
            "POST",
            path="/api/v1/query",
            params={"name": "alertStatuses"},
            json={"query": query},
        )
