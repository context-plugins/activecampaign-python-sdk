from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .colors import Colors, ColorsDict
from .company_location import CompanyLocation, CompanyLocationDict
from .fonts import Fonts, FontsDict


class ColorPickerBrandKit(SdkBaseModel):
    domain: Optional[str] = UNSET
    brandkit_name: Optional[str] = Field(default=UNSET, alias="brandkitName")
    name: Optional[str] = UNSET
    short_description: Optional[str] = Field(default=UNSET, alias="shortDescription")
    long_description: Optional[str] = Field(default=UNSET, alias="longDescription")
    employee_count_range: Optional[str] = Field(default=UNSET, alias="employeeCountRange")
    founded_year: int = Field(default=0, alias="foundedYear")
    company_structure: Optional[str] = Field(default=UNSET, alias="companyStructure")
    company_location: Optional[CompanyLocation] = Field(default=UNSET, alias="companyLocation")
    industries: Optional[list[Any]] = UNSET
    links: Optional[list[Any]] = UNSET
    logos: Optional[list[Any]] = UNSET
    symbols: Optional[list[Any]] = UNSET
    icons: Optional[list[Any]] = UNSET
    colors: Optional[Colors] = UNSET
    fonts: Optional[Fonts] = UNSET
    template_ids: Optional[list[Any]] = Field(default=UNSET, alias="templateIds")
    is_primary: bool = Field(default=True, alias="isPrimary")
    language: Optional[str] = UNSET


class ColorPickerBrandKitDict(TypedDict):
    domain: NotRequired[str]
    brandkit_name: NotRequired[str]
    name: NotRequired[str]
    short_description: NotRequired[str]
    long_description: NotRequired[str]
    employee_count_range: NotRequired[str]
    founded_year: NotRequired[int]
    company_structure: NotRequired[str]
    company_location: NotRequired[CompanyLocationDict]
    industries: NotRequired[list[Any]]
    links: NotRequired[list[Any]]
    logos: NotRequired[list[Any]]
    symbols: NotRequired[list[Any]]
    icons: NotRequired[list[Any]]
    colors: NotRequired[ColorsDict]
    fonts: NotRequired[FontsDict]
    template_ids: NotRequired[list[Any]]
    is_primary: NotRequired[bool]
    language: NotRequired[str]
