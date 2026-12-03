from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.get_kyc_document_types_response_200_redeemed_invite_type_0_document_type import (
    GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType,
)
from ..models.get_kyc_document_types_response_200_redeemed_invite_type_0_unlocks_item import (
    GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem,
)

T = TypeVar("T", bound="GetKycDocumentTypesResponse200RedeemedInviteType0")


@_attrs_define
class GetKycDocumentTypesResponse200RedeemedInviteType0:
    """
    Attributes:
        code (str): The code, normalized.
        document_type (GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType): The document type it was redeemed
            for.
        unlocks (list[GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem]): Document types it unlocks.
        redeemed_at (str): When it was redeemed (ISO 8601).
    """

    code: str
    document_type: GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType
    unlocks: list[GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem]
    redeemed_at: str

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        document_type = self.document_type.value

        unlocks = []
        for unlocks_item_data in self.unlocks:
            unlocks_item = unlocks_item_data.value
            unlocks.append(unlocks_item)

        redeemed_at = self.redeemed_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "documentType": document_type,
                "unlocks": unlocks,
                "redeemedAt": redeemed_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        document_type = GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType(
            d.pop("documentType")
        )

        unlocks = []
        _unlocks = d.pop("unlocks")
        for unlocks_item_data in _unlocks:
            unlocks_item = GetKycDocumentTypesResponse200RedeemedInviteType0UnlocksItem(
                unlocks_item_data
            )

            unlocks.append(unlocks_item)

        redeemed_at = d.pop("redeemedAt")

        get_kyc_document_types_response_200_redeemed_invite_type_0 = cls(
            code=code,
            document_type=document_type,
            unlocks=unlocks,
            redeemed_at=redeemed_at,
        )

        return get_kyc_document_types_response_200_redeemed_invite_type_0
