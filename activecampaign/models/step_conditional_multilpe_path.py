from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .step_conditional_condition import StepConditionalCondition, StepConditionalConditionDict


class StepConditionalMultilpePath(SdkBaseModel):
    conditions: list[StepConditionalCondition]


class StepConditionalMultilpePathDict(TypedDict):
    conditions: list[StepConditionalConditionDict]
