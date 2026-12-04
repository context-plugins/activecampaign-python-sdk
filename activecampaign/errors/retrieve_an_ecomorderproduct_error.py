from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ecom_order_products404_error_retrieve_an_ecomorderproduct import (
    EcomOrderProducts404ErrorRetrieveAnEcomorderproduct,
)

RetrieveAnEcomorderproductErrorBody: TypeAlias = (
    dict[str, Any] | EcomOrderProducts404ErrorRetrieveAnEcomorderproduct | RawError
)


@dataclass(frozen=True, slots=True)
class _RetrieveAnEcomorderproductError:
    def map(self, status_code: int, content: bytes) -> RetrieveAnEcomorderproductErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404:
                return decode_json[EcomOrderProducts404ErrorRetrieveAnEcomorderproduct](content)
            case _:
                return RawError(status_code, content)


retrieve_an_ecomorderproduct_error_mapper: Final[
    ErrorMapper[RetrieveAnEcomorderproductErrorBody]
] = _RetrieveAnEcomorderproductError()
