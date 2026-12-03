from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_side import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide,
)
from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_status import (
    GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus,
)

if TYPE_CHECKING:
    from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_file import (
        GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile,
    )


T = TypeVar(
    "T",
    bound="GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem",
)


@_attrs_define
class GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItem:
    """
    Attributes:
        type_ (str): The `documentType` to send in step 3.
        label (str): Name of the document for the screen, in Portuguese (`CNH (frente)`).
        kind (str): What the document is (`rg`, `cnh`, `cref`, `selfie`, `bank_statement`…).
        side (GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide): Which part of the
            document the file holds: `front`, `back` or `full`.
        file (GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile): What the file
            must be — the same rule the attach enforces.
        status (GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus): State of the
            latest document of this type the company sent; `missing` when none.
        document_id (None | str): Id of that document; `null` when none.
        rejection_reason (None | str): Why it was rejected; `null` otherwise.
    """

    type_: str
    label: str
    kind: str
    side: GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide
    file: GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile
    status: GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus
    document_id: None | str
    rejection_reason: None | str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        label = self.label

        kind = self.kind

        side = self.side.value

        file = self.file.to_dict()

        status = self.status.value

        document_id: None | str
        document_id = self.document_id

        rejection_reason: None | str
        rejection_reason = self.rejection_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "label": label,
                "kind": kind,
                "side": side,
                "file": file,
                "status": status,
                "documentId": document_id,
                "rejectionReason": rejection_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_file import (
            GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile,
        )

        d = dict(src_dict)
        type_ = d.pop("type")

        label = d.pop("label")

        kind = d.pop("kind")

        side = GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemSide(
            d.pop("side")
        )

        file = GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile.from_dict(
            d.pop("file")
        )

        status = GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemStatus(
            d.pop("status")
        )

        def _parse_document_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        document_id = _parse_document_id(d.pop("documentId"))

        def _parse_rejection_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rejection_reason = _parse_rejection_reason(d.pop("rejectionReason"))

        get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item = cls(
            type_=type_,
            label=label,
            kind=kind,
            side=side,
            file=file,
            status=status,
            document_id=document_id,
            rejection_reason=rejection_reason,
        )

        return get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item
