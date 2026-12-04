from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_organization404_error_retrieve_contact_organization import (
    ContactsOrganization404ErrorRetrieveContactOrganization,
)

RetrieveContactOrganizationErrorBody: TypeAlias = ContactsOrganization404ErrorRetrieveContactOrganization | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactOrganizationError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactOrganizationErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsOrganization404ErrorRetrieveContactOrganization](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_organization_error_mapper: Final[
    ErrorMapper[RetrieveContactOrganizationErrorBody]
] = _RetrieveContactOrganizationError()
