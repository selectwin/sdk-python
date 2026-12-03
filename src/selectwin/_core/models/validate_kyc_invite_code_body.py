from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.validate_kyc_invite_code_body_document_type import (
    ValidateKycInviteCodeBodyDocumentType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ValidateKycInviteCodeBody")


@_attrs_define
class ValidateKycInviteCodeBody:
    """
    Attributes:
        code (str): The code the seller typed — normalized on the server
        document_type (ValidateKycInviteCodeBodyDocumentType | Unset): The document type the invite should unlock
            (default `cpf`). Default: ValidateKycInviteCodeBodyDocumentType.CPF.
    """

    code: str
    document_type: ValidateKycInviteCodeBodyDocumentType | Unset = (
        ValidateKycInviteCodeBodyDocumentType.CPF
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if document_type is not UNSET:
            field_dict["documentType"] = document_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        _document_type = d.pop("documentType", UNSET)
        document_type: ValidateKycInviteCodeBodyDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = ValidateKycInviteCodeBodyDocumentType(_document_type)

        validate_kyc_invite_code_body = cls(
            code=code,
            document_type=document_type,
        )

        validate_kyc_invite_code_body.additional_properties = d
        return validate_kyc_invite_code_body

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
