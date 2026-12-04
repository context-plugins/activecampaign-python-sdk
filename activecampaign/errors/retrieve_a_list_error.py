from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.lists403_error_model import Lists403ErrorModel
from ..models.lists404_error_retrieve_a_list import Lists404ErrorRetrieveAList

RetrieveAListErrorBody: TypeAlias = Lists403ErrorModel | Lists404ErrorRetrieveAList | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAListError:
    def map(self, status_code: int, content: bytes) -> RetrieveAListErrorBody:
        match status_code:
            case 403:
                return decode_json[Lists403ErrorModel](content)
            case 404:
                return decode_json[Lists404ErrorRetrieveAList](content)
            case _:
                return RawError(status_code, content)


retrieve_a_list_error_mapper: Final[ErrorMapper[RetrieveAListErrorBody]] = _RetrieveAListError()
