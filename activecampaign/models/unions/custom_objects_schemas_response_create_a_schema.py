from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..invalid_field_value import InvalidFieldValue, InvalidFieldValueDict
from ..slug_conflict import SlugConflict, SlugConflictDict

CustomObjectsSchemasResponseCreateASchema: TypeAlias = Annotated[
    InvalidFieldValue | SlugConflict | Unknown, Field(union_mode="left_to_right")
]

CustomObjectsSchemasResponseCreateASchemaDict: TypeAlias = InvalidFieldValueDict | SlugConflictDict
