from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_automation_contacts_contact_automations_response import (
    ContactAutomationContactsContactAutomationsResponse,
    ContactAutomationContactsContactAutomationsResponseDict,
)


class ContactsContactAutomationsResponse(SdkBaseModel):
    contact_automations: Optional[list[ContactAutomationContactsContactAutomationsResponse]] = Field(
        default=UNSET, alias="contactAutomations"
    )


class ContactsContactAutomationsResponseDict(TypedDict):
    contact_automations: NotRequired[list[ContactAutomationContactsContactAutomationsResponseDict]]
