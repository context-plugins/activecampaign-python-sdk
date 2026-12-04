from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response_root_do import ErrorResponseRootDo

FindContactIdByAcPlayloadErrorBody: TypeAlias = ErrorResponseRootDo | RawError


@dataclass(frozen=True, slots=True)
class _FindContactIdByAcPlayloadError:
    def map(self, status_code: int, content: bytes) -> FindContactIdByAcPlayloadErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorResponseRootDo](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


find_contact_id_by_ac_playload_error_mapper: Final[
    ErrorMapper[FindContactIdByAcPlayloadErrorBody]
] = _FindContactIdByAcPlayloadError()
