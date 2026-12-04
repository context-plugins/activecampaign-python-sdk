from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBroadcastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBroadcastError:
    def map(self, status_code: int, content: bytes) -> DeleteBroadcastErrorBody:
        match status_code:
            case 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_broadcast_error_mapper: Final[ErrorMapper[DeleteBroadcastErrorBody]] = _DeleteBroadcastError()
