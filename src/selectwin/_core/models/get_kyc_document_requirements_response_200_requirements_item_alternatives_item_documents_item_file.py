from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar(
    "T",
    bound="GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile",
)


@_attrs_define
class GetKycDocumentRequirementsResponse200RequirementsItemAlternativesItemDocumentsItemFile:
    """What the file must be — the same rule the attach enforces.

    Attributes:
        max_bytes (int): Maximum size, in bytes (for every format listed).
        content_types (list[str]): Accepted MIME types.
    """

    max_bytes: int
    content_types: list[str]

    def to_dict(self) -> dict[str, Any]:
        max_bytes = self.max_bytes

        content_types = self.content_types

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "maxBytes": max_bytes,
                "contentTypes": content_types,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_bytes = d.pop("maxBytes")

        content_types = cast(list[str], d.pop("contentTypes"))

        get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_file = cls(
            max_bytes=max_bytes,
            content_types=content_types,
        )

        return get_kyc_document_requirements_response_200_requirements_item_alternatives_item_documents_item_file
