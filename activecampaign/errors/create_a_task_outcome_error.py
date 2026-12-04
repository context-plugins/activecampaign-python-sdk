from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.task_outcomes422_error_create_a_task_outcome import TaskOutcomes422ErrorCreateATaskOutcome

CreateATaskOutcomeErrorBody: TypeAlias = TaskOutcomes422ErrorCreateATaskOutcome | RawError


@dataclass(frozen=True, slots=True)
class _CreateATaskOutcomeError:
    def map(self, status_code: int, content: bytes) -> CreateATaskOutcomeErrorBody:
        match status_code:
            case 422:
                return decode_json[TaskOutcomes422ErrorCreateATaskOutcome](content)
            case _:
                return RawError(status_code, content)


create_a_task_outcome_error_mapper: Final[ErrorMapper[CreateATaskOutcomeErrorBody]] = _CreateATaskOutcomeError()
