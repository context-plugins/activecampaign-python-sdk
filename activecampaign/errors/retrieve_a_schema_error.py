from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_schemas404_error_model import CustomObjectsSchemas404ErrorModel

RetrieveASchemaErrorBody: TypeAlias = CustomObjectsSchemas404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _RetrieveASchemaError:
    def map(self, status_code: int, content: bytes) -> RetrieveASchemaErrorBody:
        match status_code:
            case 404:
                return decode_json[CustomObjectsSchemas404ErrorModel](content)
            case _:
                return RawError(status_code, content)


retrieve_a_schema_error_mapper: Final[ErrorMapper[RetrieveASchemaErrorBody]] = _RetrieveASchemaError()
