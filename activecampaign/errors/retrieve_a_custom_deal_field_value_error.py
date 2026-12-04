from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deal_custom_field_data404_error_model import DealCustomFieldData404ErrorModel

RetrieveACustomDealFieldValueErrorBody: TypeAlias = DealCustomFieldData404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveACustomDealFieldValueError:
    def map(self, status_code: int, content: bytes) -> RetrieveACustomDealFieldValueErrorBody:
        match status_code:
            case 404:
                return decode_json[DealCustomFieldData404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_custom_deal_field_value_error_mapper: Final[
    ErrorMapper[RetrieveACustomDealFieldValueErrorBody]
] = _RetrieveACustomDealFieldValueError()
