from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_customer_put_body_document_type import (
    UpdateCustomerPutBodyDocumentType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateCustomerPutBodyDocument")


@_attrs_define
class UpdateCustomerPutBodyDocument:
    """Buyer document (CPF, CNPJ or passport). Both parts are optional: it can be sent later, or with the charge.

    Attributes:
        type_ (UpdateCustomerPutBodyDocumentType | Unset): Document type: `cpf`, `cnpj` or `passport`.
        number (str | Unset): Document number: CPF or CNPJ digits, or the passport number.
    """

    type_: UpdateCustomerPutBodyDocumentType | Unset = UNSET
    number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        number = self.number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if number is not UNSET:
            field_dict["number"] = number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: UpdateCustomerPutBodyDocumentType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = UpdateCustomerPutBodyDocumentType(_type_)

        number = d.pop("number", UNSET)

        update_customer_put_body_document = cls(
            type_=type_,
            number=number,
        )

        update_customer_put_body_document.additional_properties = d
        return update_customer_put_body_document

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
