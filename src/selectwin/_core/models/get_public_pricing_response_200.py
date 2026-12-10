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
    from ..models.get_public_pricing_response_200_fees_type_0 import (
        GetPublicPricingResponse200FeesType0,
    )
    from ..models.get_public_pricing_response_200_installment_interest import (
        GetPublicPricingResponse200InstallmentInterest,
    )
    from ..models.get_public_pricing_response_200_products_item import (
        GetPublicPricingResponse200ProductsItem,
    )
    from ..models.get_public_pricing_response_200_usage import (
        GetPublicPricingResponse200Usage,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200")


@_attrs_define
class GetPublicPricingResponse200:
    """
    Attributes:
        object_ (GetPublicPricingResponse200Object): Always `publicPricing`.
        currency (GetPublicPricingResponse200Currency): Always `BRL`.
        effective_at (None | str): The last change of anything this response serves: the products and plans, the
            Standard Plan fees, the usage prices and the default installment interest. `null` when that date is not known.
        products (list[GetPublicPricingResponse200ProductsItem]): The products on sale, each with its plans.
        fees (GetPublicPricingResponse200FeesType0 | None): The Standard Plan: Selectwin's public fee table, with the
            names and units of the account's `GET /v1/companies/fees`: an account approved on it reads the same numbers
            there (all but `chargebackFee`, which that read does not carry). Percent in % (`3.99` = 3.99%), money in cents.
            `null` while the Standard Plan is not in the catalog.
        usage (GetPublicPricingResponse200Usage): The usage prices of the platform, the same for every account.
        installment_interest (GetPublicPricingResponse200InstallmentInterest): The installment interest the buyer pays
            on a credit card sale while the store has not chosen its own (in the panel, the store turns it off or sets its
            own monthly rates). The same for every account: Selectwin's default, by the PRICE table, with the total rounded
            up to the cent.
    """

    object_: GetPublicPricingResponse200Object
    currency: GetPublicPricingResponse200Currency
    effective_at: None | str
    products: list[GetPublicPricingResponse200ProductsItem]
    fees: GetPublicPricingResponse200FeesType0 | None
    usage: GetPublicPricingResponse200Usage
    installment_interest: GetPublicPricingResponse200InstallmentInterest

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_public_pricing_response_200_fees_type_0 import (
            GetPublicPricingResponse200FeesType0,
        )

        object_ = self.object_.value

        currency = self.currency.value

        effective_at: None | str
        effective_at = self.effective_at

        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        fees: dict[str, Any] | None
        if isinstance(self.fees, GetPublicPricingResponse200FeesType0):
            fees = self.fees.to_dict()
        else:
            fees = self.fees

        usage = self.usage.to_dict()

        installment_interest = self.installment_interest.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "currency": currency,
                "effectiveAt": effective_at,
                "products": products,
                "fees": fees,
                "usage": usage,
                "installmentInterest": installment_interest,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_fees_type_0 import (
            GetPublicPricingResponse200FeesType0,
        )
        from ..models.get_public_pricing_response_200_installment_interest import (
            GetPublicPricingResponse200InstallmentInterest,
        )
        from ..models.get_public_pricing_response_200_products_item import (
            GetPublicPricingResponse200ProductsItem,
        )
        from ..models.get_public_pricing_response_200_usage import (
            GetPublicPricingResponse200Usage,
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

        def _parse_fees(data: object) -> GetPublicPricingResponse200FeesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fees_type_0 = GetPublicPricingResponse200FeesType0.from_dict(data)

                return fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetPublicPricingResponse200FeesType0 | None, data)

        fees = _parse_fees(d.pop("fees"))

        usage = GetPublicPricingResponse200Usage.from_dict(d.pop("usage"))

        installment_interest = GetPublicPricingResponse200InstallmentInterest.from_dict(
            d.pop("installmentInterest")
        )

        get_public_pricing_response_200 = cls(
            object_=object_,
            currency=currency,
            effective_at=effective_at,
            products=products,
            fees=fees,
            usage=usage,
            installment_interest=installment_interest,
        )

        return get_public_pricing_response_200
