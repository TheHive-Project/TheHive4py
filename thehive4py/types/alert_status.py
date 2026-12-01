from typing import Optional, TypedDict

from typing_extensions import NotRequired


class InputAlertStatus(TypedDict):
    value: str
    stage: str
    order: NotRequired[int]
    description: NotRequired[str]
    colour: NotRequired[str]
    hidden: NotRequired[bool]


class OutputAlertStatus(TypedDict):
    _id: str
    _type: str
    _createdBy: str
    _updatedBy: NotRequired[str]
    _createdAt: int
    _updatedAt: NotRequired[int]
    value: str
    stage: str
    order: NotRequired[int]
    description: NotRequired[str]
    colour: NotRequired[str]
    hidden: bool
    extraData: dict


class InputUpdateAlertStatus(TypedDict, total=False):
    order: Optional[int]
    description: Optional[str]
    colour: Optional[str]
    hidden: bool
