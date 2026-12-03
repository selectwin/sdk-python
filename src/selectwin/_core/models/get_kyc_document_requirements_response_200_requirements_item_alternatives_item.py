from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus,
)

if TYPE_CHECKING:
    from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item import (
        GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem,
    )


T = TypeVar(
    "T", bound="GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem"
)


@_attrs_define
class GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem:
    """
    Attributes:
        key (str): Stable id: the document types of the alternative joined by `+` (`rg_front+rg_back`).
        status (GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus): `approved` when every
            document is; `rejected` when any is; `pending` when all were sent; else `missing`.
        documents (list[GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem]): The
            documents of the alternative.
    """

    key: str
    status: GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus
    documents: list[
        GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem
    ]

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        status = self.status.value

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
        from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item import (
            GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem,
        )

        d = dict(src_dict)
        key = d.pop("key")

        status = (
            GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemStatus(
                d.pop("status")
            )
        )

        documents = []
        _documents = d.pop("documents")
        for documents_item_data in _documents:
            documents_item = GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem.from_dict(
                documents_item_data
            )

            documents.append(documents_item)

        get_kyc_document_requirements_response_200_requirements_item_alternatives_item = cls(
            key=key,
            status=status,
            documents=documents,
        )

        return get_kyc_document_requirements_response_200_requirements_item_alternatives_item
