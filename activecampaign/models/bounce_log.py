from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_bounce_log import LinksBounceLog, LinksBounceLogDict


class BounceLog(SdkBaseModel):
    tstamp: Optional[str] = UNSET
    bounceid: Optional[str] = UNSET
    subscriberid: Optional[str] = UNSET
    campaignid: Optional[str] = UNSET
    messageid: Optional[str] = UNSET
    codeid: Optional[str] = UNSET
    email: Optional[str] = UNSET
    error: Optional[str] = UNSET
    source: Optional[str] = UNSET
    created_timestamp: Optional[str] = UNSET
    updated_timestamp: Optional[str] = UNSET
    created_by: Optional[Any] = UNSET
    updated_by: Optional[Any] = UNSET
    links: Optional[LinksBounceLog] = UNSET
    id: Optional[str] = UNSET
    bounce: Optional[str] = UNSET
    contact: Optional[str] = UNSET
    campaign: Optional[str] = UNSET
    message: Optional[str] = UNSET
    code: Optional[str] = UNSET


class BounceLogDict(TypedDict):
    tstamp: NotRequired[str]
    bounceid: NotRequired[str]
    subscriberid: NotRequired[str]
    campaignid: NotRequired[str]
    messageid: NotRequired[str]
    codeid: NotRequired[str]
    email: NotRequired[str]
    error: NotRequired[str]
    source: NotRequired[str]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
    created_by: NotRequired[Any]
    updated_by: NotRequired[Any]
    links: NotRequired[LinksBounceLogDict]
    id: NotRequired[str]
    bounce: NotRequired[str]
    contact: NotRequired[str]
    campaign: NotRequired[str]
    message: NotRequired[str]
    code: NotRequired[str]
