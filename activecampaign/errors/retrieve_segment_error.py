from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RetrieveSegmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RetrieveSegmentError:
    def map(self, status_code: int, content: bytes) -> RetrieveSegmentErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


retrieve_segment_error_mapper: Final[ErrorMapper[RetrieveSegmentErrorBody]] = _RetrieveSegmentError()
