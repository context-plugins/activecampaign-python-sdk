from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_contacts404_error_model import AccountContacts404ErrorModel

DeleteAnAssociation1ErrorBody: TypeAlias = AccountContacts404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnAssociation1Error:
    def map(self, status_code: int, content: bytes) -> DeleteAnAssociation1ErrorBody:
        match status_code:
            case 404:
                return decode_json[AccountContacts404ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_an_association1_error_mapper: Final[ErrorMapper[DeleteAnAssociation1ErrorBody]] = _DeleteAnAssociation1Error()
