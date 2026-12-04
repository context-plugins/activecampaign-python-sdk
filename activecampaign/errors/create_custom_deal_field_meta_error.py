from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateCustomDealFieldMetaErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateCustomDealFieldMetaError:
    def map(self, status_code: int, content: bytes) -> CreateCustomDealFieldMetaErrorBody:
        match status_code:
            case 422:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_custom_deal_field_meta_error_mapper: Final[
    ErrorMapper[CreateCustomDealFieldMetaErrorBody]
] = _CreateCustomDealFieldMetaError()
