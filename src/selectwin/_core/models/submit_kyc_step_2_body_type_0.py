from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_kyc_step_2_body_type_0_address import (
        SubmitKycStep2BodyType0Address,
    )
    from ..models.submit_kyc_step_2_body_type_0_owner import (
        SubmitKycStep2BodyType0Owner,
    )
    from ..models.submit_kyc_step_2_body_type_0_phone import (
        SubmitKycStep2BodyType0Phone,
    )


T = TypeVar("T", bound="SubmitKycStep2BodyType0")


@_attrs_define
class SubmitKycStep2BodyType0:
    """A company (`documentType: cnpj` in step 1).

    Attributes:
        legal_business_name (str): Registered legal name (razão social).
        document (str): Document number: CPF or CNPJ digits (a mask is accepted), or the passport number.
        address (SubmitKycStep2BodyType0Address): Registered address of the company.
        phone (SubmitKycStep2BodyType0Phone): Contact phone of the company.
        owner (SubmitKycStep2BodyType0Owner): The legal representative of the company.
        company_name (str | Unset): Trade name (nome fantasia); defaults to `legalBusinessName`.
    """

    legal_business_name: str
    document: str
    address: SubmitKycStep2BodyType0Address
    phone: SubmitKycStep2BodyType0Phone
    owner: SubmitKycStep2BodyType0Owner
    company_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        legal_business_name = self.legal_business_name

        document = self.document

        address = self.address.to_dict()

        phone = self.phone.to_dict()

        owner = self.owner.to_dict()

        company_name = self.company_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "legalBusinessName": legal_business_name,
                "document": document,
                "address": address,
                "phone": phone,
                "owner": owner,
            }
        )
        if company_name is not UNSET:
            field_dict["companyName"] = company_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_2_body_type_0_address import (
            SubmitKycStep2BodyType0Address,
        )
        from ..models.submit_kyc_step_2_body_type_0_owner import (
            SubmitKycStep2BodyType0Owner,
        )
        from ..models.submit_kyc_step_2_body_type_0_phone import (
            SubmitKycStep2BodyType0Phone,
        )

        d = dict(src_dict)
        legal_business_name = d.pop("legalBusinessName")

        document = d.pop("document")

        address = SubmitKycStep2BodyType0Address.from_dict(d.pop("address"))

        phone = SubmitKycStep2BodyType0Phone.from_dict(d.pop("phone"))

        owner = SubmitKycStep2BodyType0Owner.from_dict(d.pop("owner"))

        company_name = d.pop("companyName", UNSET)

        submit_kyc_step_2_body_type_0 = cls(
            legal_business_name=legal_business_name,
            document=document,
            address=address,
            phone=phone,
            owner=owner,
            company_name=company_name,
        )

        submit_kyc_step_2_body_type_0.additional_properties = d
        return submit_kyc_step_2_body_type_0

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
