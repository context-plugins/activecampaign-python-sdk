from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetAllCustomFieldGroupsErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetAllCustomFieldGroupsError:
    def map(self, status_code: int, content: bytes) -> GetAllCustomFieldGroupsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_all_custom_field_groups_error_mapper: Final[
    ErrorMapper[GetAllCustomFieldGroupsErrorBody]
] = _GetAllCustomFieldGroupsError()
