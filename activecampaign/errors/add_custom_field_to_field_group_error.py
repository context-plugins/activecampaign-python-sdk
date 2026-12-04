from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.group_members403_error_model import GroupMembers403ErrorModel
from ..models.group_members404_error_model import GroupMembers404ErrorModel
from ..models.group_members422_error_model import GroupMembers422ErrorModel

AddCustomFieldToFieldGroupErrorBody: TypeAlias = (
    GroupMembers403ErrorModel | GroupMembers404ErrorModel | GroupMembers422ErrorModel | RawError
)


@dataclass(frozen=True, slots=True)
class _AddCustomFieldToFieldGroupError:
    def map(self, status_code: int, content: bytes) -> AddCustomFieldToFieldGroupErrorBody:
        match status_code:
            case 403:
                return decode_json[GroupMembers403ErrorModel](content)
            case 404:
                return decode_json[GroupMembers404ErrorModel](content)
            case 422:
                return decode_json[GroupMembers422ErrorModel](content)
            case _:
                return RawError(status_code, content)


add_custom_field_to_field_group_error_mapper: Final[
    ErrorMapper[AddCustomFieldToFieldGroupErrorBody]
] = _AddCustomFieldToFieldGroupError()
