from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.calendars404_error_list_all_calendar_feeds1 import Calendars404ErrorListAllCalendarFeeds1

ListAllCalendarFeeds1ErrorBody: TypeAlias = Calendars404ErrorListAllCalendarFeeds1 | RawError


@dataclass(frozen=True, slots=True)
class _ListAllCalendarFeeds1Error:
    def map(self, status_code: int, content: bytes) -> ListAllCalendarFeeds1ErrorBody:
        match status_code:
            case 404:
                return decode_json[Calendars404ErrorListAllCalendarFeeds1](content)
            case _:
                return RawError(status_code, content)


list_all_calendar_feeds1_error_mapper: Final[
    ErrorMapper[ListAllCalendarFeeds1ErrorBody]
] = _ListAllCalendarFeeds1Error()
