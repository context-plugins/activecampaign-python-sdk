from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.answer_options_render_enum import AnswerOptionsRenderEnumOrStr
from .enums.max_wait_time_unit_enum import MaxWaitTimeUnitEnumOrStr
from .enums.next_action_enum import NextActionEnumOrStr
from .flow_step_contact_update_custom_property import (
    FlowStepContactUpdateCustomProperty,
    FlowStepContactUpdateCustomPropertyDict,
)
from .flow_step_time_window import FlowStepTimeWindow, FlowStepTimeWindowDict
from .step_conditional_condition import StepConditionalCondition, StepConditionalConditionDict
from .step_conditional_multilpe_path import StepConditionalMultilpePath, StepConditionalMultilpePathDict
from .unions.action_request_method import ActionRequestMethod, ActionRequestMethodDict
from .unions.answer_phone_default_country import AnswerPhoneDefaultCountry, AnswerPhoneDefaultCountryDict
from .unions.answer_type import AnswerType, AnswerTypeDict
from .unions.body_file_type import BodyFileType, BodyFileTypeDict
from .unions.body_type import BodyType, BodyTypeDict
from .unions.time_window_type import TimeWindowType, TimeWindowTypeDict
from .uploaded_account_file import UploadedAccountFile, UploadedAccountFileDict


class FlowStepEdit(SdkBaseModel):
    """This class is not useful other than for the OpenAPI Schema."""

    flow_version: UUID
    name: str
    step_type: str
    next_step_default_idx: OptionalNullable[int] = UNSET
    id: Optional[UUID] = UNSET
    next_step_default: Optional[UUID] = UNSET
    next_step_alternate: Optional[UUID] = UNSET
    answer_failed_next_step: OptionalNullable[UUID] = UNSET
    next_steps_for_options: list[UUID]
    answer_type: Optional[AnswerType] = UNSET
    body: OptionalNullable[str] = UNSET
    body_type: Optional[BodyType] = UNSET
    body_file_url: OptionalNullable[str] = UNSET
    body_file_type: Optional[BodyFileType] = UNSET
    body_file: UploadedAccountFile
    answer_validation_message: OptionalNullable[str] = UNSET
    answer_instructions: OptionalNullable[str] = UNSET
    answer_options: OptionalNullable[list[str]] = UNSET
    answer_phone_default_country: Optional[AnswerPhoneDefaultCountry] = UNSET
    next_step_alternate_idx: OptionalNullable[int] = UNSET
    conditions: list[StepConditionalCondition]
    delay_type: OptionalNullable[str] = UNSET
    delay_until: OptionalNullable[RFC3339DateTime] = UNSET
    action_request_method: Optional[ActionRequestMethod] = UNSET
    action_request_url: OptionalNullable[str] = UNSET
    action_request_headers: OptionalNullable[dict[str, str | None]] = UNSET
    action_request_params: OptionalNullable[dict[str, str | None]] = UNSET
    action_request_body: OptionalNullable[str] = UNSET
    action_test_response_data: OptionalNullable[UUID] = UNSET
    answer_allow_decimals: Optional[bool] = UNSET
    answer_range_min: OptionalNullable[str] = UNSET
    answer_range_max: OptionalNullable[str] = UNSET
    answer_has_range: Optional[bool] = UNSET
    assign_to_users: list[int]
    ordering_idx: Optional[int] = UNSET
    has_options_from_variable: Optional[bool] = UNSET
    option_from_variable_value: OptionalNullable[str] = UNSET
    options_from_variable: OptionalNullable[str] = UNSET
    option_from_variable_title: OptionalNullable[str] = UNSET
    option_from_variable_description: OptionalNullable[str] = UNSET
    missing_options_message: OptionalNullable[str] = UNSET
    answer_options_render: Optional[AnswerOptionsRenderEnumOrStr] = UNSET
    """* ``BUTTONS`` - Buttons
    * ``LIST`` - List
    * ``EMOJIS`` - Emojis
    * ``NUMBERS`` - Numbers"""

    answer_options_render_list_button_title: OptionalNullable[str] = UNSET
    answer_option_descriptions: OptionalNullable[list[str | None]] = UNSET
    next_steps_for_options_idx: OptionalNullable[list[int | None]] = UNSET
    contact_tags: OptionalNullable[list[str]] = UNSET
    conversation_tags: OptionalNullable[list[str]] = UNSET
    append_tags: Optional[bool] = UNSET
    max_wait_time_amount: Optional[int] = UNSET
    max_wait_time_unit: Optional[MaxWaitTimeUnitEnumOrStr] = UNSET
    """* ``SECOND`` - Second
    * ``MINUTE`` - Minute
    * ``HOUR`` - Hour
    * ``DAY`` - Day"""

    time_windows: list[FlowStepTimeWindow]
    has_max_wait_time: Optional[bool] = UNSET
    set_time_window: Optional[bool] = UNSET
    assign_to_teams: list[int]
    time_window_type: Optional[TimeWindowType] = UNSET
    has_max_answer_attempts: Optional[bool] = UNSET
    max_answer_attempts: Optional[int] = UNSET
    answer_failed_next_step_idx: OptionalNullable[int] = UNSET
    whatsapp_template: UUID
    whatsapp_template_variables: Any
    save_contact_answer: bool = False
    validate_answer_with_buttons: bool = False
    contact_custom_properties: Optional[list[FlowStepContactUpdateCustomProperty]] = UNSET
    contact_first_name: Optional[str] = UNSET
    contact_last_name: Optional[str] = UNSET
    contact_email: Optional[str] = UNSET
    contact_external_url: Optional[str] = UNSET
    next_flow: Optional[str] = UNSET
    paths: Optional[list[StepConditionalMultilpePath]] = UNSET
    firstname: Optional[str] = UNSET
    lastname: Optional[str] = UNSET
    email: Optional[str] = UNSET
    custom_properties: Optional[list[str]] = UNSET
    next_action: Optional[NextActionEnumOrStr] = UNSET
    """* ``ANY_RESPONSE`` - Any Response
    * ``BUTTON_RESPONSE`` - Button Response
    * ``CONTINUE`` - Continue"""


