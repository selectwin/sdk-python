from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item_documents_item import (
        GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem,
    )


T = TypeVar(
    "T",
    bound="GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem",
)


@_attrs_define
class GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItem:
    """
    Attributes:
        key (str): Document type that satisfies the requirement (e.g. `cnh`, `rg`).
        status (str): State of this alternative.
        documents (list[GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem]): The
            documents sent for this alternative.
    """

    key: str
    status: str
    documents: list[
        GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem
    ]

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        status = self.status

        documents = []
        for documents_item_data in self.documents:
            documents_item = documents_item_data.to_dict()
            documents.append(documents_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "status": status,
                "documents": documents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item_documents_item import (
            GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem,
        )

        d = dict(src_dict)
        key = d.pop("key")

        status = d.pop("status")

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = GetSubAccountOnboardingResponse200DocumentsRequirementsItemAlternativesItemDocumentsItem.from_dict(
                documents_item_data
            )

            documents.append(documents_item)

        get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item = cls(
            key=key,
            status=status,
            documents=documents,
        )

        return get_sub_account_onboarding_response_200_documents_requirements_item_alternatives_item
