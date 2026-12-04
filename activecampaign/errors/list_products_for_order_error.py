from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

ListProductsForOrderErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListProductsForOrderError:
    def map(self, status_code: int, content: bytes) -> ListProductsForOrderErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_products_for_order_error_mapper: Final[ErrorMapper[ListProductsForOrderErrorBody]] = _ListProductsForOrderError()
