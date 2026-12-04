from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OptionsForm(SdkBaseModel):
    blanks_overwrite: bool = True
    confaction: Optional[str] = UNSET
    sendoptin: bool = True
    optin_id: int = 0
    optin_created: bool = True
    confform: Optional[str] = UNSET


class OptionsFormDict(TypedDict):
    blanks_overwrite: NotRequired[bool]
    confaction: NotRequired[str]
    sendoptin: NotRequired[bool]
    optin_id: NotRequired[int]
    optin_created: NotRequired[bool]
    confform: NotRequired[str]
