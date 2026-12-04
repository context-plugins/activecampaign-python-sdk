from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListAllTasksErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListAllTasksError:
    def map(self, status_code: int, content: bytes) -> ListAllTasksErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_all_tasks_error_mapper: Final[ErrorMapper[ListAllTasksErrorBody]] = _ListAllTasksError()
