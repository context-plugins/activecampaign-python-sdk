from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .page_do import PageDo, PageDoDict


class MatchAllAttributeDo(SdkBaseModel):
    """Object representing the status and result of the match all request. Note that page number and total count
    information refer to the results in the "matches" attribute."""

    run_id: str
    """The runId of the match-all request. Use this value to poll for results or lookup results at a later point in
    time. RunId results can be viewed for 90 days"""

    run_id_start: RFC3339DateTime
    """ISO 8601 datetime representing when the match-all request was made"""

    run_id_end: Optional[RFC3339DateTime] = UNSET
    """ISO 8601 datetime representing when the match-all result-set was ready. If this date-time is present and
    ``is_ready`` is ``false``, then the match-all request has ran into an error and will not finish; please try making a
    new match-all request or contacting support."""

    is_ready: bool
    """True if the result-set is ready. False otherwise"""

    matches: Optional[list[int]] = UNSET
    """One page of the result-set of Contact Id's"""

    segment_id: str
    segment_timestamp: Optional[RFC3339DateTime] = UNSET
    """ISO 8601 datetime representing when segment was last created or modified. This timestamp can be used to look up
    the definition of the Segment at the time of the match-all request"""

    page: Optional[PageDo] = UNSET


class MatchAllAttributeDoDict(TypedDict):
    run_id: str
    run_id_start: RFC3339DateTime
    run_id_end: NotRequired[RFC3339DateTime]
    is_ready: bool
    matches: NotRequired[list[int]]
    segment_id: str
    segment_timestamp: NotRequired[RFC3339DateTime]
    page: NotRequired[PageDoDict]
