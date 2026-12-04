from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Localevent403ErrorLocalEvents(SdkBaseModel):
    message: Optional[str] = UNSET


class Localevent403ErrorLocalEventsDict(TypedDict):
    message: NotRequired[str]
