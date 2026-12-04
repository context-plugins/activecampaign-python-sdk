from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_logs404_error_retrieve_contact_logs import ContactsContactLogs404ErrorRetrieveContactLogs

RetrieveContactLogsErrorBody: TypeAlias = ContactsContactLogs404ErrorRetrieveContactLogs | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactLogsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactLogsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactLogs404ErrorRetrieveContactLogs](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_logs_error_mapper: Final[ErrorMapper[RetrieveContactLogsErrorBody]] = _RetrieveContactLogsError()
