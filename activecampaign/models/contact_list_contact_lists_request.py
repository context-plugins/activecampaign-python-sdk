from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class ContactListContactListsRequest(SdkBaseModel):
    list_: str = Field(alias="list")
    """ID of the list to subscribe the contact to"""

    contact: str
    """ID of the contact to subscribe to the list"""

    status: str
    """Set to "1" to subscribe the contact to the list. Set to "2" to unsubscribe the contact from the list. WARNING: If
    you change a status from unsubscribed to active, you can re-subscribe a contact to a list from which they had
    manually unsubscribed."""

    sourceid: int = 0
    """Set to "4" when re-subscribing a contact to a list"""


class ContactListContactListsRequestDict(TypedDict):
    list_: str
    contact: str
    status: str
    sourceid: NotRequired[int]
