from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBroadcastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBroadcastError:
    def map(self, status_code: int, content: bytes) -> UpdateBroadcastErrorBody:
        match status_code:
            case 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_broadcast_error_mapper: Final[ErrorMapper[UpdateBroadcastErrorBody]] = _UpdateBroadcastError()
