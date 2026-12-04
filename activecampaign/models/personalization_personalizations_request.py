from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PersonalizationPersonalizationsRequest(SdkBaseModel):
    tag: Optional[str] = UNSET
    """tag name"""

    name: Optional[str] = UNSET
    """Tag name"""

    format: Optional[str] = UNSET
    """"html" or "text"
    """

    content: Optional[str] = UNSET
    """Personalization/Variable contents"""

    listids: Optional[str] = UNSET
    """Comma-separated list of list ids (string), ie: "2,3,4,5"
    """


class PersonalizationPersonalizationsRequestDict(TypedDict):
    tag: NotRequired[str]
    name: NotRequired[str]
    format: NotRequired[str]
    content: NotRequired[str]
    listids: NotRequired[str]
