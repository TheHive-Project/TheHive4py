from typing import Dict

from thehive4py.endpoints._base import EndpointBase
from thehive4py.types.describe import OutputEntityDescription


class DescribeEndpoint(EndpointBase):
    def get(self, model: str) -> OutputEntityDescription:
        """Get the description of a model.

        Args:
            model: The name of the model, e.g. `case` or `alert`.

        Returns:
            The description of the model specified by the name.
        """
        return self._session.make_request("GET", path=f"/api/v1/describe/{model}")

    def get_all(self) -> Dict[str, OutputEntityDescription]:
        """Get the descriptions of all models.

        Returns:
            The descriptions of all models keyed by model name.
        """
        return self._session.make_request("GET", path="/api/v1/describe/_all")
