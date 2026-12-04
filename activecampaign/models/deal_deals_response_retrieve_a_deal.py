from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealDealsResponseRetrieveADeal(SdkBaseModel):
    id: Optional[str] = UNSET
    is_disabled: bool = Field(default=True, alias="isDisabled")
    title: Optional[str] = UNSET


class DealDealsResponseRetrieveADealDict(TypedDict):
    id: NotRequired[str]
    is_disabled: NotRequired[bool]
    title: NotRequired[str]
