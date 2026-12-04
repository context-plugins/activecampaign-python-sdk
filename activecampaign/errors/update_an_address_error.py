from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.addresses404_error_model import Addresses404ErrorModel

UpdateAnAddressErrorBody: TypeAlias = Addresses404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAnAddressError:
    def map(self, status_code: int, content: bytes) -> UpdateAnAddressErrorBody:
        match status_code:
            case 404:
                return decode_json[Addresses404ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_an_address_error_mapper: Final[ErrorMapper[UpdateAnAddressErrorBody]] = _UpdateAnAddressError()
