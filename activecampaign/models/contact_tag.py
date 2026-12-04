from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class ContactTag(SdkBaseModel):
    contact: int = 1
    """The id of the Contact"""

    tag: int = 20
    """The id of the tag"""


class ContactTagDict(TypedDict):
    contact: NotRequired[int]
    tag: NotRequired[int]
