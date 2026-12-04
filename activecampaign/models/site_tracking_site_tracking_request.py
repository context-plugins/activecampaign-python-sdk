from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SiteTrackingSiteTrackingRequest(SdkBaseModel):
    enabled: bool
    """Whether site tracking should be enabled"""


class SiteTrackingSiteTrackingRequestDict(TypedDict):
    enabled: bool
