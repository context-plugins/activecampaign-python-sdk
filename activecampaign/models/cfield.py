from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Cfield(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    header: Optional[str] = UNSET
    class_: Optional[str] = Field(default=UNSET, alias="class")
    required_options: Optional[dict[str, Any]] = UNSET


class CfieldDict(TypedDict):
    type_: NotRequired[str]
    header: NotRequired[str]
    class_: NotRequired[str]
    required_options: NotRequired[dict[str, Any]]
