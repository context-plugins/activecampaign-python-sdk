from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.accounts422_error_create_an_account_new import Accounts422ErrorCreateAnAccountNew

CreateAnAccountNewErrorBody: TypeAlias = Accounts422ErrorCreateAnAccountNew | RawError


@dataclass(frozen=True, slots=True)
class _CreateAnAccountNewError:
    def map(self, status_code: int, content: bytes) -> CreateAnAccountNewErrorBody:
        match status_code:
            case 422:
                return decode_json[Accounts422ErrorCreateAnAccountNew](content)
            case _:
                return RawError(status_code, content)


create_an_account_new_error_mapper: Final[ErrorMapper[CreateAnAccountNewErrorBody]] = _CreateAnAccountNewError()
