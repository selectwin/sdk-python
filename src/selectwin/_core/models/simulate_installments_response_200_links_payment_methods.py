from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SimulateInstallmentsResponse200LinksPaymentMethods")


@_attrs_define
class SimulateInstallmentsResponse200LinksPaymentMethods:
    """A link to a related operation.

    Attributes:
        href (str): Absolute URL of the operation.
        method (str): HTTP method of the operation.
    """

    href: str
    method: str

    def to_dict(self) -> dict[str, Any]:
        href = self.href

        method = self.method

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "href": href,
                "method": method,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        href = d.pop("href")

        method = d.pop("method")

        simulate_installments_response_200_links_payment_methods = cls(
            href=href,
            method=method,
        )

        return simulate_installments_response_200_links_payment_methods
