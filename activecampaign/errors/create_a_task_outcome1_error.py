from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tasktype_outcome_rels422_error_create_a_task_outcome1 import (
    TasktypeOutcomeRels422ErrorCreateATaskOutcome1,
)

CreateATaskOutcome1ErrorBody: TypeAlias = dict[str, Any] | TasktypeOutcomeRels422ErrorCreateATaskOutcome1 | RawError


@dataclass(frozen=True, slots=True)
class _CreateATaskOutcome1Error:
    def map(self, status_code: int, content: bytes) -> CreateATaskOutcome1ErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 422:
                return decode_json[TasktypeOutcomeRels422ErrorCreateATaskOutcome1](content)
            case _:
                return RawError(status_code, content)


create_a_task_outcome1_error_mapper: Final[ErrorMapper[CreateATaskOutcome1ErrorBody]] = _CreateATaskOutcome1Error()
