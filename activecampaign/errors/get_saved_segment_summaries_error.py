from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.segment_summary_root_do import SegmentSummaryRootDo

GetSavedSegmentSummariesErrorBody: TypeAlias = SegmentSummaryRootDo | RawError


@dataclass(frozen=True, slots=True)
class _GetSavedSegmentSummariesError:
    def map(self, status_code: int, content: bytes) -> GetSavedSegmentSummariesErrorBody:
        match status_code:
            case 400:
                return decode_json[SegmentSummaryRootDo](content)
            case 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_saved_segment_summaries_error_mapper: Final[
    ErrorMapper[GetSavedSegmentSummariesErrorBody]
] = _GetSavedSegmentSummariesError()
