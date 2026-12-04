from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .links_deal_stage import LinksDealStage, LinksDealStageDict


class DealStageWithCdateAsString(SdkBaseModel):
    card_region1: Optional[str] = Field(default=UNSET, alias="cardRegion1")
    card_region2: Optional[str] = Field(default=UNSET, alias="cardRegion2")
    card_region3: Optional[str] = Field(default=UNSET, alias="cardRegion3")
    card_region4: Optional[str] = Field(default=UNSET, alias="cardRegion4")
    card_region5: Optional[str] = Field(default=UNSET, alias="cardRegion5")
    cdate: Optional[str] = UNSET
    color: Optional[str] = UNSET
    deal_order: Optional[str] = Field(default=UNSET, alias="dealOrder")
    group: Optional[str] = UNSET
    id: Optional[str] = UNSET
    links: Optional[LinksDealStage] = UNSET
    order: Optional[str] = UNSET
    title: Optional[str] = UNSET
    udate: Optional[str] = UNSET
    width: Optional[str] = UNSET


class DealStageWithCdateAsStringDict(TypedDict):
    card_region1: NotRequired[str]
    card_region2: NotRequired[str]
    card_region3: NotRequired[str]
    card_region4: NotRequired[str]
    card_region5: NotRequired[str]
    cdate: NotRequired[str]
    color: NotRequired[str]
    deal_order: NotRequired[str]
    group: NotRequired[str]
    id: NotRequired[str]
    links: NotRequired[LinksDealStageDict]
    order: NotRequired[str]
    title: NotRequired[str]
    udate: NotRequired[str]
    width: NotRequired[str]
