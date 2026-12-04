from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupMember(SdkBaseModel):
    rel_id: Optional[int] = UNSET
    """Custom field ID"""

    ordernum: Optional[int] = UNSET
    """Order within the field group, use null to append"""

    group_id: Optional[int] = UNSET


class GroupMemberDict(TypedDict):
    rel_id: NotRequired[int]
    ordernum: NotRequired[int]
    group_id: NotRequired[int]
