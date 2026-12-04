from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response_root_do_segments_match_one_api import ErrorResponseRootDoSegmentsMatchOneApi

SegmentMatchCheckByExternalIdErrorBody: TypeAlias = ErrorResponseRootDoSegmentsMatchOneApi | RawError


@dataclass(frozen=True, slots=True)
class _SegmentMatchCheckByExternalIdError:
    def map(self, status_code: int, content: bytes) -> SegmentMatchCheckByExternalIdErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorResponseRootDoSegmentsMatchOneApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


segment_match_check_by_external_id_error_mapper: Final[
    ErrorMapper[SegmentMatchCheckByExternalIdErrorBody]
] = _SegmentMatchCheckByExternalIdError()
