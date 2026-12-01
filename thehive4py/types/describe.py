from typing import List, Literal, TypedDict, Union

from typing_extensions import NotRequired

PropertyType = Literal[
    "boolean",
    "date",
    "enumeration",
    "float",
    "integer",
    "string",
    "url",
    "user",
]
Cardinality = Literal["single", "option", "list", "set"]
BasicIndexType = Literal["standard", "none", "fulltext", "fulltextOnly"]


class OutputPropertyDescription(TypedDict):
    name: str
    type: PropertyType
    cardinality: Cardinality
    aggregable: bool
    indexType: BasicIndexType
    values: NotRequired[Union[List[int], List[str]]]
    labels: NotRequired[List[str]]


class OutputEntityDescription(TypedDict):
    label: str
    path: str
    initialQuery: str
    attributes: List[OutputPropertyDescription]
