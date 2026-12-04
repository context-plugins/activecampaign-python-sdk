from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Scores404ErrorRetrieveAScore(SdkBaseModel):
    message: Optional[str] = UNSET


class Scores404ErrorRetrieveAScoreDict(TypedDict):
    message: NotRequired[str]
