from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBroadcastsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBroadcastsError:
    def map(self, status_code: int, content: bytes) -> ListBroadcastsErrorBody:
        match status_code:
            case 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_broadcasts_error_mapper: Final[ErrorMapper[ListBroadcastsErrorBody]] = _ListBroadcastsError()
