from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_records400_error_model import CustomObjectsRecords400ErrorModel

DeleteARecordErrorBody: TypeAlias = CustomObjectsRecords400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteARecordError:
    def map(self, status_code: int, content: bytes) -> DeleteARecordErrorBody:
        match status_code:
            case 400:
                return decode_json[CustomObjectsRecords400ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_record_error_mapper: Final[ErrorMapper[DeleteARecordErrorBody]] = _DeleteARecordError()
