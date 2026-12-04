from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LocalEvent(SdkBaseModel):
    """Data about local event sent by TrackCmp"""

    email: Optional[str] = UNSET
    """Email of the contact"""

    tstamp: Optional[RFC3339DateTime] = UNSET
    """Time the event happened."""

    input: Optional[str] = UNSET
    r"""Example: "{\"event\":\"__pagevisit\",\"url\":\"www.url.com\"}"
    """


class LocalEventDict(TypedDict):
    email: NotRequired[str]
    tstamp: NotRequired[RFC3339DateTime]
    input: NotRequired[str]
