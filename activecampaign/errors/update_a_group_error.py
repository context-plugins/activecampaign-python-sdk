from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.groups403_error_model import Groups403ErrorModel

UpdateAGroupErrorBody: TypeAlias = Groups403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateAGroupErrorBody:
        match status_code:
            case 403:
                return decode_json[Groups403ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_group_error_mapper: Final[ErrorMapper[UpdateAGroupErrorBody]] = _UpdateAGroupError()
