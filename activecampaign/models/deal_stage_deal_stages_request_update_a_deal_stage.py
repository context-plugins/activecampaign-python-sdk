from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealStageDealStagesRequestUpdateADealStage(SdkBaseModel):
    title: Optional[str] = UNSET
    """Deal stage's title"""

    group: Optional[str] = UNSET
    """Deal stage's pipeline id"""

    order: Optional[int] = UNSET
    """Order of the deal stage. If more than one deal stage share the same order value, the order of those deal stages
    may not be always the same"""

    deal_order: Optional[str] = Field(default=UNSET, alias="dealOrder")
    """Option and direction to be used to sort deals in the deal stage. The option and direction should be delimited by
    a space. Direction can be either "ASC" or "DESC". See `available options
    <#section-deal-stage-parameters-available-values>`__"""

    card_region1: Optional[str] = Field(default=UNSET, alias="cardRegion1")
    """What to show in upper-left corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region2: Optional[str] = Field(default=UNSET, alias="cardRegion2")
    """What to show in upper-right corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region3: Optional[str] = Field(default=UNSET, alias="cardRegion3")
    """Whether to show the avatar in Deal Cards. Can be one of ``show-avatar`` and ``hide-avatar``. If set to
    ``show-avatar``, deal cards will show the avatars. If set to ``hide-avatar``, deal cards will hide the avatars"""

    card_region4: Optional[str] = Field(default=UNSET, alias="cardRegion4")
    """What to show next to the avatar in Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region5: Optional[str] = Field(default=UNSET, alias="cardRegion5")
    """What to show in lower-right corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    color: Optional[str] = UNSET
    """Deal Stage's color. 6-character HEX color code without the hashtag. e.g. "434343" to assign the hex color value
    "#434343"
    """

    width: Optional[int] = UNSET
    """Deal stage's width in pixels, without ``px`` unit"""


class DealStageDealStagesRequestUpdateADealStageDict(TypedDict):
    title: NotRequired[str]
    group: NotRequired[str]
    order: NotRequired[int]
    deal_order: NotRequired[str]
    card_region1: NotRequired[str]
    card_region2: NotRequired[str]
    card_region3: NotRequired[str]
    card_region4: NotRequired[str]
    card_region5: NotRequired[str]
    color: NotRequired[str]
    width: NotRequired[int]
