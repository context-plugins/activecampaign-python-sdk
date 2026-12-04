from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.unions.custom_objects_schemas_response_create_a_schema import CustomObjectsSchemasResponseCreateASchema

CreateASchemaErrorBody: TypeAlias = CustomObjectsSchemasResponseCreateASchema | RawError


@dataclass(frozen=True, slots=True)
class _CreateASchemaError:
    def map(self, status_code: int, content: bytes) -> CreateASchemaErrorBody:
        match status_code:
            case 422:
                return decode_json[CustomObjectsSchemasResponseCreateASchema](content)
            case _:
                return RawError(status_code, content)


create_a_schema_error_mapper: Final[ErrorMapper[CreateASchemaErrorBody]] = _CreateASchemaError()
