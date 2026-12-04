from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.root_error_do import RootErrorDo

CreateSegmentErrorBody: TypeAlias = RootErrorDo | RawError


@dataclass(frozen=True, slots=True)
class _CreateSegmentError:
    def map(self, status_code: int, content: bytes) -> CreateSegmentErrorBody:
        match status_code:
            case 400:
                return decode_json[RootErrorDo](content)
            case 401 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_segment_error_mapper: Final[ErrorMapper[CreateSegmentErrorBody]] = _CreateSegmentError()