class FlowStepEditDict(TypedDict):
    flow_version: UUID
    name: str
    step_type: str
    next_step_default_idx: NotRequired[int | None]
    id: NotRequired[UUID]
    next_step_default: NotRequired[UUID]
    next_step_alternate: NotRequired[UUID]
    answer_failed_next_step: NotRequired[UUID | None]
    next_steps_for_options: list[UUID]
    answer_type: NotRequired[AnswerTypeDict]
    body: NotRequired[str | None]
    body_type: NotRequired[BodyTypeDict]
    body_file_url: NotRequired[str | None]
    body_file_type: NotRequired[BodyFileTypeDict]
    body_file: UploadedAccountFileDict
    answer_validation_message: NotRequired[str | None]
    answer_instructions: NotRequired[str | None]
    answer_options: NotRequired[list[str] | None]
    answer_phone_default_country: NotRequired[AnswerPhoneDefaultCountryDict]
    next_step_alternate_idx: NotRequired[int | None]
    conditions: list[StepConditionalConditionDict]
    delay_type: NotRequired[str | None]
    delay_until: NotRequired[RFC3339DateTime | None]
    action_request_method: NotRequired[ActionRequestMethodDict]
    action_request_url: NotRequired[str | None]
    action_request_headers: NotRequired[dict[str, str | None] | None]
    action_request_params: NotRequired[dict[str, str | None] | None]
    action_request_body: NotRequired[str | None]
    action_test_response_data: NotRequired[UUID | None]
    answer_allow_decimals: NotRequired[bool]
    answer_range_min: NotRequired[str | None]
    answer_range_max: NotRequired[str | None]
    answer_has_range: NotRequired[bool]
    assign_to_users: list[int]
    ordering_idx: NotRequired[int]
    has_options_from_variable: NotRequired[bool]
    option_from_variable_value: NotRequired[str | None]
    options_from_variable: NotRequired[str | None]
    option_from_variable_title: NotRequired[str | None]
    option_from_variable_description: NotRequired[str | None]
    missing_options_message: NotRequired[str | None]
    answer_options_render: NotRequired[AnswerOptionsRenderEnumOrStr]
    answer_options_render_list_button_title: NotRequired[str | None]
    answer_option_descriptions: NotRequired[list[str | None] | None]
    next_steps_for_options_idx: NotRequired[list[int | None] | None]
    contact_tags: NotRequired[list[str] | None]
    conversation_tags: NotRequired[list[str] | None]
    append_tags: NotRequired[bool]
    max_wait_time_amount: NotRequired[int]
    max_wait_time_unit: NotRequired[MaxWaitTimeUnitEnumOrStr]
    time_windows: list[FlowStepTimeWindowDict]
    has_max_wait_time: NotRequired[bool]
    set_time_window: NotRequired[bool]
    assign_to_teams: list[int]
    time_window_type: NotRequired[TimeWindowTypeDict]
    has_max_answer_attempts: NotRequired[bool]
    max_answer_attempts: NotRequired[int]
    answer_failed_next_step_idx: NotRequired[int | None]
    whatsapp_template: UUID
    whatsapp_template_variables: Any
    save_contact_answer: NotRequired[bool]
    validate_answer_with_buttons: NotRequired[bool]
    contact_custom_properties: NotRequired[list[FlowStepContactUpdateCustomPropertyDict]]
    contact_first_name: NotRequired[str]
    contact_last_name: NotRequired[str]
    contact_email: NotRequired[str]
    contact_external_url: NotRequired[str]
    next_flow: NotRequired[str]
    paths: NotRequired[list[StepConditionalMultilpePathDict]]
    firstname: NotRequired[str]
    lastname: NotRequired[str]
    email: NotRequired[str]
    custom_properties: NotRequired[list[str]]
    next_action: NotRequired[NextActionEnumOrStr]
