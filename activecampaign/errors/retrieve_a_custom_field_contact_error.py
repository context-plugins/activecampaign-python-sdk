from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RetrieveACustomFieldContactErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveACustomFieldContactError:
    def map(self, status_code: int, content: bytes) -> RetrieveACustomFieldContactErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


retrieve_a_custom_field_contact_error_mapper: Final[
    ErrorMapper[RetrieveACustomFieldContactErrorBody]
] = _RetrieveACustomFieldContactError()
