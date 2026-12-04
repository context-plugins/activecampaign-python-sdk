from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict


class Actiondata(SdkBaseModel):
    actions: Optional[list[Action]] = UNSET


class ActiondataDict(TypedDict):
    actions: NotRequired[list[ActionDict]]
