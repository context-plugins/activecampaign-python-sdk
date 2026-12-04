from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SegmentRevertToHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SegmentRevertToHistoryError:
    def map(self, status_code: int, content: bytes) -> SegmentRevertToHistoryErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


segment_revert_to_history_error_mapper: Final[
    ErrorMapper[SegmentRevertToHistoryErrorBody]
] = _SegmentRevertToHistoryError()
