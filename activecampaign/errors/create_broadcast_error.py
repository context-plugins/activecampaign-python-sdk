from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBroadcastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBroadcastError:
    def map(self, status_code: int, content: bytes) -> CreateBroadcastErrorBody:
        match status_code:
            case 400 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_broadcast_error_mapper: Final[ErrorMapper[CreateBroadcastErrorBody]] = _CreateBroadcastError()
