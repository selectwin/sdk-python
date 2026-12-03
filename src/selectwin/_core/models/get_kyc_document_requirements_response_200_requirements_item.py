from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_kyc_document_requirements_response_200_requirements_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemStatus,
)
from ..models.get_kyc_document_requirements_response_200_requirements_item_subject import (
    GetKycDocumentRequirementsResponse200RequirementsItemSubject,
)

if TYPE_CHECKING:
    from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item import (
        GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem,
    )


T = TypeVar("T", bound="GetKycDocumentRequirementsResponse200RequirementsItem")


@_attrs_define
class GetKycDocumentRequirementsResponse200RequirementsItem:
    """
    Attributes:
        key (str): Stable id of the requirement (`identity`, `selfie`, `bank_statement_company`…).
        label (str): Name of the requirement for the screen, in Portuguese (`Documento de identidade`).
        subject (GetKycDocumentRequirementsResponse200RequirementsItemSubject): Whose document: `holder` (the person —
            the CPF seller or the legal representative) or `company`.
        required (bool): Whether the requirement must be met.
        status (GetKycDocumentRequirementsResponse200RequirementsItemStatus): The furthest state among the alternatives:
            `approved` > `pending` > `rejected` > `missing`.
        alternatives (list[GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem]): Any ONE alternative
            satisfies the requirement; an alternative needs ALL of its documents.
    """

    key: str
    label: str
    subject: GetKycDocumentRequirementsResponse200RequirementsItemSubject
    required: bool
    status: GetKycDocumentRequirementsResponse200RequirementsItemStatus
    alternatives: list[
        GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem
    ]

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        label = self.label

        subject = self.subject.value

        required = self.required

        status = self.status.value

        alternatives = []
        for alternatives_item_data in self.alternatives:
            alternatives_item = alternatives_item_data.to_dict()
            alternatives.append(alternatives_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "label": label,
                "subject": subject,
                "required": required,
                "status": status,
                "alternatives": alternatives,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item import (
            GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem,
        )

        d = dict(src_dict)
        key = d.pop("key")

        label = d.pop("label")

        subject = GetKycDocumentRequirementsResponse200RequirementsItemSubject(
            d.pop("subject")
        )

        required = d.pop("required")

        status = GetKycDocumentRequirementsResponse200RequirementsItemStatus(
            d.pop("status")
        )

        alternatives = []
        _alternatives = d.pop("alternatives")
        for alternatives_item_data in _alternatives:
            alternatives_item = GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItem.from_dict(
                alternatives_item_data
            )

            alternatives.append(alternatives_item)

        get_kyc_document_requirements_response_200_requirements_item = cls(
            key=key,
            label=label,
            subject=subject,
            required=required,
            status=status,
            alternatives=alternatives,
        )

        return get_kyc_document_requirements_response_200_requirements_item
