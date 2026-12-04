from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSegmentHistoricErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSegmentHistoricError:
    def map(self, status_code: int, content: bytes) -> GetSegmentHistoricErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_segment_historic_error_mapper: Final[ErrorMapper[GetSegmentHistoricErrorBody]] = _GetSegmentHistoricError()
