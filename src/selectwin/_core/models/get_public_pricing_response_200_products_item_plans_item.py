from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_public_pricing_response_200_products_item_plans_item_interval import (
    GetPublicPricingResponse200ProductsItemPlansItemInterval,
)

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_products_item_plans_item_features import (
        GetPublicPricingResponse200ProductsItemPlansItemFeatures,
    )
    from ..models.get_public_pricing_response_200_products_item_plans_item_items_item import (
        GetPublicPricingResponse200ProductsItemPlansItemItemsItem,
    )
    from ..models.get_public_pricing_response_200_products_item_plans_item_meters_item import (
        GetPublicPricingResponse200ProductsItemPlansItemMetersItem,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200ProductsItemPlansItem")


@_attrs_define
class GetPublicPricingResponse200ProductsItemPlansItem:
    """
    Attributes:
        code (str): Plan code (stable identifier).
        name (str): Plan name.
        description (None | str): Plan description; `null` when none.
        is_default (bool): The product's INITIAL plan: every account starts on it at sign-up.
        price_cents (int): Monthly price, in cents.
        interval (GetPublicPricingResponse200ProductsItemPlansItemInterval): Always `month`.
        trial_days (int): Free trial, in days; `0` when none.
        meters (list[GetPublicPricingResponse200ProductsItemPlansItemMetersItem]): What is counted in the month and the
            allowance of each. Missing meter = no allowance.
        features (GetPublicPricingResponse200ProductsItemPlansItemFeatures): Plan features, only these keys: tier,
            maxUploadBytes, maxVideoDurationSec, monthlyDispatchQuota. `monthlyDispatchQuota` comes only on the SmartOps
            e-mail app (`zarto`): the e-mails a month at no cost; above it, only the e-mails of a paid sale go out.
        items (list[GetPublicPricingResponse200ProductsItemPlansItemItemsItem]): Bundle: one plan of each product it
            covers. Empty on the other plans.
    """

    code: str
    name: str
    description: None | str
    is_default: bool
    price_cents: int
    interval: GetPublicPricingResponse200ProductsItemPlansItemInterval
    trial_days: int
    meters: list[GetPublicPricingResponse200ProductsItemPlansItemMetersItem]
    features: GetPublicPricingResponse200ProductsItemPlansItemFeatures
    items: list[GetPublicPricingResponse200ProductsItemPlansItemItemsItem]

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        description: None | str
        description = self.description

        is_default = self.is_default

        price_cents = self.price_cents

        interval = self.interval.value

        trial_days = self.trial_days

        meters = []
        for meters_item_data in self.meters:
            meters_item = meters_item_data.to_dict()
            meters.append(meters_item)

        features = self.features.to_dict()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "description": description,
                "isDefault": is_default,
                "priceCents": price_cents,
                "interval": interval,
                "trialDays": trial_days,
                "meters": meters,
                "features": features,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_products_item_plans_item_features import (
            GetPublicPricingResponse200ProductsItemPlansItemFeatures,
        )
        from ..models.get_public_pricing_response_200_products_item_plans_item_items_item import (
            GetPublicPricingResponse200ProductsItemPlansItemItemsItem,
        )
        from ..models.get_public_pricing_response_200_products_item_plans_item_meters_item import (
            GetPublicPricingResponse200ProductsItemPlansItemMetersItem,
        )

        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        is_default = d.pop("isDefault")

        price_cents = d.pop("priceCents")

        interval = GetPublicPricingResponse200ProductsItemPlansItemInterval(
            d.pop("interval")
        )

        trial_days = d.pop("trialDays")

        meters = []
        _meters = d.pop("meters")
        for meters_item_data in _meters:
            meters_item = (
                GetPublicPricingResponse200ProductsItemPlansItemMetersItem.from_dict(
                    meters_item_data
                )
            )

            meters.append(meters_item)

        features = GetPublicPricingResponse200ProductsItemPlansItemFeatures.from_dict(
            d.pop("features")
        )

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = (
                GetPublicPricingResponse200ProductsItemPlansItemItemsItem.from_dict(
                    items_item_data
                )
            )

            items.append(items_item)

        get_public_pricing_response_200_products_item_plans_item = cls(
            code=code,
            name=name,
            description=description,
            is_default=is_default,
            price_cents=price_cents,
            interval=interval,
            trial_days=trial_days,
            meters=meters,
            features=features,
            items=items,
        )

        return get_public_pricing_response_200_products_item_plans_item
