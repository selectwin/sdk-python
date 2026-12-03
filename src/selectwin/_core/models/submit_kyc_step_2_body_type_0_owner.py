from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_kyc_step_2_body_type_0_owner_address import (
        SubmitKycStep2BodyType0OwnerAddress,
    )
    from ..models.submit_kyc_step_2_body_type_0_owner_phone import (
        SubmitKycStep2BodyType0OwnerPhone,
    )


T = TypeVar("T", bound="SubmitKycStep2BodyType0Owner")


@_attrs_define
class SubmitKycStep2BodyType0Owner:
    """The legal representative of the company.

    Attributes:
        first_name (str): First name.
        last_name (str): Last name.
        document (str): Document number: CPF or CNPJ digits (a mask is accepted), or the passport number.
        birth_date (str): Calendar date, `YYYY-MM-DD`.
        phone (SubmitKycStep2BodyType0OwnerPhone): Phone of the representative.
        address (SubmitKycStep2BodyType0OwnerAddress | Unset): Address of the representative.
        position (str | Unset): Role of the representative in the company (e.g. managing partner).
        nacionality (str | Unset): Nationality of the representative (default `BR`). The name keeps its historical
            spelling.
        is_politically_exposed (bool | Unset): Whether the legal representative is a politically exposed person (PEP).
    """

    first_name: str
    last_name: str
    document: str
    birth_date: str
    phone: SubmitKycStep2BodyType0OwnerPhone
    address: SubmitKycStep2BodyType0OwnerAddress | Unset = UNSET
    position: str | Unset = UNSET
    nacionality: str | Unset = UNSET
    is_politically_exposed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        document = self.document

        birth_date = self.birth_date

        phone = self.phone.to_dict()

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        position = self.position

        nacionality = self.nacionality

        is_politically_exposed = self.is_politically_exposed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "firstName": first_name,
                "lastName": last_name,
                "document": document,
                "birthDate": birth_date,
                "phone": phone,
            }
        )
        if address is not UNSET:
            field_dict["address"] = address
        if position is not UNSET:
            field_dict["position"] = position
        if nacionality is not UNSET:
            field_dict["nacionality"] = nacionality
        if is_politically_exposed is not UNSET:
            field_dict["isPoliticallyExposed"] = is_politically_exposed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_2_body_type_0_owner_address import (
            SubmitKycStep2BodyType0OwnerAddress,
        )
        from ..models.submit_kyc_step_2_body_type_0_owner_phone import (
            SubmitKycStep2BodyType0OwnerPhone,
        )

        d = dict(src_dict)
        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        document = d.pop("document")

        birth_date = d.pop("birthDate")

        phone = SubmitKycStep2BodyType0OwnerPhone.from_dict(d.pop("phone"))

        _address = d.pop("address", UNSET)
        address: SubmitKycStep2BodyType0OwnerAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = SubmitKycStep2BodyType0OwnerAddress.from_dict(_address)

        position = d.pop("position", UNSET)

        nacionality = d.pop("nacionality", UNSET)

        is_politically_exposed = d.pop("isPoliticallyExposed", UNSET)

        submit_kyc_step_2_body_type_0_owner = cls(
            first_name=first_name,
            last_name=last_name,
            document=document,
            birth_date=birth_date,
            phone=phone,
            address=address,
            position=position,
            nacionality=nacionality,
            is_politically_exposed=is_politically_exposed,
        )

        submit_kyc_step_2_body_type_0_owner.additional_properties = d
        return submit_kyc_step_2_body_type_0_owner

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
