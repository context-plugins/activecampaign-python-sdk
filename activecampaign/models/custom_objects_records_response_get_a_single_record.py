from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record import Record, RecordDict


class CustomObjectsRecordsResponseGetASingleRecord(SdkBaseModel):
    record: Optional[Record] = UNSET


class CustomObjectsRecordsResponseGetASingleRecordDict(TypedDict):
    record: NotRequired[RecordDict]
