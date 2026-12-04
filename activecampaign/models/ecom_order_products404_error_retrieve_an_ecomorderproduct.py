from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EcomOrderProducts404ErrorRetrieveAnEcomorderproduct(SdkBaseModel):
    message: Optional[str] = UNSET


class EcomOrderProducts404ErrorRetrieveAnEcomorderproductDict(TypedDict):
    message: NotRequired[str]
