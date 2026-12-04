from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_deals404_error_retrieve_contact_deals import ContactsDeals404ErrorRetrieveContactDeals

RetrieveContactDealsErrorBody: TypeAlias = ContactsDeals404ErrorRetrieveContactDeals | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactDealsError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactDealsErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsDeals404ErrorRetrieveContactDeals](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_deals_error_mapper: Final[ErrorMapper[RetrieveContactDealsErrorBody]] = _RetrieveContactDealsError()
