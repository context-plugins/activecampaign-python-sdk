from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RemoveEventNameOnlyErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _RemoveEventNameOnlyError:
    def map(self, status_code: int, content: bytes) -> RemoveEventNameOnlyErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


remove_event_name_only_error_mapper: Final[ErrorMapper[RemoveEventNameOnlyErrorBody]] = _RemoveEventNameOnlyError()
