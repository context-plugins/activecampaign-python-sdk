from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_lists404_error_retrieve_contact_list_memberships import (
    ContactsContactLists404ErrorRetrieveContactListMemberships,
)

RetrieveContactListMembershipsErrorBody: TypeAlias = (
    ContactsContactLists404ErrorRetrieveContactListMemberships | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveContactListMembershipsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactListMembershipsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactLists404ErrorRetrieveContactListMemberships](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_list_memberships_error_mapper: Final[
    ErrorMapper[RetrieveContactListMembershipsErrorBody]
] = _RetrieveContactListMembershipsError()
