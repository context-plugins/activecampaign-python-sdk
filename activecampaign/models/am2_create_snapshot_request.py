from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Am2CreateSnapshotRequest(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    account_id: int
    name: str


class Am2CreateSnapshotRequestDict(TypedDict):
    account_id: int
    name: str
