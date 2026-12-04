from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.task_outcomes404_error_retrieve_a_task_outcome import TaskOutcomes404ErrorRetrieveATaskOutcome

RetrieveATaskOutcomeErrorBody: TypeAlias = TaskOutcomes404ErrorRetrieveATaskOutcome | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveATaskOutcomeError:
    def map(self, status_code: int, content: bytes) -> RetrieveATaskOutcomeErrorBody:
        match status_code:
            case 404:
                return decode_json[TaskOutcomes404ErrorRetrieveATaskOutcome](content)
            case _:
                return RawError(status_code, content)


retrieve_a_task_outcome_error_mapper: Final[ErrorMapper[RetrieveATaskOutcomeErrorBody]] = _RetrieveATaskOutcomeError()
