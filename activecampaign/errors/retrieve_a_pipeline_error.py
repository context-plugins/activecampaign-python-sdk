from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RetrieveAPipelineErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveAPipelineError:
    def map(self, status_code: int, content: bytes) -> RetrieveAPipelineErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


retrieve_a_pipeline_error_mapper: Final[ErrorMapper[RetrieveAPipelineErrorBody]] = _RetrieveAPipelineError()
