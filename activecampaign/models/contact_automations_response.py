from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation_contact_automations_response import (
    ContactAutomationContactAutomationsResponse,
    ContactAutomationContactAutomationsResponseDict,
)
from .contact_contact_automations_response import (
    ContactContactAutomationsResponse,
    ContactContactAutomationsResponseDict,
)


class ContactAutomationsResponse(SdkBaseModel):
    contacts: Optional[list[ContactContactAutomationsResponse]] = UNSET
    contact_automation: Optional[ContactAutomationContactAutomationsResponse] = Field(
        default=UNSET, alias="contactAutomation"
    )


class ContactAutomationsResponseDict(TypedDict):
    contacts: NotRequired[list[ContactContactAutomationsResponseDict]]
    contact_automation: NotRequired[ContactAutomationContactAutomationsResponseDict]
