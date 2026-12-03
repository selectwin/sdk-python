from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.submit_kyc_step_3_body_documents_item_document_type import (
    SubmitKycStep3BodyDocumentsItemDocumentType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitKycStep3BodyDocumentsItem")


@_attrs_define
class SubmitKycStep3BodyDocumentsItem:
    """
    Attributes:
        document_type (SubmitKycStep3BodyDocumentsItemDocumentType): What the file is — one of the `type`s listed by
            `…/onboarding/document-requirements`.
        asset_id (str): Public identifier (prefix_value)
        access_url (str | Unset): Absolute http:// or https:// URL.
    """

    document_type: SubmitKycStep3BodyDocumentsItemDocumentType
    asset_id: str
    access_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_type = self.document_type.value

        asset_id = self.asset_id

        access_url = self.access_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "documentType": document_type,
                "assetId": asset_id,
            }
        )
        if access_url is not UNSET:
            field_dict["accessUrl"] = access_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_type = SubmitKycStep3BodyDocumentsItemDocumentType(
            d.pop("documentType")
        )

        asset_id = d.pop("assetId")

        access_url = d.pop("accessUrl", UNSET)

        submit_kyc_step_3_body_documents_item = cls(
            document_type=document_type,
            asset_id=asset_id,
            access_url=access_url,
        )

        submit_kyc_step_3_body_documents_item.additional_properties = d
        return submit_kyc_step_3_body_documents_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
