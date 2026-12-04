from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .account_for_snapshot_response import AccountForSnapshotResponse, AccountForSnapshotResponseDict


class ListAccountForSnapshotResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    accounts: list[AccountForSnapshotResponse]
    """List of accounts available for snapshots."""


class ListAccountForSnapshotResponseDict(TypedDict):
    accounts: list[AccountForSnapshotResponseDict]
