from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Attributes(SdkBaseModel):
    whitelisted_domain: str = "example.com"
    """The domain name to add to the whitelist"""

    whitelisted_page: str = "*"
    """The page to while list under the domain. ``*`` means all pages should be whitelisted. If only example.com/website
    needs to whitelisted, then the value should be ``website``."""

    conversations_enabled: bool = False
    """Whether to enable conversations"""

    wp_enabled: bool = False
    """Whether to enable web personalization"""

    tracking_enabled: bool = True
    """Whether to enable site tracking"""


class AttributesDict(TypedDict):
    whitelisted_domain: str
    whitelisted_page: str
    conversations_enabled: bool
    wp_enabled: bool
    tracking_enabled: bool
