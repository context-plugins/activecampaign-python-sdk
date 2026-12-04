from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_actiondata import ActionActiondata, ActionActiondataDict


class ActiondataForm(SdkBaseModel):
    actions: Optional[list[ActionActiondata]] = UNSET


class ActiondataFormDict(TypedDict):
    actions: NotRequired[list[ActionActiondataDict]]
