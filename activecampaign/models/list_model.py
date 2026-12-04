from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListModel(SdkBaseModel):
    name: str
    """Name of the list to create"""

    stringid: str
    """URL-safe list name. Example: 'list-name-sample'"""

    sender_url: str
    """The website URL this list is for."""

    sender_reminder: str
    """A reminder for your contacts as to why they are on this list and you are messaging them."""

    send_last_broadcast: bool = False
    """Boolean value indicating whether or not to send the last sent campaign to this list to a new subscriber upon
    subscribing. 1 = yes, 0 = no"""

    carboncopy: Optional[str] = UNSET
    """Comma-separated list of email addresses to send a copy of all mailings to upon send"""

    subscription_notify: Optional[str] = UNSET
    """Comma-separated list of email addresses to notify when a new subscriber joins this list."""

    unsubscription_notify: Optional[str] = UNSET
    """Comma-separated list of email addresses to notify when a subscriber unsubscribes from this list."""

    user: Optional[int] = UNSET
    """User Id of the list owner. A list owner is able to control campaign branding. A property of list.userid also
    exists on this object; both properties map to the same list owner field and are being maintained in the response
    object for backward compatibility. If you post values for both list.user and list.userid, the value of list.user
    will be used."""

    channel: str = "email"
    """Type of channel for the list. Possible values are ``email`` or ``sms``."""


class ListModelDict(TypedDict):
    name: str
    stringid: str
    sender_url: str
    sender_reminder: str
    send_last_broadcast: NotRequired[bool]
    carboncopy: NotRequired[str]
    subscription_notify: NotRequired[str]
    unsubscription_notify: NotRequired[str]
    user: NotRequired[int]
    channel: NotRequired[str]
