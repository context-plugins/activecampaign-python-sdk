from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.unions.deal_custom_field_data_response_create_custom_deal_field_value_one_of import (
    DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf,
)

CreateCustomDealFieldValueErrorBody: TypeAlias = DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf | RawError


@dataclass(frozen=True, slots=True)
class _CreateCustomDealFieldValueError:
    def map(self, status_code: int, content: bytes) -> CreateCustomDealFieldValueErrorBody:
        match status_code:
            case 422:
                return decode_json[DealCustomFieldDataResponseCreateCustomDealFieldValueOneOf](content)
            case _:
                return RawError(status_code, content)


create_custom_deal_field_value_error_mapper: Final[
    ErrorMapper[CreateCustomDealFieldValueErrorBody]
] = _CreateCustomDealFieldValueError()
