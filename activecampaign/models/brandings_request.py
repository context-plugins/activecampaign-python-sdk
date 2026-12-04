from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .branding_brandings_request import BrandingBrandingsRequest, BrandingBrandingsRequestDict


class BrandingsRequest(SdkBaseModel):
    branding: Optional[BrandingBrandingsRequest] = UNSET


class BrandingsRequestDict(TypedDict):
    branding: NotRequired[BrandingBrandingsRequestDict]
