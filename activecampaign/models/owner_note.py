from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OwnerNote(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    id: int = 0


class OwnerNoteDict(TypedDict):
    type_: NotRequired[str]
    id: NotRequired[int]
