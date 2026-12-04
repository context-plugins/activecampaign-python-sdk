from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Colors(SdkBaseModel):
    primary: Optional[str] = UNSET
    light_background: Optional[str] = Field(default=UNSET, alias="lightBackground")
    dark_background: Optional[str] = Field(default=UNSET, alias="darkBackground")
    accents: Optional[list[Any]] = UNSET


class ColorsDict(TypedDict):
    primary: NotRequired[str]
    light_background: NotRequired[str]
    dark_background: NotRequired[str]
    accents: NotRequired[list[Any]]
