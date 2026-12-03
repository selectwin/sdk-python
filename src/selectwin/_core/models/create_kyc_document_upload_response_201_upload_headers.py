from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateKycDocumentUploadResponse201UploadHeaders")


@_attrs_define
class CreateKycDocumentUploadResponse201UploadHeaders:
    """Headers the `PUT` must carry.

    Attributes:
        content_type (str): The MIME type the upload must declare (the `contentType` sent).
    """

    content_type: str

    def to_dict(self) -> dict[str, Any]:
        content_type = self.content_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "Content-Type": content_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        content_type = d.pop("Content-Type")

        create_kyc_document_upload_response_201_upload_headers = cls(
            content_type=content_type,
        )

        return create_kyc_document_upload_response_201_upload_headers
