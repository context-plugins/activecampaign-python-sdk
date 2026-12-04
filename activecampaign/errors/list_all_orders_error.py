from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListAllOrdersErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListAllOrdersError:
    def map(self, status_code: int, content: bytes) -> ListAllOrdersErrorBody:
        match status_code:
            case 422:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_all_orders_error_mapper: Final[ErrorMapper[ListAllOrdersErrorBody]] = _ListAllOrdersError()
