from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branding import Branding, BrandingDict


class BrandingsResponse(SdkBaseModel):
    branding: Optional[Branding] = UNSET


class BrandingsResponseDict(TypedDict):
    branding: NotRequired[BrandingDict]
