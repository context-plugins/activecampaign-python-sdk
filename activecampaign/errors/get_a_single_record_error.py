from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_records400_error_model import CustomObjectsRecords400ErrorModel

GetASingleRecordErrorBody: TypeAlias = CustomObjectsRecords400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetASingleRecordError:
    def map(self, status_code: int, content: bytes) -> GetASingleRecordErrorBody:
        match status_code:
            case 400:
                return decode_json[CustomObjectsRecords400ErrorModel](content)
            case _:
                return RawError(status_code, content)


get_a_single_record_error_mapper: Final[ErrorMapper[GetASingleRecordErrorBody]] = _GetASingleRecordError()
