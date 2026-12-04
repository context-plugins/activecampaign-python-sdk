from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.deal_custom_field_meta404_error_model import DealCustomFieldMeta404ErrorModel

RetrieveACustomDealFieldMetaErrorBody: TypeAlias = DealCustomFieldMeta404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveACustomDealFieldMetaError:
    def map(self, status_code: int, content: bytes) -> RetrieveACustomDealFieldMetaErrorBody:
        match status_code:
            case 404:
                return decode_json[DealCustomFieldMeta404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_custom_deal_field_meta_error_mapper: Final[
    ErrorMapper[RetrieveACustomDealFieldMetaErrorBody]
] = _RetrieveACustomDealFieldMetaError()
