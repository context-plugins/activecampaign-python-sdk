from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Start(SdkBaseModel):
    id: Optional[str] = UNSET
    series: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")


class StartDict(TypedDict):
    id: NotRequired[str]
    series: NotRequired[str]
    type_: NotRequired[str]
