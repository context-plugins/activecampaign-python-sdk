from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.unions.tasktype_outcome_rels_response_update_a_task_outcome1_one_of import (
    TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf,
)

UpdateATaskOutcome1ErrorBody: TypeAlias = (
    dict[str, Any] | TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateATaskOutcome1Error:
    def map(self, status_code: int, content: bytes) -> UpdateATaskOutcome1ErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 422:
                return decode_json[TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf](content)
            case _:
                return RawError(status_code, content)


update_a_task_outcome1_error_mapper: Final[ErrorMapper[UpdateATaskOutcome1ErrorBody]] = _UpdateATaskOutcome1Error()
