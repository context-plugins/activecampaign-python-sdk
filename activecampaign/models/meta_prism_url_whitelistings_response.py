from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class MetaPrismUrlWhitelistingsResponse(SdkBaseModel):
    total: int = 0


class MetaPrismUrlWhitelistingsResponseDict(TypedDict):
    total: NotRequired[int]
