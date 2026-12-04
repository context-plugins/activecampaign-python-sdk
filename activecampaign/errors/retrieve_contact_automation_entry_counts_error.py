from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_automation_entry_counts404_error_retrieve_contact_automation_entry_counts import (
    ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts,
)

RetrieveContactAutomationEntryCountsErrorBody: TypeAlias = (
    ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveContactAutomationEntryCountsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactAutomationEntryCountsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsAutomationEntryCounts404ErrorRetrieveContactAutomationEntryCounts](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_automation_entry_counts_error_mapper: Final[
    ErrorMapper[RetrieveContactAutomationEntryCountsErrorBody]
] = _RetrieveContactAutomationEntryCountsError()
