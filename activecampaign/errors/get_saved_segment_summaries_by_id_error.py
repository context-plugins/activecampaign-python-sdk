from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.segment_summary_root_do import SegmentSummaryRootDo

GetSavedSegmentSummariesByIdErrorBody: TypeAlias = SegmentSummaryRootDo | RawError


@dataclass(frozen=True, slots=True)
class _GetSavedSegmentSummariesByIdError:
    def map(self, status_code: int, content: bytes) -> GetSavedSegmentSummariesByIdErrorBody:
        match status_code:
            case 400:
                return decode_json[SegmentSummaryRootDo](content)
            case 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_saved_segment_summaries_by_id_error_mapper: Final[
    ErrorMapper[GetSavedSegmentSummariesByIdErrorBody]
] = _GetSavedSegmentSummariesByIdError()
