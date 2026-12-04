from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts404_error_model import Contacts404ErrorModel
from ..models.contacts422_error_create_a_new_contact import Contacts422ErrorCreateANewContact

CreateANewContactErrorBody: TypeAlias = Contacts404ErrorModel | Contacts422ErrorCreateANewContact | RawError


@dataclass(frozen=True, slots=True)
class _CreateANewContactError:
    def map(self, status_code: int, content: bytes) -> CreateANewContactErrorBody:
        match status_code:
            case 404:
                return decode_json[Contacts404ErrorModel](content)
            case 422:
                return decode_json[Contacts422ErrorCreateANewContact](content)
            case _:
                return RawError(status_code, content)


create_a_new_contact_error_mapper: Final[ErrorMapper[CreateANewContactErrorBody]] = _CreateANewContactError()
