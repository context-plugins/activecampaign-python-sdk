from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .data import Data, DataDict


class PrismUrlWhitelistingsRequest(SdkBaseModel):
    data: Data


class PrismUrlWhitelistingsRequestDict(TypedDict):
    data: DataDict
