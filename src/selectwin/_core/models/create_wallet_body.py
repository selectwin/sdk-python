from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateWalletBody")


@_attrs_define
class CreateWalletBody:
    """
    Attributes:
        name (str): Name of the bank account, for your reference.
        bank_code (str): Bank code (see `GET /v1/utils/types-of-bankaccounts`).
        routing_number (str): Branch number (agência): 4 digits, optionally followed by its check digit (`1234`,
            `1234-5`, `1234-X`).
        account_number (str): Account number with its check digit — a digit or `X` (`12345-6`, `12345-X`); without a
            hyphen, the last character is the check digit.
        primary (bool | Unset): Make this the primary payout destination.
    """

    name: str
    bank_code: str
    routing_number: str
    account_number: str
    primary: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        bank_code = self.bank_code

        routing_number = self.routing_number

        account_number = self.account_number

        primary = self.primary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "bankCode": bank_code,
                "routingNumber": routing_number,
                "accountNumber": account_number,
            }
        )
        if primary is not UNSET:
            field_dict["primary"] = primary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        bank_code = d.pop("bankCode")

        routing_number = d.pop("routingNumber")

        account_number = d.pop("accountNumber")

        primary = d.pop("primary", UNSET)

        create_wallet_body = cls(
            name=name,
            bank_code=bank_code,
            routing_number=routing_number,
            account_number=account_number,
            primary=primary,
        )

        create_wallet_body.additional_properties = d
        return create_wallet_body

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
