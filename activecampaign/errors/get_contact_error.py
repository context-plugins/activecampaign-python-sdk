from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts404_error_model import Contacts404ErrorModel

GetContactErrorBody: TypeAlias = Contacts404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetContactError:
    def map(self, status_code: int, content: bytes) -> GetContactErrorBody:
        match status_code:
            case 404:
                return decode_json[Contacts404ErrorModel](content)
            case _:
                return RawError(status_code, content)


get_contact_error_mapper: Final[ErrorMapper[GetContactErrorBody]] = _GetContactError()
