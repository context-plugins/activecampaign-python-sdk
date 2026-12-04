from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

MoveDealTasksToAnotherDealTaskTypeErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _MoveDealTasksToAnotherDealTaskTypeError:
    def map(self, status_code: int, content: bytes) -> MoveDealTasksToAnotherDealTaskTypeErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


move_deal_tasks_to_another_deal_task_type_error_mapper: Final[
    ErrorMapper[MoveDealTasksToAnotherDealTaskTypeErrorBody]
] = _MoveDealTasksToAnotherDealTaskTypeError()
