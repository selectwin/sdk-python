from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.view_kyc_onboarding_response_200_team_managers_item_role import (
    ViewKycOnboardingResponse200TeamManagersItemRole,
)

T = TypeVar("T", bound="ViewKycOnboardingResponse200TeamManagersItem")


@_attrs_define
class ViewKycOnboardingResponse200TeamManagersItem:
    """
    Attributes:
        name (str): Display name of the person.
        role (ViewKycOnboardingResponse200TeamManagersItemRole): `owner` or `admin` of the company.
    """

    name: str
    role: ViewKycOnboardingResponse200TeamManagersItemRole

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        role = ViewKycOnboardingResponse200TeamManagersItemRole(d.pop("role"))

        view_kyc_onboarding_response_200_team_managers_item = cls(
            name=name,
            role=role,
        )

        return view_kyc_onboarding_response_200_team_managers_item
