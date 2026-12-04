from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists_exclusions422_error_model import ListsExclusions422ErrorModel

ExclusionsRetrieveAListErrorBody: TypeAlias = ListsExclusions422ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _ExclusionsRetrieveAListError:
    def map(self, status_code: int, content: bytes) -> ExclusionsRetrieveAListErrorBody:
        match status_code:
            case 422:
                return decode_json[ListsExclusions422ErrorModel](content)
            case _:
                return RawError(status_code, content)


exclusions_retrieve_a_list_error_mapper: Final[
    ErrorMapper[ExclusionsRetrieveAListErrorBody]
] = _ExclusionsRetrieveAListError()
