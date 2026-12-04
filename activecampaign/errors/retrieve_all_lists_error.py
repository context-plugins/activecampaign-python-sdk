from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists403_error_model import Lists403ErrorModel

RetrieveAllListsErrorBody: TypeAlias = Lists403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAllListsError:
    def map(self, status_code: int, content: bytes) -> RetrieveAllListsErrorBody:
        match status_code:
            case 403:
                return decode_json[Lists403ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_all_lists_error_mapper: Final[ErrorMapper[RetrieveAllListsErrorBody]] = _RetrieveAllListsError()
