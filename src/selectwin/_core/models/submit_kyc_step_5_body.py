from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitKycStep5Body")


@_attrs_define
class SubmitKycStep5Body:
    """
    Attributes:
        bank_code (str): Bank code (COMPE), digits only.
        account_number (str): Account number with its check digit — a digit or `X` (`12345-6`, `12345-X`); without a
            hyphen, the last character is the check digit.
        routing_number (str): Branch number (agência): 4 digits, optionally followed by its check digit (`1234`,
            `1234-5`, `1234-X`).
    """

    bank_code: str
    account_number: str
    routing_number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bank_code = self.bank_code

        account_number = self.account_number

        routing_number = self.routing_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bankCode": bank_code,
                "accountNumber": account_number,
                "routingNumber": routing_number,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bank_code = d.pop("bankCode")

        account_number = d.pop("accountNumber")

        routing_number = d.pop("routingNumber")

        submit_kyc_step_5_body = cls(
            bank_code=bank_code,
            account_number=account_number,
            routing_number=routing_number,
        )

        submit_kyc_step_5_body.additional_properties = d
        return submit_kyc_step_5_body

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
