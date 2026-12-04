from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetaWithoutCurrencies(SdkBaseModel):
    total: Optional[str] = UNSET


class MetaWithoutCurrenciesDict(TypedDict):
    total: NotRequired[str]
