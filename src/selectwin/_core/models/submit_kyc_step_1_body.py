from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.submit_kyc_step_1_body_document_type import SubmitKycStep1BodyDocumentType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitKycStep1Body")


@_attrs_define
class SubmitKycStep1Body:
    """
    Attributes:
        document_type (SubmitKycStep1BodyDocumentType): `cpf` (an individual) or `cnpj` (a company).
            `…/onboarding/document-types` says which are open for sign-up and which need an invite code.
        country (str): Country code (ISO 3166-1), upper-cased on the server.
        revenue (int): Declared monthly revenue, in cents (minimum 5000).
        invite_code (str | Unset): Invite code; required only when the chosen `documentType` is not open for sign-up
            (see `…/onboarding/document-types`). Normalized on the server (upper case, `A-Z0-9`); ignored otherwise. Check
            it first with `…/onboarding/invite-code/validate`.
    """

    document_type: SubmitKycStep1BodyDocumentType
    country: str
    revenue: int
    invite_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_type = self.document_type.value

        country = self.country

        revenue = self.revenue

        invite_code = self.invite_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "documentType": document_type,
                "country": country,
                "revenue": revenue,
            }
        )
        if invite_code is not UNSET:
            field_dict["inviteCode"] = invite_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document_type = SubmitKycStep1BodyDocumentType(d.pop("documentType"))

        country = d.pop("country")

        revenue = d.pop("revenue")

        invite_code = d.pop("inviteCode", UNSET)

        submit_kyc_step_1_body = cls(
            document_type=document_type,
            country=country,
            revenue=revenue,
            invite_code=invite_code,
        )

        submit_kyc_step_1_body.additional_properties = d
        return submit_kyc_step_1_body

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
