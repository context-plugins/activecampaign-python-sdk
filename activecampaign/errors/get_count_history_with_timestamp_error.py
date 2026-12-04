from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response_root_do import ErrorResponseRootDo

GetCountHistoryWithTimestampErrorBody: TypeAlias = ErrorResponseRootDo | RawError


@dataclass(frozen=True, slots=True)
class _GetCountHistoryWithTimestampError:
    def map(self, status_code: int, content: bytes) -> GetCountHistoryWithTimestampErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorResponseRootDo](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_count_history_with_timestamp_error_mapper: Final[
    ErrorMapper[GetCountHistoryWithTimestampErrorBody]
] = _GetCountHistoryWithTimestampError()
