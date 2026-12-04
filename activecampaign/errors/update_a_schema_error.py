from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.custom_objects_schemas422_error_update_a_schema import CustomObjectsSchemas422ErrorUpdateASchema

UpdateASchemaErrorBody: TypeAlias = Any | CustomObjectsSchemas422ErrorUpdateASchema | RawError


@dataclass(frozen=True, slots=True)
class _UpdateASchemaError:
    def map(self, status_code: int, content: bytes) -> UpdateASchemaErrorBody:
        match status_code:
            case 404:
                return decode_json[Any](content)
            case 422:
                return decode_json[CustomObjectsSchemas422ErrorUpdateASchema](content)
            case _:
                return RawError(status_code, content)


update_a_schema_error_mapper: Final[ErrorMapper[UpdateASchemaErrorBody]] = _UpdateASchemaError()
