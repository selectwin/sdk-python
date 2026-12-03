from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_public_pricing_response_200_currency import (
    GetPublicPricingResponse200Currency,
)
from ..models.get_public_pricing_response_200_object import (
    GetPublicPricingResponse200Object,
)

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_products_item import (
        GetPublicPricingResponse200ProductsItem,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200")


@_attrs_define
class GetPublicPricingResponse200:
    """
    Attributes:
        object_ (GetPublicPricingResponse200Object): Always `publicPricing`.
        currency (GetPublicPricingResponse200Currency): Always `BRL`.
        effective_at (None | str): The last change of what this response serves (greatest updatedAt among the products
            and plans served).
        products (list[GetPublicPricingResponse200ProductsItem]): The products on sale, each with its plans.
        fees (None): The public fee table does not exist yet: always null for now — the fee is the account's own.
    """

    object_: GetPublicPricingResponse200Object
    currency: GetPublicPricingResponse200Currency
    effective_at: None | str
    products: list[GetPublicPricingResponse200ProductsItem]
    fees: None

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        currency = self.currency.value

        effective_at: None | str
        effective_at = self.effective_at

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        fees = self.fees

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "currency": currency,
                "effectiveAt": effective_at,
                "products": products,
                "fees": fees,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_products_item import (
            GetPublicPricingResponse200ProductsItem,
        )

        d = dict(src_dict)
        object_ = GetPublicPricingResponse200Object(d.pop("object"))

        currency = GetPublicPricingResponse200Currency(d.pop("currency"))

        def _parse_effective_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        effective_at = _parse_effective_at(d.pop("effectiveAt"))

        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = GetPublicPricingResponse200ProductsItem.from_dict(
                products_item_data
            )

            products.append(products_item)

        fees = d.pop("fees")

        get_public_pricing_response_200 = cls(
            object_=object_,
            currency=currency,
            effective_at=effective_at,
            products=products,
            fees=fees,
        )

        return get_public_pricing_response_200
