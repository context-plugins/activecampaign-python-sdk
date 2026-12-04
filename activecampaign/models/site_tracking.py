from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class SiteTracking(SdkBaseModel):
    enabled: bool = True


class SiteTrackingDict(TypedDict):
    enabled: NotRequired[bool]
