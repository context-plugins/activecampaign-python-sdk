from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot import Snapshot, SnapshotDict


class SnapshotResponse(SdkBaseModel):
    snapshot: Optional[Snapshot] = UNSET


class SnapshotResponseDict(TypedDict):
    snapshot: NotRequired[SnapshotDict]
