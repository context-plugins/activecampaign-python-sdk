from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_bounce_logs404_error_retrieve_contact_bounce_logs import (
    ContactsBounceLogs404ErrorRetrieveContactBounceLogs,
)

RetrieveContactBounceLogsErrorBody: TypeAlias = ContactsBounceLogs404ErrorRetrieveContactBounceLogs | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactBounceLogsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactBounceLogsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsBounceLogs404ErrorRetrieveContactBounceLogs](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_bounce_logs_error_mapper: Final[
    ErrorMapper[RetrieveContactBounceLogsErrorBody]
] = _RetrieveContactBounceLogsError()
