from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateACustomFieldValueForContactErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _UpdateACustomFieldValueForContactError:
    def map(self, status_code: int, content: bytes) -> UpdateACustomFieldValueForContactErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


update_a_custom_field_value_for_contact_error_mapper: Final[
    ErrorMapper[UpdateACustomFieldValueForContactErrorBody]
] = _UpdateACustomFieldValueForContactError()
