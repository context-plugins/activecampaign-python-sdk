from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usd import Usd, UsdDict


class Currencies(SdkBaseModel):
    usd: Optional[Usd] = Field(default=UNSET, alias="USD")


class CurrenciesDict(TypedDict):
    usd: NotRequired[UsdDict]
