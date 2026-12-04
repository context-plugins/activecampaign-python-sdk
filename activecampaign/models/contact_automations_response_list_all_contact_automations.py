from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation_contact_automations_response_list_all_contact_automations import (
    ContactAutomationContactAutomationsResponseListAllContactAutomations,
    ContactAutomationContactAutomationsResponseListAllContactAutomationsDict,
)
from .meta_contact_automations_response import MetaContactAutomationsResponse, MetaContactAutomationsResponseDict


class ContactAutomationsResponseListAllContactAutomations(SdkBaseModel):
    contact_automations: Optional[list[ContactAutomationContactAutomationsResponseListAllContactAutomations]] = Field(
        default=UNSET, alias="contactAutomations"
    )
    meta: Optional[MetaContactAutomationsResponse] = UNSET


class ContactAutomationsResponseListAllContactAutomationsDict(TypedDict):
    contact_automations: NotRequired[list[ContactAutomationContactAutomationsResponseListAllContactAutomationsDict]]
    meta: NotRequired[MetaContactAutomationsResponseDict]
