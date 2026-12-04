from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.address_groups404_error_delete_an_addressgroup import AddressGroups404ErrorDeleteAnAddressgroup

DeleteAnAddressgroupErrorBody: TypeAlias = AddressGroups404ErrorDeleteAnAddressgroup | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnAddressgroupError:
    def map(self, status_code: int, content: bytes) -> DeleteAnAddressgroupErrorBody:
        match status_code:
            case 404:
                return decode_json[AddressGroups404ErrorDeleteAnAddressgroup](content)
            case _:
                return RawError(status_code, content)


delete_an_addressgroup_error_mapper: Final[ErrorMapper[DeleteAnAddressgroupErrorBody]] = _DeleteAnAddressgroupError()
