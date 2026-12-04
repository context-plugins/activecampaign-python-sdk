from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_records_external400_error_delete_a_record_by_external_id import (
    CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId,
)

DeleteARecordByExternalIdErrorBody: TypeAlias = CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId | RawError


@dataclass(frozen=True, slots=True)
class _DeleteARecordByExternalIdError:
    def map(self, status_code: int, content: bytes) -> DeleteARecordByExternalIdErrorBody:
        match status_code:
            case 400:
                return decode_json[CustomObjectsRecordsExternal400ErrorDeleteARecordByExternalId](content)
            case _:
                return RawError(status_code, content)


delete_a_record_by_external_id_error_mapper: Final[
    ErrorMapper[DeleteARecordByExternalIdErrorBody]
] = _DeleteARecordByExternalIdError()
