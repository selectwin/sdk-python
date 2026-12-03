from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_kyc_document_requirements_response_200_unclassified_item_status import (
    GetKycDocumentRequirementsResponse200UnclassifiedItemStatus,
)

T = TypeVar("T", bound="GetKycDocumentRequirementsResponse200UnclassifiedItem")


@_attrs_define
class GetKycDocumentRequirementsResponse200UnclassifiedItem:
    """
    Attributes:
        document_id (str): Id of the document.
        type_ (str): The legacy type it was sent under.
        status (GetKycDocumentRequirementsResponse200UnclassifiedItemStatus): Its state.
        rejection_reason (None | str): Why it was rejected; `null` otherwise.
    """

    document_id: str
    type_: str
    status: GetKycDocumentRequirementsResponse200UnclassifiedItemStatus
    rejection_reason: None | str

    def to_dict(self) -> dict[str, Any]:
        document_id = self.document_id

        type_ = self.type_

        status = self.status.value

        rejection_reason: None | str
        rejection_reason = self.rejection_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "documentId": document_id,
                "type": type_,
                "status": status,
                "rejectionReason": rejection_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_id = d.pop("documentId")

        type_ = d.pop("type")

        status = GetKycDocumentRequirementsResponse200UnclassifiedItemStatus(
            d.pop("status")
        )

        def _parse_rejection_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rejection_reason = _parse_rejection_reason(d.pop("rejectionReason"))

        get_kyc_document_requirements_response_200_unclassified_item = cls(
            document_id=document_id,
            type_=type_,
            status=status,
            rejection_reason=rejection_reason,
        )

        return get_kyc_document_requirements_response_200_unclassified_item
