from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .form import Form, FormDict


class FormsResponse(SdkBaseModel):
    form: Optional[Form] = UNSET


class FormsResponseDict(TypedDict):
    form: NotRequired[FormDict]
