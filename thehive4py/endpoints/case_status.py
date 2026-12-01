from typing import List, Optional

from thehive4py.endpoints._base import EndpointBase
from thehive4py.errors import TheHiveError
from thehive4py.query import QueryExpr
from thehive4py.query.filters import FilterExpr
from thehive4py.query.page import Paginate
from thehive4py.query.sort import SortExpr
from thehive4py.types.case_status import (
    InputCaseStatus,
    InputUpdateCaseStatus,
    OutputCaseStatus,
)


class CaseStatusEndpoint(EndpointBase):
    def create(self, case_status: InputCaseStatus) -> OutputCaseStatus:
        """Create a custom case status.

        Args:
            case_status: The body of the case status.

        Returns:
            The created case status.
        """
        return self._session.make_request(
            "POST", path="/api/v1/caseStatus", json=case_status
        )

    def get(self, case_status_id: str) -> OutputCaseStatus:
        """Get a case status by id.

        Args:
            case_status_id: The id of the case status.

        Returns:
            The case status specified by the id.
        """
        query: QueryExpr = [
            {
                "_name": "getCaseStatus",
                "idOrName": case_status_id,
            }
        ]
        case_statuses = self._session.make_request(
            "POST",
            path="/api/v1/query",
            params={"name": "caseStatus"},
            json={"query": query},
        )

        if not case_statuses:
            raise TheHiveError("404 - Case Status Not Found")

        return case_statuses[0]

    def update(self, case_status_id: str, fields: InputUpdateCaseStatus) -> None:
        """Update a case status.

        Args:
            case_status_id: The id of the case status.
            fields: The fields of the case status to update.

        Returns:
            N/A
        """
        return self._session.make_request(
            "PATCH",
            path=f"/api/v1/caseStatus/{case_status_id}",
            json=fields,
        )

    def delete(self, case_status_id: str) -> None:
        """Delete a case status.

        Args:
            case_status_id: The id of the case status.

        Returns:
            N/A
        """
        return self._session.make_request(
            "DELETE", path=f"/api/v1/caseStatus/{case_status_id}"
        )

    def find(
        self,
        filters: Optional[FilterExpr] = None,
        sortby: Optional[SortExpr] = None,
        paginate: Optional[Paginate] = None,
    ) -> List[OutputCaseStatus]:
        """Find multiple case statuses.

        Args:
            filters: The filter expressions to apply in the query.
            sortby: The sort expressions to apply in the query.
            paginate: The pagination expression to apply in the query.

        Returns:
            The list of case statuses matched by the query or an empty list.
        """
        query: QueryExpr = [
            {"_name": "listCaseStatus"},
            *self._build_subquery(filters=filters, sortby=sortby, paginate=paginate),
        ]

        return self._session.make_request(
            "POST",
            path="/api/v1/query",
            params={"name": "caseStatuses"},
            json={"query": query},
        )
