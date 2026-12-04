from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventRequest(SdkBaseModel):
    key: str
    """This value is unique to your ActiveCampaign account and can be found named "Event Key" on "Website" -> "Site
    Tracking" (scroll down to Event tracking) inside your ActiveCampaign account."""

    event: str
    """The name of the event you wish to track. (Max of 32 Characters)"""

    eventdata: Optional[str] = UNSET
    """A value you wish to store for the event."""

    actid: str
    """This value is unique to your ActiveCampaign account and can be found named "actid" on "Website" -> "Site
    Tracking" (scroll down to Event tracking) API."""

    visit: str
    """The json-encoded email address of the contact you wish to track this event for.
    {"email":"visitor@example.com"})"""


class EventRequestDict(TypedDict):
    key: str
    event: str
    eventdata: NotRequired[str]
    actid: str
    visit: str
