from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.account_custom_field_meta404_error_model import AccountCustomFieldMeta404ErrorModel

UpdateACustomFieldErrorBody: TypeAlias = AccountCustomFieldMeta404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateACustomFieldError:
    def map(self, status_code: int, content: bytes) -> UpdateACustomFieldErrorBody:
        match status_code:
            case 404:
                return decode_json[AccountCustomFieldMeta404ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_custom_field_error_mapper: Final[ErrorMapper[UpdateACustomFieldErrorBody]] = _UpdateACustomFieldError()
