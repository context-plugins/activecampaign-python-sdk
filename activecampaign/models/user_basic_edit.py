from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserBasicEdit(SdkBaseModel):
    id: int


class UserBasicEditDict(TypedDict):
    id: int
