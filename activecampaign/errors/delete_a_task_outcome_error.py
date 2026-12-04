from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.task_outccomes404_error_delete_a_task_outcome import TaskOutccomes404ErrorDeleteATaskOutcome

DeleteATaskOutcomeErrorBody: TypeAlias = TaskOutccomes404ErrorDeleteATaskOutcome | RawError


@dataclass(frozen=True, slots=True)
class _DeleteATaskOutcomeError:
    def map(self, status_code: int, content: bytes) -> DeleteATaskOutcomeErrorBody:
        match status_code:
            case 404:
                return decode_json[TaskOutccomes404ErrorDeleteATaskOutcome](content)
            case _:
                return RawError(status_code, content)


delete_a_task_outcome_error_mapper: Final[ErrorMapper[DeleteATaskOutcomeErrorBody]] = _DeleteATaskOutcomeError()
