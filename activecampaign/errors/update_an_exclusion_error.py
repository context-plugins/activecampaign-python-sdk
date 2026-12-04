from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists_exclusions403_error_update_an_exclusion import ListsExclusions403ErrorUpdateAnExclusion
from ..models.lists_exclusions404_error_model import ListsExclusions404ErrorModel
from ..models.lists_exclusions422_error_model import ListsExclusions422ErrorModel

UpdateAnExclusionErrorBody: TypeAlias = (
    ListsExclusions403ErrorUpdateAnExclusion | ListsExclusions404ErrorModel | ListsExclusions422ErrorModel | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateAnExclusionError:
    def map(self, status_code: int, content: bytes) -> UpdateAnExclusionErrorBody:
        match status_code:
            case 403:
                return decode_json[ListsExclusions403ErrorUpdateAnExclusion](content)
            case 404:
                return decode_json[ListsExclusions404ErrorModel](content)
            case 422:
                return decode_json[ListsExclusions422ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_an_exclusion_error_mapper: Final[ErrorMapper[UpdateAnExclusionErrorBody]] = _UpdateAnExclusionError()
