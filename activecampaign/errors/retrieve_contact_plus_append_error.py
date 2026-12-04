from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.contacts_plus_append404_error_retrieve_contact_plus_append import (
    ContactsPlusAppend404ErrorRetrieveContactPlusAppend,
)

RetrieveContactPlusAppendErrorBody: TypeAlias = ContactsPlusAppend404ErrorRetrieveContactPlusAppend | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveContactPlusAppendError:
    def map(self, status_code: int, content: bytes) -> RetrieveContactPlusAppendErrorBody:
        match status_code:
            case 404:
                return decode_json[ContactsPlusAppend404ErrorRetrieveContactPlusAppend](content)
            case _:
                return RawError(status_code, content)


retrieve_contact_plus_append_error_mapper: Final[
    ErrorMapper[RetrieveContactPlusAppendErrorBody]
] = _RetrieveContactPlusAppendError()
