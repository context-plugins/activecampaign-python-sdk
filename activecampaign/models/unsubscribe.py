from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Unsubscribe(SdkBaseModel):
    listid: Optional[str] = UNSET
    """The ID of the list to subscribe the contact to or unsubscribe the contact from. Lists must be referenced by the
    ID that ActiveCampaign assigns to them. You can find the list ID by clicking the list in your ActiveCampaign account
    then viewing the URL bar. It will look something like this: /app/contacts/?listid=19&status=1 You can also retrieve
    the ID number for a list by using the "Retrieve all lists" API call."""


class UnsubscribeDict(TypedDict):
    listid: NotRequired[str]
