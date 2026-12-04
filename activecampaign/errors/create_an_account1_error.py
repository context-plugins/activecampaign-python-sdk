from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_contacts422_error_create_an_account1 import AccountContacts422ErrorCreateAnAccount1

CreateAnAccount1ErrorBody: TypeAlias = AccountContacts422ErrorCreateAnAccount1 | RawError


@dataclass(frozen=True, slots=True)
class _CreateAnAccount1Error:
    def map(self, status_code: int, content: bytes) -> CreateAnAccount1ErrorBody:
        match status_code:
            case 422:
                return decode_json[AccountContacts422ErrorCreateAnAccount1](content)
            case _:
                return RawError(status_code, content)


create_an_account1_error_mapper: Final[ErrorMapper[CreateAnAccount1ErrorBody]] = _CreateAnAccount1Error()
