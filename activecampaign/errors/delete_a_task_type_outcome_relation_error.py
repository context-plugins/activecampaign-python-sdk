from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tasktype_outcome_rels404_error_model import TasktypeOutcomeRels404ErrorModel

DeleteATaskTypeOutcomeRelationErrorBody: TypeAlias = TasktypeOutcomeRels404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteATaskTypeOutcomeRelationError:
    def map(self, status_code: int, content: bytes) -> DeleteATaskTypeOutcomeRelationErrorBody:
        match status_code:
            case 404:
                return decode_json[TasktypeOutcomeRels404ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_task_type_outcome_relation_error_mapper: Final[
    ErrorMapper[DeleteATaskTypeOutcomeRelationErrorBody]
] = _DeleteATaskTypeOutcomeRelationError()
