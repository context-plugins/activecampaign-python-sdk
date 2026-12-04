from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_automations_response import AutomationAutomationsResponse, AutomationAutomationsResponseDict


class AutomationsResponseGetAutomationsById(SdkBaseModel):
    automation: Optional[list[AutomationAutomationsResponse]] = UNSET


class AutomationsResponseGetAutomationsByIdDict(TypedDict):
    automation: NotRequired[list[AutomationAutomationsResponseDict]]
