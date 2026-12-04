from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .header import Header, HeaderDict
from .param_model import ParamModel, ParamModelDict


class Callback(SdkBaseModel):
    """Callback function to notify users when an import is complete."""

    url: str
    """The URL endpoint which the importer will make a request to once the import has completed."""

    request_type: str = Field(default="POST", alias="requestType")
    """Can be set to either “GET” or “POST”. Determines the type of HTTP request which will be sent to the specified
    endpoint."""

    detailed_results: str = "true"
    """When set to “true” and the requestType parameter is set to “POST”, the callback will include the number of
    successes and failures in the originating request, as well as an array of error messages for each failed contact."""

    params: Optional[list[ParamModel]] = UNSET
    """A list of parameters to include in the callback request. Add each parameter in the form of a key-value pair. For
    a GET request, each parameter will be appended to the end of the URL in a query string. For a POST request,
    parameters will be included in the body of the request."""

    headers: Optional[list[Header]] = UNSET
    """A list of headers to include in the callback request. Add each header in the form of a key-value pair."""


class CallbackDict(TypedDict):
    url: str
    request_type: str
    detailed_results: NotRequired[str]
    params: NotRequired[list[ParamModelDict]]
    headers: NotRequired[list[HeaderDict]]
