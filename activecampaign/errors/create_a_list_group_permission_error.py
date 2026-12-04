from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.list_groups403_error_create_a_list_group_permission import ListGroups403ErrorCreateAListGroupPermission

CreateAListGroupPermissionErrorBody: TypeAlias = ListGroups403ErrorCreateAListGroupPermission | RawError


@dataclass(frozen=True, slots=True)
class _CreateAListGroupPermissionError:
    def map(self, status_code: int, content: bytes) -> CreateAListGroupPermissionErrorBody:
        match status_code:
            case 403:
                return decode_json[ListGroups403ErrorCreateAListGroupPermission](content)
            case _:
                return RawError(status_code, content)


create_a_list_group_permission_error_mapper: Final[
    ErrorMapper[CreateAListGroupPermissionErrorBody]
] = _CreateAListGroupPermissionError()
