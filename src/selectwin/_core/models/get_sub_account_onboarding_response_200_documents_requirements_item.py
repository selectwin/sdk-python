from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_sub_account_onboarding_response_200_documents_requirements_item_subject import (
    GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject,
)

if TYPE_CHECKING:
    from ..models.get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item import (
        GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem,
    )


T = TypeVar("T", bound="GetSubAccountOnboardingResponse200DocumentsRequirementsItem")


@_attrs_define
class GetSubAccountOnboardingResponse200DocumentsRequirementsItem:
    """
    Attributes:
        key (str): What is required (e.g. `identity`, `proofOfAddress`).
        subject (GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject): Whose document: the `holder` (the
            person) or the `company`.
        required (bool): Whether it is mandatory.
        status (str): State of the requirement (`missing`, `pending`, `approved`, `rejected`…).
        alternatives (list[GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem]): The document
            types that satisfy the requirement — one is enough.
    """

    key: str
    subject: GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject
    required: bool
    status: str
    alternatives: list[
        GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem
    ]

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        subject = self.subject.value

        required = self.required

        status = self.status

        alternatives = []
        for alternatives_item_data in self.alternatives:
            alternatives_item = alternatives_item_data.to_dict()
            alternatives.append(alternatives_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "subject": subject,
                "required": required,
                "status": status,
                "alternatives": alternatives,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item import (
            GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem,
        )

        d = dict(src_dict)
        key = d.pop("key")

        subject = GetSubAccountOnboardingResponse200DocumentsRequirementsItemSubject(
            d.pop("subject")
        )

        required = d.pop("required")

        status = d.pop("status")

        alternatives = []
        _alternatives = d.pop("alternatives")
        for alternatives_item_data in _alternatives:
            alternatives_item = GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem.from_dict(
                alternatives_item_data
            )

            alternatives.append(alternatives_item)

        get_sub_account_onboarding_response_200_documents_requirements_item = cls(
            key=key,
            subject=subject,
            required=required,
            status=status,
            alternatives=alternatives,
        )

        return get_sub_account_onboarding_response_200_documents_requirements_item
