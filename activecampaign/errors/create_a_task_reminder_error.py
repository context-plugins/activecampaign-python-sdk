from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateATaskReminderErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateATaskReminderError:
    def map(self, status_code: int, content: bytes) -> CreateATaskReminderErrorBody:
        match status_code:
            case 422:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_a_task_reminder_error_mapper: Final[ErrorMapper[CreateATaskReminderErrorBody]] = _CreateATaskReminderError()
