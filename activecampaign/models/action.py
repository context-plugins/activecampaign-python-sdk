from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Action(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    email: Optional[str] = UNSET
    fromname: Optional[str] = UNSET
    fromemail: Optional[str] = UNSET
    subject: Optional[str] = UNSET


class ActionDict(TypedDict):
    type_: NotRequired[str]
    email: NotRequired[str]
    fromname: NotRequired[str]
    fromemail: NotRequired[str]
    subject: NotRequired[str]
