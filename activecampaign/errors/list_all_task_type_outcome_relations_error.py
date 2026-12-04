from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListAllTaskTypeOutcomeRelationsErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListAllTaskTypeOutcomeRelationsError:
    def map(self, status_code: int, content: bytes) -> ListAllTaskTypeOutcomeRelationsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_all_task_type_outcome_relations_error_mapper: Final[
    ErrorMapper[ListAllTaskTypeOutcomeRelationsErrorBody]
] = _ListAllTaskTypeOutcomeRelationsError()
