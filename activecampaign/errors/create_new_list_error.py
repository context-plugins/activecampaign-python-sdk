from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists403_error_model import Lists403ErrorModel

CreateNewListErrorBody: TypeAlias = dict[str, Any] | Lists403ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _CreateNewListError:
    def map(self, status_code: int, content: bytes) -> CreateNewListErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 403:
                return decode_json[Lists403ErrorModel](content)
            case _:
                return RawError(status_code, content)


create_new_list_error_mapper: Final[ErrorMapper[CreateNewListErrorBody]] = _CreateNewListError()
