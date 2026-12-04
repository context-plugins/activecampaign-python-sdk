from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .patched_contact_edit import PatchedContactEdit, PatchedContactEditDict


class FlowExecutionCreateRequest(SdkBaseModel):
    execute_for: Literal["LIST"] = "LIST"
    """* ``LIST`` - LIST"""

    has_priority: bool = False
    """Specify as True if you want this execution to close any other running flows or conversations."""

    contact_list: list[PatchedContactEdit]


class FlowExecutionCreateRequestDict(TypedDict):
    execute_for: Literal["LIST"]
    has_priority: NotRequired[bool]
    contact_list: list[PatchedContactEditDict]
