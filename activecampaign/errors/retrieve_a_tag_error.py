from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tags404_error_model import Tags404ErrorModel

RetrieveATagErrorBody: TypeAlias = Tags404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveATagError:
    def map(self, status_code: int, content: bytes) -> RetrieveATagErrorBody:
        match status_code:
            case 404:
                return decode_json[Tags404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_tag_error_mapper: Final[ErrorMapper[RetrieveATagErrorBody]] = _RetrieveATagError()
