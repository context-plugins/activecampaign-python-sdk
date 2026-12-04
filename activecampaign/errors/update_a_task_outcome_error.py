from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.task_outccomes422_error_update_a_task_outcome import TaskOutccomes422ErrorUpdateATaskOutcome

UpdateATaskOutcomeErrorBody: TypeAlias = TaskOutccomes422ErrorUpdateATaskOutcome | RawError


@dataclass(frozen=True, slots=True)
class _UpdateATaskOutcomeError:
    def map(self, status_code: int, content: bytes) -> UpdateATaskOutcomeErrorBody:
        match status_code:
            case 422:
                return decode_json[TaskOutccomes422ErrorUpdateATaskOutcome](content)
            case _:
                return RawError(status_code, content)


update_a_task_outcome_error_mapper: Final[ErrorMapper[UpdateATaskOutcomeErrorBody]] = _UpdateATaskOutcomeError()
