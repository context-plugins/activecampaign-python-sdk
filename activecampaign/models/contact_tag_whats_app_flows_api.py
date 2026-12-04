from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ContactTagWhatsAppFlowsApi(SdkBaseModel):
    id: int
    name: str


class ContactTagWhatsAppFlowsApiDict(TypedDict):
    id: int
    name: str
