from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Forms403ErrorRetrieveForms(SdkBaseModel):
    message: Optional[str] = UNSET


class Forms403ErrorRetrieveFormsDict(TypedDict):
    message: NotRequired[str]
