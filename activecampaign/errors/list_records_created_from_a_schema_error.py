from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_records400_error_model import CustomObjectsRecords400ErrorModel
from ..models.custom_objects_records404_error_list_records_created_from_a_schema import (
    CustomObjectsRecords404ErrorListRecordsCreatedFromASchema,
)

ListRecordsCreatedFromASchemaErrorBody: TypeAlias = (
    CustomObjectsRecords400ErrorModel | CustomObjectsRecords404ErrorListRecordsCreatedFromASchema | RawError
)


@dataclass(frozen=True, slots=True)
class _ListRecordsCreatedFromASchemaError:
    def map(self, status_code: int, content: bytes) -> ListRecordsCreatedFromASchemaErrorBody:
        match status_code:
            case 400:
                return decode_json[CustomObjectsRecords400ErrorModel](content)
            case 404:
                return decode_json[CustomObjectsRecords404ErrorListRecordsCreatedFromASchema](content)
            case _:
                return RawError(status_code, content)


list_records_created_from_a_schema_error_mapper: Final[
    ErrorMapper[ListRecordsCreatedFromASchemaErrorBody]
] = _ListRecordsCreatedFromASchemaError()
