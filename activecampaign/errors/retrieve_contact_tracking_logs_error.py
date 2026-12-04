from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_tracking_logs404_error_retrieve_contact_tracking_logs import (
    ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs,
)

RetrieveContactTrackingLogsErrorBody: TypeAlias = ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactTrackingLogsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactTrackingLogsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsTrackingLogs404ErrorRetrieveContactTrackingLogs](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_tracking_logs_error_mapper: Final[
    ErrorMapper[RetrieveContactTrackingLogsErrorBody]
] = _RetrieveContactTrackingLogsError()
