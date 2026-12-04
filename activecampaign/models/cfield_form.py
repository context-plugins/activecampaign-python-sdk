from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CfieldForm(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    header: Optional[str] = UNSET
    class_: Optional[str] = Field(default=UNSET, alias="class")


class CfieldFormDict(TypedDict):
    type_: NotRequired[str]
    header: NotRequired[str]
    class_: NotRequired[str]
