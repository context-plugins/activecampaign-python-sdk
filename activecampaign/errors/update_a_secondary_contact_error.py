from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_deals404_error_model import ContactDeals404ErrorModel
from ..models.contact_deals422_error_model import ContactDeals422ErrorModel

UpdateASecondaryContactErrorBody: TypeAlias = ContactDeals404ErrorModel | ContactDeals422ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateASecondaryContactError:
    def map(self, status_code: int, content: bytes) -> UpdateASecondaryContactErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactDeals404ErrorModel](content)
            case 422:
                return decode_json[ContactDeals422ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_secondary_contact_error_mapper: Final[
    ErrorMapper[UpdateASecondaryContactErrorBody]
] = _UpdateASecondaryContactError()
