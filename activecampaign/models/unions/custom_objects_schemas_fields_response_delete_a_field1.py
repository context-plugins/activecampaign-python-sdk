from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..accepted import Accepted, AcceptedDict
from ..custom_objects_schemas_fields_response import (
    CustomObjectsSchemasFieldsResponse,
    CustomObjectsSchemasFieldsResponseDict,
)

CustomObjectsSchemasFieldsResponseDeleteAField1: TypeAlias = Annotated[
    Accepted | CustomObjectsSchemasFieldsResponse | Unknown, Field(union_mode="left_to_right")
]

CustomObjectsSchemasFieldsResponseDeleteAField1Dict: TypeAlias = AcceptedDict | CustomObjectsSchemasFieldsResponseDict
