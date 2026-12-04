from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .am2_snapshot_response import Am2SnapshotResponse, Am2SnapshotResponseDict


class Am2GetSnapshotsResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    snapshots: OptionalNullable[list[Am2SnapshotResponse]] = UNSET
    """List of account snapshots for the reseller."""

    next_cursor: str
    """Next cursor token. Use it as query parameter as ?next_cursor=<cursor>."""


class Am2GetSnapshotsResponseDict(TypedDict):
    snapshots: NotRequired[list[Am2SnapshotResponseDict] | None]
    next_cursor: str
