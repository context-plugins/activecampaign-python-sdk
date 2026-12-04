from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SiteTrackingDomain(SdkBaseModel):
    name: Optional[str] = UNSET


class SiteTrackingDomainDict(TypedDict):
    name: NotRequired[str]
