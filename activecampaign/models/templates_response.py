from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .template import Template, TemplateDict


class TemplatesResponse(SdkBaseModel):
    template: Optional[Template] = UNSET


class TemplatesResponseDict(TypedDict):
    template: NotRequired[TemplateDict]
