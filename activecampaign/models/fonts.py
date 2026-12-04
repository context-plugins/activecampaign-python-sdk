from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Fonts(SdkBaseModel):
    title_font: Optional[str] = Field(default=UNSET, alias="titleFont")
    title_weight: Optional[str] = Field(default=UNSET, alias="titleWeight")
    body_font: Optional[str] = Field(default=UNSET, alias="bodyFont")
    body_weight: Optional[str] = Field(default=UNSET, alias="bodyWeight")


class FontsDict(TypedDict):
    title_font: NotRequired[str]
    title_weight: NotRequired[str]
    body_font: NotRequired[str]
    body_weight: NotRequired[str]
