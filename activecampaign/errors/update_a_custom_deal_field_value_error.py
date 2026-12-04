from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deal_custom_field_data404_error_model import DealCustomFieldData404ErrorModel
from ..models.deal_custom_field_data422_error_update_a_custom_deal_field_value import (
    DealCustomFieldData422ErrorUpdateACustomDealFieldValue,
)

UpdateACustomDealFieldValueErrorBody: TypeAlias = (
    DealCustomFieldData404ErrorModel | DealCustomFieldData422ErrorUpdateACustomDealFieldValue | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateACustomDealFieldValueError:
    def map(self, status_code: int, content: bytes) -> UpdateACustomDealFieldValueErrorBody:
        match status_code:
            case 404:
                return decode_json[DealCustomFieldData404ErrorModel](content)
            case 422:
                return decode_json[DealCustomFieldData422ErrorUpdateACustomDealFieldValue](content)
            case _:
                return RawError(status_code, content)


update_a_custom_deal_field_value_error_mapper: Final[
    ErrorMapper[UpdateACustomDealFieldValueErrorBody]
] = _UpdateACustomDealFieldValueError()
