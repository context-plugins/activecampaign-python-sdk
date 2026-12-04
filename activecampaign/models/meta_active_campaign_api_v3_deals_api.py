from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .currencies import Currencies, CurrenciesDict


class MetaActiveCampaignApiV3DealsApi(SdkBaseModel):
    currencies: Optional[Currencies] = UNSET
    total: int = 0


class MetaActiveCampaignApiV3DealsApiDict(TypedDict):
    currencies: NotRequired[CurrenciesDict]
    total: NotRequired[int]
