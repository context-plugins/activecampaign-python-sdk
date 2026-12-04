from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.address_lists404_error_delete_an_addresslist import AddressLists404ErrorDeleteAnAddresslist

DeleteAnAddresslistErrorBody: TypeAlias = AddressLists404ErrorDeleteAnAddresslist | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnAddresslistError:
    def map(self, status_code: int, content: bytes) -> DeleteAnAddresslistErrorBody:
        match status_code:
            case 404:
                return decode_json[AddressLists404ErrorDeleteAnAddresslist](content)
            case _:
                return RawError(status_code, content)


delete_an_addresslist_error_mapper: Final[ErrorMapper[DeleteAnAddresslistErrorBody]] = _DeleteAnAddresslistError()
