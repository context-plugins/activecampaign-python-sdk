from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_custom_objects_records_request import (
    RecordCustomObjectsRecordsRequest,
    RecordCustomObjectsRecordsRequestDict,
)


class CustomObjectsRecordsRequest(SdkBaseModel):
    record: Optional[RecordCustomObjectsRecordsRequest] = UNSET


class CustomObjectsRecordsRequestDict(TypedDict):
    record: NotRequired[RecordCustomObjectsRecordsRequestDict]
