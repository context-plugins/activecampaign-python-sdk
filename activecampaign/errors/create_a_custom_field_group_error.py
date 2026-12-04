from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateACustomFieldGroupErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _CreateACustomFieldGroupError:
    def map(self, status_code: int, content: bytes) -> CreateACustomFieldGroupErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


create_a_custom_field_group_error_mapper: Final[
    ErrorMapper[CreateACustomFieldGroupErrorBody]
] = _CreateACustomFieldGroupError()
