from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TopAccount(SdkBaseModel):
    id: int
    name: str


class TopAccountDict(TypedDict):
    id: int
    name: str
