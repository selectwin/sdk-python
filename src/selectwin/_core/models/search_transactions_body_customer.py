from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SearchTransactionsBodyCustomer")


@_attrs_define
class SearchTransactionsBodyCustomer:
    """Who bought: the charges of a buyer that matches ANY of these (e-mail OR document OR phone). At least one.

    Attributes:
        email (str | Unset): The buyer's e-mail (compared without case).
        document (str | Unset): The buyer's document: CPF or CNPJ, digits only.
        phone (str | Unset): The buyer's phone, digits only, with the country code (e.g. `5511988887777`).
    """

    email: str | Unset = UNSET
    document: str | Unset = UNSET
    phone: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        document = self.document

        phone = self.phone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if email is not UNSET:
            field_dict["email"] = email
        if document is not UNSET:
            field_dict["document"] = document
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email", UNSET)

        document = d.pop("document", UNSET)

        phone = d.pop("phone", UNSET)

        search_transactions_body_customer = cls(
            email=email,
            document=document,
            phone=phone,
        )

        search_transactions_body_customer.additional_properties = d
        return search_transactions_body_customer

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
