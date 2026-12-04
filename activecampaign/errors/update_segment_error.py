from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateSegmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateSegmentError:
    def map(self, status_code: int, content: bytes) -> UpdateSegmentErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_segment_error_mapper: Final[ErrorMapper[UpdateSegmentErrorBody]] = _UpdateSegmentError()
