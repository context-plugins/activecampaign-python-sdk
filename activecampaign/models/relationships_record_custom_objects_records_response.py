from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationshipsRecordCustomObjectsRecordsResponse(SdkBaseModel):
    account: Optional[list[int]] = UNSET


class RelationshipsRecordCustomObjectsRecordsResponseDict(TypedDict):
    account: NotRequired[list[int]]
