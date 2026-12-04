from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error import Error, ErrorDict


class SavedResponses422ErrorSavedResponses(SdkBaseModel):
    errors: Optional[list[Error]] = UNSET


class SavedResponses422ErrorSavedResponsesDict(TypedDict):
    errors: NotRequired[list[ErrorDict]]
