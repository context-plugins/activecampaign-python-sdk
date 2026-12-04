from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactAutomationContactAutomationsRequest(SdkBaseModel):
    contact: int
    """Contact ID of the Contact, to be linked to the contactAutomation"""

    automation: int
    """Automation ID of the automation, to be linked to the contactAutomation"""


class ContactAutomationContactAutomationsRequestDict(TypedDict):
    contact: int
    automation: int
