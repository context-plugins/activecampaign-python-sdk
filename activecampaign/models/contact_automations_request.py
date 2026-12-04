from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation_contact_automations_request import (
    ContactAutomationContactAutomationsRequest,
    ContactAutomationContactAutomationsRequestDict,
)


class ContactAutomationsRequest(SdkBaseModel):
    contact_automation: Optional[ContactAutomationContactAutomationsRequest] = Field(
        default=UNSET, alias="contactAutomation"
    )


class ContactAutomationsRequestDict(TypedDict):
    contact_automation: NotRequired[ContactAutomationContactAutomationsRequestDict]
