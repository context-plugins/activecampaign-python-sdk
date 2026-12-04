from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation_contact_automations_response_retrieve_a_contactautomation import (
    ContactAutomationContactAutomationsResponseRetrieveAContactautomation,
    ContactAutomationContactAutomationsResponseRetrieveAContactautomationDict,
)


class ContactAutomationsResponseRetrieveAContactautomation(SdkBaseModel):
    contact_automation: Optional[ContactAutomationContactAutomationsResponseRetrieveAContactautomation] = Field(
        default=UNSET, alias="contactAutomation"
    )


class ContactAutomationsResponseRetrieveAContactautomationDict(TypedDict):
    contact_automation: NotRequired[ContactAutomationContactAutomationsResponseRetrieveAContactautomationDict]
