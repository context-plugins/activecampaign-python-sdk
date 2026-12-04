from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

TrackEventErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _TrackEventError:
    def map(self, status_code: int, content: bytes) -> TrackEventErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


track_event_error_mapper: Final[ErrorMapper[TrackEventErrorBody]] = _TrackEventError()
