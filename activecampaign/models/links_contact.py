from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksContact(SdkBaseModel):
    bounce_logs: Optional[str] = Field(default=UNSET, alias="bounceLogs")
    contact_automations: Optional[str] = Field(default=UNSET, alias="contactAutomations")
    contact_data: Optional[str] = Field(default=UNSET, alias="contactData")
    contact_goals: Optional[str] = Field(default=UNSET, alias="contactGoals")
    contact_lists: Optional[str] = Field(default=UNSET, alias="contactLists")
    contact_logs: Optional[str] = Field(default=UNSET, alias="contactLogs")
    contact_tags: Optional[str] = Field(default=UNSET, alias="contactTags")
    contact_deals: Optional[str] = Field(default=UNSET, alias="contactDeals")
    deals: Optional[str] = UNSET
    field_values: Optional[str] = Field(default=UNSET, alias="fieldValues")
    geo_ips: Optional[str] = Field(default=UNSET, alias="geoIps")
    notes: Optional[str] = UNSET
    organization: Optional[str] = UNSET
    plus_append: Optional[str] = Field(default=UNSET, alias="plusAppend")
    tracking_logs: Optional[str] = Field(default=UNSET, alias="trackingLogs")
    score_values: Optional[str] = Field(default=UNSET, alias="scoreValues")
    account_contacts: Optional[str] = Field(default=UNSET, alias="accountContacts")
    automation_entry_counts: Optional[str] = Field(default=UNSET, alias="automationEntryCounts")


class LinksContactDict(TypedDict):
    bounce_logs: NotRequired[str]
    contact_automations: NotRequired[str]
    contact_data: NotRequired[str]
    contact_goals: NotRequired[str]
    contact_lists: NotRequired[str]
    contact_logs: NotRequired[str]
    contact_tags: NotRequired[str]
    contact_deals: NotRequired[str]
    deals: NotRequired[str]
    field_values: NotRequired[str]
    geo_ips: NotRequired[str]
    notes: NotRequired[str]
    organization: NotRequired[str]
    plus_append: NotRequired[str]
    tracking_logs: NotRequired[str]
    score_values: NotRequired[str]
    account_contacts: NotRequired[str]
    automation_entry_counts: NotRequired[str]
