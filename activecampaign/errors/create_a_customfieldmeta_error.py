from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateACustomfieldmetaErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateACustomfieldmetaError:
    def map(self, status_code: int, content: bytes) -> CreateACustomfieldmetaErrorBody:
        match status_code:
            case 422:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_a_customfieldmeta_error_mapper: Final[
    ErrorMapper[CreateACustomfieldmetaErrorBody]
] = _CreateACustomfieldmetaError()
