from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LabelsSchema(SdkBaseModel):
    singular: Optional[str] = UNSET
    """Singular label for Schema"""

    plural: Optional[str] = UNSET
    """Plural label for Schema"""


class LabelsSchemaDict(TypedDict):
    singular: NotRequired[str]
    plural: NotRequired[str]
