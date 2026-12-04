from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksWithDealActivities(SdkBaseModel):
    deal_activities: Optional[str] = Field(default=UNSET, alias="dealActivities")
    contact: Optional[str] = UNSET
    contact_deals: Optional[str] = Field(default=UNSET, alias="contactDeals")
    group: Optional[str] = UNSET
    next_task: Optional[str] = Field(default=UNSET, alias="nextTask")
    notes: Optional[str] = UNSET
    account: Optional[str] = UNSET
    customer_account: Optional[str] = Field(default=UNSET, alias="customerAccount")
    organization: Optional[str] = UNSET
    owner: Optional[str] = UNSET
    score_values: Optional[str] = Field(default=UNSET, alias="scoreValues")
    stage: Optional[str] = UNSET
    tasks: Optional[str] = UNSET
    deal_custom_field_data: Optional[str] = Field(default=UNSET, alias="dealCustomFieldData")


class LinksWithDealActivitiesDict(TypedDict):
    deal_activities: NotRequired[str]
    contact: NotRequired[str]
    contact_deals: NotRequired[str]
    group: NotRequired[str]
    next_task: NotRequired[str]
    notes: NotRequired[str]
    account: NotRequired[str]
    customer_account: NotRequired[str]
    organization: NotRequired[str]
    owner: NotRequired[str]
    score_values: NotRequired[str]
    stage: NotRequired[str]
    tasks: NotRequired[str]
    deal_custom_field_data: NotRequired[str]
