from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_custom_field_meta404_error_model import AccountCustomFieldMeta404ErrorModel

RetrieveACustomFieldMetaErrorBody: TypeAlias = AccountCustomFieldMeta404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveACustomFieldMetaError:
    def map(self, status_code: int, content: bytes) -> RetrieveACustomFieldMetaErrorBody:
        match status_code:
            case 404:
                return decode_json[AccountCustomFieldMeta404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_custom_field_meta_error_mapper: Final[
    ErrorMapper[RetrieveACustomFieldMetaErrorBody]
] = _RetrieveACustomFieldMetaError()
