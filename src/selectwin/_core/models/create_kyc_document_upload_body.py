from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_kyc_document_upload_body_content_type import (
    CreateKycDocumentUploadBodyContentType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateKycDocumentUploadBody")


@_attrs_define
class CreateKycDocumentUploadBody:
    """
    Attributes:
        filename (str): File name, with extension.
        content_type (CreateKycDocumentUploadBodyContentType): MIME type of the file: `image/png`, `image/jpeg`,
            `image/webp`, `image/gif` or `application/pdf`.
        byte_size (int | Unset): Size of the file, in bytes. When sent it is bound into the upload URL, so the upload
            cannot exceed it.
    """

    filename: str
    content_type: CreateKycDocumentUploadBodyContentType
    byte_size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        filename = self.filename

        content_type = self.content_type.value

        byte_size = self.byte_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "filename": filename,
                "contentType": content_type,
            }
        )
        if byte_size is not UNSET:
            field_dict["byteSize"] = byte_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        filename = d.pop("filename")

        content_type = CreateKycDocumentUploadBodyContentType(d.pop("contentType"))

        byte_size = d.pop("byteSize", UNSET)

        create_kyc_document_upload_body = cls(
            filename=filename,
            content_type=content_type,
            byte_size=byte_size,
        )

        create_kyc_document_upload_body.additional_properties = d
        return create_kyc_document_upload_body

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
