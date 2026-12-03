from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.create_transaction_body_billing_address import (
        CreateTransactionBodyBillingAddress,
    )


T = TypeVar("T", bound="CreateTransactionBodyBilling")


@_attrs_define
class CreateTransactionBodyBilling:
    """Billing block: the payer address.

    **Rule:** Required when `payment.method=billet` (payer address): `billing.address.id` (saved) or an inline address
    with postcode + street + number.

        Attributes:
            address (CreateTransactionBodyBillingAddress): Payer address: a saved address (`id`) or inline fields
                (`postcode`, `street` and `number` at least). Required for boleto; stored as a snapshot for the other methods.
    """

    address: CreateTransactionBodyBillingAddress
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address = self.address.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_billing_address import (
            CreateTransactionBodyBillingAddress,
        )

        d = dict(src_dict)
        address = CreateTransactionBodyBillingAddress.from_dict(d.pop("address"))

        create_transaction_body_billing = cls(
            address=address,
        )

        create_transaction_body_billing.additional_properties = d
        return create_transaction_body_billing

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
