from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteCustomerErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteCustomerError:
    def map(self, status_code: int, content: bytes) -> DeleteCustomerErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_customer_error_mapper: Final[ErrorMapper[DeleteCustomerErrorBody]] = _DeleteCustomerError()
