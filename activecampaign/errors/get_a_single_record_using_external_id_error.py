from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.records_external400_error_get_a_single_record_using_external_id import (
    RecordsExternal400ErrorGetASingleRecordUsingExternalId,
)

GetASingleRecordUsingExternalIdErrorBody: TypeAlias = RecordsExternal400ErrorGetASingleRecordUsingExternalId | RawError


@dataclass(frozen=True, slots=True)
class _GetASingleRecordUsingExternalIdError:
    def map(self, status_code: int, content: bytes) -> GetASingleRecordUsingExternalIdErrorBody:
        match status_code:
            case 400:
                return decode_json[RecordsExternal400ErrorGetASingleRecordUsingExternalId](content)
            case _:
                return RawError(status_code, content)


get_a_single_record_using_external_id_error_mapper: Final[
    ErrorMapper[GetASingleRecordUsingExternalIdErrorBody]
] = _GetASingleRecordUsingExternalIdError()
