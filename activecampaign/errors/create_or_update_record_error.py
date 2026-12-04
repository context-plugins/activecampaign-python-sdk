from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_records400_error_model import CustomObjectsRecords400ErrorModel
from ..models.custom_objects_records422_error_create_or_update_record import (
    CustomObjectsRecords422ErrorCreateOrUpdateRecord,
)

CreateOrUpdateRecordErrorBody: TypeAlias = (
    CustomObjectsRecords400ErrorModel | CustomObjectsRecords422ErrorCreateOrUpdateRecord | RawError
)


@dataclass(frozen=True, slots=True)
class _CreateOrUpdateRecordError:
    def map(self, status_code: int, content: bytes) -> CreateOrUpdateRecordErrorBody:
        match status_code:
            case 400:
                return decode_json[CustomObjectsRecords400ErrorModel](content)
            case 422:
                return decode_json[CustomObjectsRecords422ErrorCreateOrUpdateRecord](content)
            case _:
                return RawError(status_code, content)


create_or_update_record_error_mapper: Final[ErrorMapper[CreateOrUpdateRecordErrorBody]] = _CreateOrUpdateRecordError()
