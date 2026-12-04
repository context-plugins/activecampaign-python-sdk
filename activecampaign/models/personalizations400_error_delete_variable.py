from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Personalizations400ErrorDeleteVariable(SdkBaseModel):
    message: Optional[str] = UNSET


class Personalizations400ErrorDeleteVariableDict(TypedDict):
    message: NotRequired[str]
