from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealStageDealStagesRequest(SdkBaseModel):
    title: str
    """Deal stage's title"""

    group: str
    """Deal stage's pipeline id"""

    order: Optional[int] = UNSET
    """Order of the deal stage. If more than one deal stage share the same order value, the order of those deal stages
    may not be always the same. If ``dealStage.order`` is not provided, the order is assigned with ``(the highest order
    of deal stages within the same pipeline) + 1``"""

    deal_order: str = Field(default="next-action DESC", alias="dealOrder")
    """Option and direction to be used to sort deals in the deal stage. The option and direction should be delimited by
    a space. Direction can be either "ASC" or "DESC". See `available options
    <#section-deal-stage-parameters-available-values>`__"""

    card_region1: str = Field(default="title", alias="cardRegion1")
    """What to show in upper-left corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region2: str = Field(default="next-action", alias="cardRegion2")
    """What to show in upper-right corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region3: str = Field(default="show-avatar", alias="cardRegion3")
    """Whether to show the avatar in Deal Cards. Can be one of ``show-avatar`` and ``hide-avatar``. If set to
    ``show-avatar``, deal cards will show the avatars. If set to ``hide-avatar``, deal cards will hide the avatars"""

    card_region4: str = Field(default="contact-fullname-orgname", alias="cardRegion4")
    """What to show next to the avatar in Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    card_region5: str = Field(default="value", alias="cardRegion5")
    """What to show in lower-right corner of Deal Cards. See `available values
    <#section-deal-stage-parameters-available-values>`__"""

    color: str = "3f3f3f"
    """Deal Stage's color. 6-character HEX color code without the hashtag. e.g. "434343" to assign the hex color value
    "#434343"
    """

    width: int = 280
    """Deal stage's width in pixels, without ``px`` unit"""


class DealStageDealStagesRequestDict(TypedDict):
    title: str
    group: str
    order: NotRequired[int]
    deal_order: NotRequired[str]
    card_region1: NotRequired[str]
    card_region2: NotRequired[str]
    card_region3: NotRequired[str]
    card_region4: NotRequired[str]
    card_region5: NotRequired[str]
    color: NotRequired[str]
    width: NotRequired[int]
