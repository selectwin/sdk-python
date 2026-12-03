from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_subscription_body_customer_document_type import (
    CreateSubscriptionBodyCustomerDocumentType,
)

T = TypeVar("T", bound="CreateSubscriptionBodyCustomerDocument")


@_attrs_define
class CreateSubscriptionBodyCustomerDocument:
    """Buyer document.

    Attributes:
        type_ (CreateSubscriptionBodyCustomerDocumentType): Document type: `cpf`, `cnpj` or `passport`.
        number (str): Document number: CPF or CNPJ digits, or the passport number.
    """

    type_: CreateSubscriptionBodyCustomerDocumentType
    number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        number = self.number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "number": number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = CreateSubscriptionBodyCustomerDocumentType(d.pop("type"))

        number = d.pop("number")

        create_subscription_body_customer_document = cls(
            type_=type_,
            number=number,
        )

        create_subscription_body_customer_document.additional_properties = d
        return create_subscription_body_customer_document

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
