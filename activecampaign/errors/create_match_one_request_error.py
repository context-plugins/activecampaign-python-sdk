from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response400_root_do import ErrorResponse400RootDo
from ..models.error_response404_root_do import ErrorResponse404RootDo

CreateMatchOneRequestErrorBody: TypeAlias = ErrorResponse400RootDo | ErrorResponse404RootDo | RawError


@dataclass(frozen=True, slots=True)
class _CreateMatchOneRequestError:
    def map(self, status_code: int, content: bytes) -> CreateMatchOneRequestErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorResponse400RootDo](content)
            case 401 | 403:
                return RawError(status_code, content)
            case 404:
                return decode_json[ErrorResponse404RootDo](content)
            case _:
                return RawError(status_code, content)


create_match_one_request_error_mapper: Final[
    ErrorMapper[CreateMatchOneRequestErrorBody]
] = _CreateMatchOneRequestError()
