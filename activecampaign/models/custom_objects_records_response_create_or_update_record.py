from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_custom_objects_records_response import (
    RecordCustomObjectsRecordsResponse,
    RecordCustomObjectsRecordsResponseDict,
)


class CustomObjectsRecordsResponseCreateOrUpdateRecord(SdkBaseModel):
    record: Optional[RecordCustomObjectsRecordsResponse] = UNSET


class CustomObjectsRecordsResponseCreateOrUpdateRecordDict(TypedDict):
    record: NotRequired[RecordCustomObjectsRecordsResponseDict]
