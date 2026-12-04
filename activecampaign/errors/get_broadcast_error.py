from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBroadcastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBroadcastError:
    def map(self, status_code: int, content: bytes) -> GetBroadcastErrorBody:
        match status_code:
            case 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_broadcast_error_mapper: Final[ErrorMapper[GetBroadcastErrorBody]] = _GetBroadcastError()
