from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.localevent403_error_local_events import Localevent403ErrorLocalEvents

LocalEventsErrorBody: TypeAlias = Localevent403ErrorLocalEvents | RawError


@dataclass(frozen=True, slots=True)
class _LocalEventsError:
    def map(self, status_code: int, content: bytes) -> LocalEventsErrorBody:
        match status_code:
            case 403:
                return decode_json[Localevent403ErrorLocalEvents](content)
            case _:
                return RawError(status_code, content)


local_events_error_mapper: Final[ErrorMapper[LocalEventsErrorBody]] = _LocalEventsError()
