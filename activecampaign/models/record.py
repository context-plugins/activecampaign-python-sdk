from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_with_value_with_value_as_number import FieldWithValueWithValueAsNumber, FieldWithValueWithValueAsNumberDict
from .relationships_record import RelationshipsRecord, RelationshipsRecordDict


class Record(SdkBaseModel):
    id: Optional[str] = UNSET
    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    schema_id: Optional[str] = Field(default=UNSET, alias="schemaId")
    fields: Optional[list[FieldWithValueWithValueAsNumber]] = UNSET
    relationships: Optional[RelationshipsRecord] = UNSET
    created_timestamp: Optional[str] = Field(default=UNSET, alias="createdTimestamp")
    updated_timestamp: Optional[str] = Field(default=UNSET, alias="updatedTimestamp")


class RecordDict(TypedDict):
    id: NotRequired[str]
    external_id: NotRequired[str]
    schema_id: NotRequired[str]
    fields: NotRequired[list[FieldWithValueWithValueAsNumberDict]]
    relationships: NotRequired[RelationshipsRecordDict]
    created_timestamp: NotRequired[str]
    updated_timestamp: NotRequired[str]
