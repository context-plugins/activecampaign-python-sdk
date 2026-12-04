from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionActiondata(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    email: Optional[str] = UNSET
    list_: Optional[str] = Field(default=UNSET, alias="list")


class ActionActiondataDict(TypedDict):
    type_: NotRequired[str]
    email: NotRequired[str]
    list_: NotRequired[str]
