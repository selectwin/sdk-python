from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_kyc_document_upload_response_201_status import (
    CreateKycDocumentUploadResponse201Status,
)

if TYPE_CHECKING:
    from ..models.create_kyc_document_upload_response_201_upload import (
        CreateKycDocumentUploadResponse201Upload,
    )


T = TypeVar("T", bound="CreateKycDocumentUploadResponse201")


@_attrs_define
class CreateKycDocumentUploadResponse201:
    """
    Attributes:
        id (str): Public identifier (asset_/ass_…)
        status (CreateKycDocumentUploadResponse201Status): Always `pending`: the bytes have not been uploaded yet.
        key (str): Storage key of the file.
        upload (CreateKycDocumentUploadResponse201Upload): How to upload the file: one `PUT` of the bytes to `url`, with
            these headers, before it expires; then confirm the upload.
    """

    id: str
    status: CreateKycDocumentUploadResponse201Status
    key: str
    upload: CreateKycDocumentUploadResponse201Upload

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        key = self.key

        upload = self.upload.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "key": key,
                "upload": upload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_kyc_document_upload_response_201_upload import (
            CreateKycDocumentUploadResponse201Upload,
        )

        d = dict(src_dict)
        id = d.pop("id")

        status = CreateKycDocumentUploadResponse201Status(d.pop("status"))

        key = d.pop("key")

        upload = CreateKycDocumentUploadResponse201Upload.from_dict(d.pop("upload"))

        create_kyc_document_upload_response_201 = cls(
            id=id,
            status=status,
            key=key,
            upload=upload,
        )

        return create_kyc_document_upload_response_201
