from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteTaskErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteTaskError:
    def map(self, status_code: int, content: bytes) -> DeleteTaskErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_task_error_mapper: Final[ErrorMapper[DeleteTaskErrorBody]] = _DeleteTaskError()
