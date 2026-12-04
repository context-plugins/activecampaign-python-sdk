from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.group_members404_error_with_errors_model import GroupMembers404ErrorWithErrorsModel

DeleteCustomFieldFieldGroupErrorBody: TypeAlias = GroupMembers404ErrorWithErrorsModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteCustomFieldFieldGroupError:
    def map(self, status_code: int, content: bytes) -> DeleteCustomFieldFieldGroupErrorBody:
        match status_code:
            case 404:
                return decode_json[GroupMembers404ErrorWithErrorsModel](content)
            case _:
                return RawError(status_code, content)


delete_custom_field_field_group_error_mapper: Final[
    ErrorMapper[DeleteCustomFieldFieldGroupErrorBody]
] = _DeleteCustomFieldFieldGroupError()
