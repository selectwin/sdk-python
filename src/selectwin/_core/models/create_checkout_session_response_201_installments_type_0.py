from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateCheckoutSessionResponse201InstallmentsType0")


@_attrs_define
class CreateCheckoutSessionResponse201InstallmentsType0:
    """
    Attributes:
        max_ (int): The most installments the buyer can choose in this session.
        interest_free_up_to (int | None): Up to this installment the buyer pays no interest; `null` = the interest of
            your account.
    """

    max_: int
    interest_free_up_to: int | None

    def to_dict(self) -> dict[str, Any]:
        max_ = self.max_

        interest_free_up_to: int | None
        interest_free_up_to = self.interest_free_up_to

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "max": max_,
                "interestFreeUpTo": interest_free_up_to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_ = d.pop("max")

        def _parse_interest_free_up_to(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        interest_free_up_to = _parse_interest_free_up_to(d.pop("interestFreeUpTo"))

        create_checkout_session_response_201_installments_type_0 = cls(
            max_=max_,
            interest_free_up_to=interest_free_up_to,
        )

        return create_checkout_session_response_201_installments_type_0
