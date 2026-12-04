from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DealGroupDealGroupsRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Pipeline's title"""

    currency: Optional[str] = UNSET
    """Default currency to assign to new deals that belong to this deal group."""

    allgroups: int = 1
    """Whether all user groups have permission to manage this pipeline. Can be either ``1`` or ``0``. If ``1``, all user
    groups can manage this pipeline. If ``0``, only user groups in ``dealGroup.groups`` parameter can manage this
    pipeline."""

    allusers: int = 0
    """Whether new deals get auto-assigned to all users. Can be either ``1`` or ``0``. If ``1``, new deals are
    auto-assigned to all users unless auto-assign is disabled. If ``0``, new deals are auto-assigned to only the users
    in ``dealGroup.users`` parameter."""

    autoassign: int = 1
    """Deal auto-assign option. Can be one of ``0``, ``1``, and ``2``. If ``0``, auto-assign is disabled. If ``1``,
    Round Robin method is used to auto-assign new deals. If ``2``, deals are distributed based on deal values."""

    users: Optional[list[str]] = UNSET
    """List of user ids to auto-assign new deals to unless auto-assign option is disabled."""

    groups: Optional[list[str]] = UNSET
    """List of user group ids to allow managing this pipeline."""


class DealGroupDealGroupsRequestDict(TypedDict):
    title: NotRequired[str]
    currency: NotRequired[str]
    allgroups: NotRequired[int]
    allusers: NotRequired[int]
    autoassign: NotRequired[int]
    users: NotRequired[list[str]]
    groups: NotRequired[list[str]]
