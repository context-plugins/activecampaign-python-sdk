from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_custom_field_data404_error_model import AccountCustomFieldData404ErrorModel

RetrieveACustomFieldValueErrorBody: TypeAlias = AccountCustomFieldData404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveACustomFieldValueError:
    def map(self, status_code: int, content: bytes) -> RetrieveACustomFieldValueErrorBody:
        match status_code:
            case 404:
                return decode_json[AccountCustomFieldData404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_custom_field_value_error_mapper: Final[
    ErrorMapper[RetrieveACustomFieldValueErrorBody]
] = _RetrieveACustomFieldValueError()
