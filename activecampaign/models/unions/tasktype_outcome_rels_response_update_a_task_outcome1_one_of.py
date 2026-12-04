from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..tasktype_outcome_rels_response_update_a_task_outcome1_with_errors import (
    TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrors,
    TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrorsDict,
)

TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOf: TypeAlias = Annotated[
    (
        TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrors
        | TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrors
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

TasktypeOutcomeRelsResponseUpdateATaskOutcome1OneOfDict: TypeAlias = (
    TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrorsDict
    | TasktypeOutcomeRelsResponseUpdateATaskOutcome1WithErrorsDict
)
