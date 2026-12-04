from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_deals404_error_model import ContactDeals404ErrorModel

RetrieveASecondaryContactErrorBody: TypeAlias = ContactDeals404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveASecondaryContactError:
    def map(self, status_code: int, content: bytes) -> RetrieveASecondaryContactErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactDeals404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_secondary_contact_error_mapper: Final[
    ErrorMapper[RetrieveASecondaryContactErrorBody]
] = _RetrieveASecondaryContactError()
