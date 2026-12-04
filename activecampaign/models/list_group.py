from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListGroup(SdkBaseModel):
    listid: int
    """ID of the list"""

    groupid: int
    """ID of the group that list should be associated with"""


class ListGroupDict(TypedDict):
    listid: int
    groupid: int
