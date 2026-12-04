from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

EnableDisableEventTrackingErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _EnableDisableEventTrackingError:
    def map(self, status_code: int, content: bytes) -> EnableDisableEventTrackingErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


enable_disable_event_tracking_error_mapper: Final[
    ErrorMapper[EnableDisableEventTrackingErrorBody]
] = _EnableDisableEventTrackingError()
