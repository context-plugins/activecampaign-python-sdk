from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FlowStepContactUpdateCustomProperty(SdkBaseModel):
    key: str
    value: str


class FlowStepContactUpdateCustomPropertyDict(TypedDict):
    key: str
    value: str
