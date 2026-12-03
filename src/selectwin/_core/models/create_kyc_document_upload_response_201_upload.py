from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_kyc_document_upload_response_201_upload_method import (
    CreateKycDocumentUploadResponse201UploadMethod,
)

if TYPE_CHECKING:
    from ..models.create_kyc_document_upload_response_201_upload_headers import (
        CreateKycDocumentUploadResponse201UploadHeaders,
    )


T = TypeVar("T", bound="CreateKycDocumentUploadResponse201Upload")


@_attrs_define
class CreateKycDocumentUploadResponse201Upload:
    """How to upload the file: one `PUT` of the bytes to `url`, with these headers, before it expires; then confirm the
    upload.

        Attributes:
            url (str): Presigned URL to `PUT` the bytes to.
            method (CreateKycDocumentUploadResponse201UploadMethod): Always `PUT`.
            headers (CreateKycDocumentUploadResponse201UploadHeaders): Headers the `PUT` must carry.
            expires_in_seconds (int): How long the URL stays valid, in seconds.
    """

    url: str
    method: CreateKycDocumentUploadResponse201UploadMethod
    headers: CreateKycDocumentUploadResponse201UploadHeaders
    expires_in_seconds: int

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        method = self.method.value

        headers = self.headers.to_dict()

        expires_in_seconds = self.expires_in_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
                "method": method,
                "headers": headers,
                "expiresInSeconds": expires_in_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_kyc_document_upload_response_201_upload_headers import (
            CreateKycDocumentUploadResponse201UploadHeaders,
        )

        d = dict(src_dict)
        url = d.pop("url")

        method = CreateKycDocumentUploadResponse201UploadMethod(d.pop("method"))

        headers = CreateKycDocumentUploadResponse201UploadHeaders.from_dict(
            d.pop("headers")
        )

        expires_in_seconds = d.pop("expiresInSeconds")

        create_kyc_document_upload_response_201_upload = cls(
            url=url,
            method=method,
            headers=headers,
            expires_in_seconds=expires_in_seconds,
        )

        return create_kyc_document_upload_response_201_upload
