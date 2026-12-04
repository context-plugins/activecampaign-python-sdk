from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.saved_responses404_error_retrieve_a_savedresponse import SavedResponses404ErrorRetrieveASavedresponse

RetrieveASavedresponseErrorBody: TypeAlias = SavedResponses404ErrorRetrieveASavedresponse | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveASavedresponseError:
    def map(self, status_code: int, content: bytes) -> RetrieveASavedresponseErrorBody:
        match status_code:
            case 404:
                return decode_json[SavedResponses404ErrorRetrieveASavedresponse](content)
            case _:
                return RawError(status_code, content)


retrieve_a_savedresponse_error_mapper: Final[
    ErrorMapper[RetrieveASavedresponseErrorBody]
] = _RetrieveASavedresponseError()
