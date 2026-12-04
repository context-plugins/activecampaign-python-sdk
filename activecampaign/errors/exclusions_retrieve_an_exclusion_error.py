from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists_exclusions404_error_model import ListsExclusions404ErrorModel

ExclusionsRetrieveAnExclusionErrorBody: TypeAlias = ListsExclusions404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ExclusionsRetrieveAnExclusionError:
    def map(self, status_code: int, content: bytes) -> ExclusionsRetrieveAnExclusionErrorBody:
        match status_code:
            case 404:
                return decode_json[ListsExclusions404ErrorModel](content)
            case _:
                return RawError(status_code, content)


exclusions_retrieve_an_exclusion_error_mapper: Final[
    ErrorMapper[ExclusionsRetrieveAnExclusionErrorBody]
] = _ExclusionsRetrieveAnExclusionError()
