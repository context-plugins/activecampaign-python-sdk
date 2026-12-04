from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts404_error_model import Contacts404ErrorModel

UpdateAContactNewErrorBody: TypeAlias = Contacts404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAContactNewError:
    def map(self, status_code: int, content: bytes) -> UpdateAContactNewErrorBody:
        match status_code:
            case 404:
                return decode_json[Contacts404ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_contact_new_error_mapper: Final[ErrorMapper[UpdateAContactNewErrorBody]] = _UpdateAContactNewError()
