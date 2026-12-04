from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetCustomerErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetCustomerError:
    def map(self, status_code: int, content: bytes) -> GetCustomerErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_customer_error_mapper: Final[ErrorMapper[GetCustomerErrorBody]] = _GetCustomerError()
