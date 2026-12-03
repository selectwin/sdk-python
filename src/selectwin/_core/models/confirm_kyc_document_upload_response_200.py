from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.confirm_kyc_document_upload_response_200_status import (
    ConfirmKycDocumentUploadResponse200Status,
)

T = TypeVar("T", bound="ConfirmKycDocumentUploadResponse200")


@_attrs_define
class ConfirmKycDocumentUploadResponse200:
    """
    Attributes:
        id (str): Public identifier (asset_/ass_…)
        status (ConfirmKycDocumentUploadResponse200Status): `pending` until the upload is confirmed; `ready` after.
        kind (str): What the file is for.
        confidential (bool): Whether the file is private.
        filename (None | str): File name; `null` when unknown.
        content_type (None | str): MIME type; `null` while pending.
        byte_size (int | None): Size, in bytes; `null` while pending.
        url (None | str): Where to read it: the CDN URL (public) or a short-lived signed URL (confidential); `null`
            while pending.
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    id: str
    status: ConfirmKycDocumentUploadResponse200Status
    kind: str
    confidential: bool
    filename: None | str
    content_type: None | str
    byte_size: int | None
    url: None | str
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        kind = self.kind

        confidential = self.confidential

        filename: None | str
        filename = self.filename

        content_type: None | str
        content_type = self.content_type

        byte_size: int | None
        byte_size = self.byte_size

        url: None | str
        url = self.url

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "kind": kind,
                "confidential": confidential,
                "filename": filename,
                "contentType": content_type,
                "byteSize": byte_size,
                "url": url,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = ConfirmKycDocumentUploadResponse200Status(d.pop("status"))

        kind = d.pop("kind")

        confidential = d.pop("confidential")

        def _parse_filename(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filename = _parse_filename(d.pop("filename"))

        def _parse_content_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        content_type = _parse_content_type(d.pop("contentType"))

        def _parse_byte_size(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        byte_size = _parse_byte_size(d.pop("byteSize"))

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        created_at = d.pop("createdAt")

        confirm_kyc_document_upload_response_200 = cls(
            id=id,
            status=status,
            kind=kind,
            confidential=confidential,
            filename=filename,
            content_type=content_type,
            byte_size=byte_size,
            url=url,
            created_at=created_at,
        )

        return confirm_kyc_document_upload_response_200
