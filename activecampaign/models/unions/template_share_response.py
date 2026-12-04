from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..invalid_template_id import InvalidTemplateId, InvalidTemplateIdDict
from ..success_model import SuccessModel, SuccessModelDict

TemplateShareResponse: TypeAlias = Annotated[
    SuccessModel | InvalidTemplateId | Unknown, Field(union_mode="left_to_right")
]

TemplateShareResponseDict: TypeAlias = SuccessModelDict | InvalidTemplateIdDict
