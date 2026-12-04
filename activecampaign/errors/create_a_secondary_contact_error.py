from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contact_deals422_error_model import ContactDeals422ErrorModel

CreateASecondaryContactErrorBody: TypeAlias = ContactDeals422ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CreateASecondaryContactError:
    def map(self, status_code: int, content: bytes) -> CreateASecondaryContactErrorBody:
        match status_code:
            case 422:
                return decode_json[ContactDeals422ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_a_secondary_contact_error_mapper: Final[
    ErrorMapper[CreateASecondaryContactErrorBody]
] = _CreateASecondaryContactError()
