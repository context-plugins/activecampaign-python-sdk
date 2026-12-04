from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response_root_do import ErrorResponseRootDo

GetCountHistoryBySegmentIdErrorBody: TypeAlias = ErrorResponseRootDo | RawError


@dataclass(frozen=True, slots=True)
class _GetCountHistoryBySegmentIdError:
    def map(self, status_code: int, content: bytes) -> GetCountHistoryBySegmentIdErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorResponseRootDo](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_count_history_by_segment_id_error_mapper: Final[
    ErrorMapper[GetCountHistoryBySegmentIdErrorBody]
] = _GetCountHistoryBySegmentIdError()
