from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Options(SdkBaseModel):
    blanks_overwrite: bool = True
    confaction: Optional[str] = UNSET


class OptionsDict(TypedDict):
    blanks_overwrite: NotRequired[bool]
    confaction: NotRequired[str]
