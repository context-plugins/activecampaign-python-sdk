from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_value import FieldWithValue, FieldWithValueDict
from .relationships_record_custom_objects_records_request import (
    RelationshipsRecordCustomObjectsRecordsRequest,
    RelationshipsRecordCustomObjectsRecordsRequestDict,
)


class RecordCustomObjectsRecordsRequest(SdkBaseModel):
    id: Optional[str] = UNSET
    """The Record's id"""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The Record's external id"""

    fields: Optional[list[FieldWithValue]] = UNSET
    relationships: Optional[list[RelationshipsRecordCustomObjectsRecordsRequest]] = UNSET


class RecordCustomObjectsRecordsRequestDict(TypedDict):
    id: NotRequired[str]
    external_id: NotRequired[str]
    fields: NotRequired[list[FieldWithValueDict]]
    relationships: NotRequired[list[RelationshipsRecordCustomObjectsRecordsRequestDict]]
