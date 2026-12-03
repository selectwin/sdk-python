from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_kyc_step_2_body_type_1_address import (
        SubmitKycStep2BodyType1Address,
    )
    from ..models.submit_kyc_step_2_body_type_1_phone import (
        SubmitKycStep2BodyType1Phone,
    )


T = TypeVar("T", bound="SubmitKycStep2BodyType1")


@_attrs_define
class SubmitKycStep2BodyType1:
    """An individual (`documentType: cpf` in step 1).

    Attributes:
        first_name (str): First name, as in the document.
        last_name (str): Last name, as in the document.
        birth_date (str): Calendar date, `YYYY-MM-DD`.
        document (str): Document number: CPF or CNPJ digits (a mask is accepted), or the passport number.
        address (SubmitKycStep2BodyType1Address): Residential address.
        phone (SubmitKycStep2BodyType1Phone): Contact phone.
        is_politically_exposed (bool | Unset): Whether the holder is a politically exposed person (PEP).
        website (str | Unset): Absolute http:// or https:// URL.
        position (str | Unset): Occupation.
        nacionality (str | Unset): Nationality (default `BR`). The name keeps its historical spelling.
    """

    first_name: str
    last_name: str
    birth_date: str
    document: str
    address: SubmitKycStep2BodyType1Address
    phone: SubmitKycStep2BodyType1Phone
    is_politically_exposed: bool | Unset = UNSET
    website: str | Unset = UNSET
    position: str | Unset = UNSET
    nacionality: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_name = self.first_name

        last_name = self.last_name

        birth_date = self.birth_date

        document = self.document

        address = self.address.to_dict()

        phone = self.phone.to_dict()

        is_politically_exposed = self.is_politically_exposed

        website = self.website

        position = self.position

        nacionality = self.nacionality

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "firstName": first_name,
                "lastName": last_name,
                "birthDate": birth_date,
                "document": document,
                "address": address,
                "phone": phone,
            }
        )
        if is_politically_exposed is not UNSET:
            field_dict["isPoliticallyExposed"] = is_politically_exposed
        if website is not UNSET:
            field_dict["website"] = website
        if position is not UNSET:
            field_dict["position"] = position
        if nacionality is not UNSET:
            field_dict["nacionality"] = nacionality

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_kyc_step_2_body_type_1_address import (
            SubmitKycStep2BodyType1Address,
        )
        from ..models.submit_kyc_step_2_body_type_1_phone import (
            SubmitKycStep2BodyType1Phone,
        )

        d = dict(src_dict)
        first_name = d.pop("firstName")

        last_name = d.pop("lastName")

        birth_date = d.pop("birthDate")

        document = d.pop("document")

        address = SubmitKycStep2BodyType1Address.from_dict(d.pop("address"))

        phone = SubmitKycStep2BodyType1Phone.from_dict(d.pop("phone"))

        is_politically_exposed = d.pop("isPoliticallyExposed", UNSET)

        website = d.pop("website", UNSET)

        position = d.pop("position", UNSET)

        nacionality = d.pop("nacionality", UNSET)

        submit_kyc_step_2_body_type_1 = cls(
            first_name=first_name,
            last_name=last_name,
            birth_date=birth_date,
            document=document,
            address=address,
            phone=phone,
            is_politically_exposed=is_politically_exposed,
            website=website,
            position=position,
            nacionality=nacionality,
        )

        submit_kyc_step_2_body_type_1.additional_properties = d
        return submit_kyc_step_2_body_type_1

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
