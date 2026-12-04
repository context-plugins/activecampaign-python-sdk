from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists403_error_delete_a_list_model import Lists403ErrorDeleteAListModel

DeleteAListErrorBody: TypeAlias = Lists403ErrorDeleteAListModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAListError:
    def map(self, status_code: int, content: bytes) -> DeleteAListErrorBody:
        match status_code:
            case 403:
                return decode_json[Lists403ErrorDeleteAListModel](content)
            case _:
                return RawError(status_code, content)


delete_a_list_error_mapper: Final[ErrorMapper[DeleteAListErrorBody]] = _DeleteAListError()
