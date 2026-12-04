from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaskOutccomes404ErrorDeleteATaskOutcome(SdkBaseModel):
    message: Optional[str] = UNSET


class TaskOutccomes404ErrorDeleteATaskOutcomeDict(TypedDict):
    message: NotRequired[str]
