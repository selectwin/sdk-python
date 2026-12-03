from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateCheckoutSessionBodyInstallments")


@_attrs_define
class CreateCheckoutSessionBodyInstallments:
    """The installments of THIS session, fixed at creation: `max` narrows the range the buyer sees (it must fit the range
    your checkout template and your account allow, or the answer is 422 `checkoutSessionInstallmentsOutOfRange` with the
    allowed range in `params[0]`); `interestFreeUpTo` makes the buyer interest of your account zero up to that
    installment — you pay the fee of those installments. It never adds interest. Omitted = the range and the interest of
    your account.

        Attributes:
            max_ (int): The most installments the buyer can choose in this session (1–21; 1 = à vista only).
            interest_free_up_to (int | Unset): Up to this installment the buyer pays no interest (your account surcharge
                becomes zero); from 1 to `max`. Omitted = the interest of your account.
    """

    max_: int
    interest_free_up_to: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_ = self.max_

        interest_free_up_to = self.interest_free_up_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max": max_,
            }
        )
        if interest_free_up_to is not UNSET:
            field_dict["interestFreeUpTo"] = interest_free_up_to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_ = d.pop("max")

        interest_free_up_to = d.pop("interestFreeUpTo", UNSET)

        create_checkout_session_body_installments = cls(
            max_=max_,
            interest_free_up_to=interest_free_up_to,
        )

        create_checkout_session_body_installments.additional_properties = d
        return create_checkout_session_body_installments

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
