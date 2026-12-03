from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_transaction_body_splits_item_type import (
    CreateTransactionBodySplitsItemType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTransactionBodySplitsItem")


@_attrs_define
class CreateTransactionBodySplitsItem:
    """A share of this charge routed to another account: `recipientId` + `amountCents`, or `recipient` + `type` + `value`.

    Attributes:
        recipient_id (str | Unset): The account that receives this share (`bus_…`).
        recipient (str | Unset): Alias of `recipientId`.
        amount_cents (int | Unset): A fixed share, in cents.
        type_ (CreateTransactionBodySplitsItemType | Unset): `percentage` or `flat` (with `value`).
        value (float | Unset): The percentage (0–100) or the flat amount in reais, per `type`.
    """

    recipient_id: str | Unset = UNSET
    recipient: str | Unset = UNSET
    amount_cents: int | Unset = UNSET
    type_: CreateTransactionBodySplitsItemType | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipient_id = self.recipient_id

        recipient = self.recipient

        amount_cents = self.amount_cents

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if recipient_id is not UNSET:
            field_dict["recipientId"] = recipient_id
        if recipient is not UNSET:
            field_dict["recipient"] = recipient
        if amount_cents is not UNSET:
            field_dict["amountCents"] = amount_cents
        if type_ is not UNSET:
            field_dict["type"] = type_
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipient_id = d.pop("recipientId", UNSET)

        recipient = d.pop("recipient", UNSET)

        amount_cents = d.pop("amountCents", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: CreateTransactionBodySplitsItemType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = CreateTransactionBodySplitsItemType(_type_)

        value = d.pop("value", UNSET)

        create_transaction_body_splits_item = cls(
            recipient_id=recipient_id,
            recipient=recipient,
            amount_cents=amount_cents,
            type_=type_,
            value=value,
        )

        create_transaction_body_splits_item.additional_properties = d
        return create_transaction_body_splits_item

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
