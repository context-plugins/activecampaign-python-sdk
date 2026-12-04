from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_contact_deals404_error_retrieve_contact_deals_list import (
    ContactsContactDeals404ErrorRetrieveContactDealsList,
)

RetrieveContactDealsListErrorBody: TypeAlias = ContactsContactDeals404ErrorRetrieveContactDealsList | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactDealsListError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactDealsListErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsContactDeals404ErrorRetrieveContactDealsList](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_deals_list_error_mapper: Final[
    ErrorMapper[RetrieveContactDealsListErrorBody]
] = _RetrieveContactDealsListError()
