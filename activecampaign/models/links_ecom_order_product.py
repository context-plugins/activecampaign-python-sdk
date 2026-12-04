from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LinksEcomOrderProduct(SdkBaseModel):
    ecom_order: Optional[str] = Field(default=UNSET, alias="ecomOrder")


class LinksEcomOrderProductDict(TypedDict):
    ecom_order: NotRequired[str]
