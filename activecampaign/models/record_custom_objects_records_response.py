from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_value_with_value_as_number import FieldWithValueWithValueAsNumber, FieldWithValueWithValueAsNumberDict
from .relationships_record_custom_objects_records_response import (
    RelationshipsRecordCustomObjectsRecordsResponse,
    RelationshipsRecordCustomObjectsRecordsResponseDict,
)


class RecordCustomObjectsRecordsResponse(SdkBaseModel):
    id: Optional[str] = UNSET
    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    schema_id: Optional[str] = Field(default=UNSET, alias="schemaId")
    fields: Optional[list[FieldWithValueWithValueAsNumber]] = UNSET
    relationships: Optional[RelationshipsRecordCustomObjectsRecordsResponse] = UNSET


class RecordCustomObjectsRecordsResponseDict(TypedDict):
    id: NotRequired[str]
    external_id: NotRequired[str]
    schema_id: NotRequired[str]
    fields: NotRequired[list[FieldWithValueWithValueAsNumberDict]]
    relationships: NotRequired[RelationshipsRecordCustomObjectsRecordsResponseDict]
