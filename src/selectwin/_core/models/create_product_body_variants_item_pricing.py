from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_product_body_variants_item_pricing_billing_frequency import (
    CreateProductBodyVariantsItemPricingBillingFrequency,
)
from ..models.create_product_body_variants_item_pricing_billing_type import (
    CreateProductBodyVariantsItemPricingBillingType,
)
from ..models.create_product_body_variants_item_pricing_schema import (
    CreateProductBodyVariantsItemPricingSchema,
)
from ..models.create_product_body_variants_item_pricing_tiers_mode import (
    CreateProductBodyVariantsItemPricingTiersMode,
)
from ..models.create_product_body_variants_item_pricing_trial_interval import (
    CreateProductBodyVariantsItemPricingTrialInterval,
)
from ..models.create_product_body_variants_item_pricing_type import (
    CreateProductBodyVariantsItemPricingType,
)
from ..models.create_product_body_variants_item_pricing_usage_aggregation import (
    CreateProductBodyVariantsItemPricingUsageAggregation,
)
from ..models.create_product_body_variants_item_pricing_usage_type import (
    CreateProductBodyVariantsItemPricingUsageType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_product_body_variants_item_pricing_tiers_item import (
        CreateProductBodyVariantsItemPricingTiersItem,
    )
    from ..models.create_product_body_variants_item_pricing_transform_quantity import (
        CreateProductBodyVariantsItemPricingTransformQuantity,
    )


T = TypeVar("T", bound="CreateProductBodyVariantsItemPricing")


@_attrs_define
class CreateProductBodyVariantsItemPricing:
    """Price and billing model of the variant.

    Attributes:
        unit_price (int | Unset): Unit price, in cents (minimum 500 for `unit`; not used by `tiered`).
        old_price (int | Unset): The price before a discount, in cents — shown struck through.
        cost_per_item (int | Unset): Your cost per unit, in cents (for your margin reports).
        currency (str | Unset): ISO 4217 currency code Default: 'BRL'.
        schema (CreateProductBodyVariantsItemPricingSchema | Unset): How the price is computed: `unit` (price ×
            quantity), `tiered` (by quantity tiers) or `package` (per block of units). Default:
            CreateProductBodyVariantsItemPricingSchema.UNIT.
        type_ (CreateProductBodyVariantsItemPricingType | Unset): `oneTime` (a sale) or `recurring` (a subscription
            plan). Default: CreateProductBodyVariantsItemPricingType.ONETIME.
        days_trial (int | Unset): Free-trial length of a recurring plan, in days.
        billing_type (CreateProductBodyVariantsItemPricingBillingType | Unset): When a cycle is charged: `prepaid` (at
            the start), `postpaid` (at the end) or `exactday` (on `billingExactDay`).
        billing_frequency (CreateProductBodyVariantsItemPricingBillingFrequency | Unset): Billing interval unit.
        billing_frequency_count (int | Unset): How many `billingFrequency` units per cycle.
        billing_exact_day (int | Unset): Day of the month the cycle is charged (`billingType=exactday`).
        cycles (int | None | Unset): Number of cycles before the subscription ends; `null` = until canceled.
        trial_interval (CreateProductBodyVariantsItemPricingTrialInterval | Unset): Unit of the trial length.
        trial_interval_count (int | Unset): Trial length, in `trialInterval` units.
        tiers_mode (CreateProductBodyVariantsItemPricingTiersMode | Unset): `graduated`: each tier prices its own units;
            `volume`: the tier reached prices all the units.
        tiers (list[CreateProductBodyVariantsItemPricingTiersItem] | Unset): The price tiers (`schema=tiered`), in
            ascending order of `upTo`.
        transform_quantity (CreateProductBodyVariantsItemPricingTransformQuantity | Unset): For `schema=package`: how
            many units make one block, and how a partial block is rounded.
        usage_type (CreateProductBodyVariantsItemPricingUsageType | Unset): `licensed` (a fixed quantity) or `metered`
            (charged by the usage you report). Default: CreateProductBodyVariantsItemPricingUsageType.LICENSED.
        usage_aggregation (CreateProductBodyVariantsItemPricingUsageAggregation | Unset): How the usage records of a
            cycle are aggregated: `sum`, `max`, `lastDuringPeriod` or `lastEver`.
        meter_event_name (str | Unset): Name of the usage meter you report to (`metered` only).
        renewal_shipping (bool | Unset): Recurring plans: charge the shipping quoted at the checkout on EVERY renewal
            (default `true`).
        renewal_method_discount (bool | Unset): Recurring plans: extend the payment-method discount of the checkout to
            the renewals charged by the same method (default `false`).
    """

    unit_price: int | Unset = UNSET
    old_price: int | Unset = UNSET
    cost_per_item: int | Unset = UNSET
    currency: str | Unset = "BRL"
    schema: CreateProductBodyVariantsItemPricingSchema | Unset = (
        CreateProductBodyVariantsItemPricingSchema.UNIT
    )
    type_: CreateProductBodyVariantsItemPricingType | Unset = (
        CreateProductBodyVariantsItemPricingType.ONETIME
    )
    days_trial: int | Unset = UNSET
    billing_type: CreateProductBodyVariantsItemPricingBillingType | Unset = UNSET
    billing_frequency: CreateProductBodyVariantsItemPricingBillingFrequency | Unset = (
        UNSET
    )
    billing_frequency_count: int | Unset = UNSET
    billing_exact_day: int | Unset = UNSET
    cycles: int | None | Unset = UNSET
    trial_interval: CreateProductBodyVariantsItemPricingTrialInterval | Unset = UNSET
    trial_interval_count: int | Unset = UNSET
    tiers_mode: CreateProductBodyVariantsItemPricingTiersMode | Unset = UNSET
    tiers: list[CreateProductBodyVariantsItemPricingTiersItem] | Unset = UNSET
    transform_quantity: (
        CreateProductBodyVariantsItemPricingTransformQuantity | Unset
    ) = UNSET
    usage_type: CreateProductBodyVariantsItemPricingUsageType | Unset = (
        CreateProductBodyVariantsItemPricingUsageType.LICENSED
    )
    usage_aggregation: CreateProductBodyVariantsItemPricingUsageAggregation | Unset = (
        UNSET
    )
    meter_event_name: str | Unset = UNSET
    renewal_shipping: bool | Unset = UNSET
    renewal_method_discount: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        unit_price = self.unit_price

        old_price = self.old_price

        cost_per_item = self.cost_per_item

        currency = self.currency

        schema: str | Unset = UNSET
        if not isinstance(self.schema, Unset):
            schema = self.schema.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        days_trial = self.days_trial

        billing_type: str | Unset = UNSET
        if not isinstance(self.billing_type, Unset):
            billing_type = self.billing_type.value

        billing_frequency: str | Unset = UNSET
        if not isinstance(self.billing_frequency, Unset):
            billing_frequency = self.billing_frequency.value

        billing_frequency_count = self.billing_frequency_count

        billing_exact_day = self.billing_exact_day

        cycles: int | None | Unset
        if isinstance(self.cycles, Unset):
            cycles = UNSET
        else:
            cycles = self.cycles

        trial_interval: str | Unset = UNSET
        if not isinstance(self.trial_interval, Unset):
            trial_interval = self.trial_interval.value

        trial_interval_count = self.trial_interval_count

        tiers_mode: str | Unset = UNSET
        if not isinstance(self.tiers_mode, Unset):
            tiers_mode = self.tiers_mode.value

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        transform_quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.transform_quantity, Unset):
            transform_quantity = self.transform_quantity.to_dict()

        usage_type: str | Unset = UNSET
        if not isinstance(self.usage_type, Unset):
            usage_type = self.usage_type.value

        usage_aggregation: str | Unset = UNSET
        if not isinstance(self.usage_aggregation, Unset):
            usage_aggregation = self.usage_aggregation.value

        meter_event_name = self.meter_event_name

        renewal_shipping = self.renewal_shipping

        renewal_method_discount = self.renewal_method_discount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if old_price is not UNSET:
            field_dict["oldPrice"] = old_price
        if cost_per_item is not UNSET:
            field_dict["costPerItem"] = cost_per_item
        if currency is not UNSET:
            field_dict["currency"] = currency
        if schema is not UNSET:
            field_dict["schema"] = schema
        if type_ is not UNSET:
            field_dict["type"] = type_
        if days_trial is not UNSET:
            field_dict["daysTrial"] = days_trial
        if billing_type is not UNSET:
            field_dict["billingType"] = billing_type
        if billing_frequency is not UNSET:
            field_dict["billingFrequency"] = billing_frequency
        if billing_frequency_count is not UNSET:
            field_dict["billingFrequencyCount"] = billing_frequency_count
        if billing_exact_day is not UNSET:
            field_dict["billingExactDay"] = billing_exact_day
        if cycles is not UNSET:
            field_dict["cycles"] = cycles
        if trial_interval is not UNSET:
            field_dict["trialInterval"] = trial_interval
        if trial_interval_count is not UNSET:
            field_dict["trialIntervalCount"] = trial_interval_count
        if tiers_mode is not UNSET:
            field_dict["tiersMode"] = tiers_mode
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if transform_quantity is not UNSET:
            field_dict["transformQuantity"] = transform_quantity
        if usage_type is not UNSET:
            field_dict["usageType"] = usage_type
        if usage_aggregation is not UNSET:
            field_dict["usageAggregation"] = usage_aggregation
        if meter_event_name is not UNSET:
            field_dict["meterEventName"] = meter_event_name
        if renewal_shipping is not UNSET:
            field_dict["renewalShipping"] = renewal_shipping
        if renewal_method_discount is not UNSET:
            field_dict["renewalMethodDiscount"] = renewal_method_discount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_product_body_variants_item_pricing_tiers_item import (
            CreateProductBodyVariantsItemPricingTiersItem,
        )
        from ..models.create_product_body_variants_item_pricing_transform_quantity import (
            CreateProductBodyVariantsItemPricingTransformQuantity,
        )

        d = dict(src_dict)
        unit_price = d.pop("unitPrice", UNSET)

        old_price = d.pop("oldPrice", UNSET)

        cost_per_item = d.pop("costPerItem", UNSET)

        currency = d.pop("currency", UNSET)

        _schema = d.pop("schema", UNSET)
        schema: CreateProductBodyVariantsItemPricingSchema | Unset
        if isinstance(_schema, Unset):
            schema = UNSET
        else:
            schema = CreateProductBodyVariantsItemPricingSchema(_schema)

        _type_ = d.pop("type", UNSET)
        type_: CreateProductBodyVariantsItemPricingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = CreateProductBodyVariantsItemPricingType(_type_)

        days_trial = d.pop("daysTrial", UNSET)

        _billing_type = d.pop("billingType", UNSET)
        billing_type: CreateProductBodyVariantsItemPricingBillingType | Unset
        if isinstance(_billing_type, Unset):
            billing_type = UNSET
        else:
            billing_type = CreateProductBodyVariantsItemPricingBillingType(
                _billing_type
            )

        _billing_frequency = d.pop("billingFrequency", UNSET)
        billing_frequency: CreateProductBodyVariantsItemPricingBillingFrequency | Unset
        if isinstance(_billing_frequency, Unset):
            billing_frequency = UNSET
        else:
            billing_frequency = CreateProductBodyVariantsItemPricingBillingFrequency(
                _billing_frequency
            )

        billing_frequency_count = d.pop("billingFrequencyCount", UNSET)

        billing_exact_day = d.pop("billingExactDay", UNSET)

        def _parse_cycles(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cycles = _parse_cycles(d.pop("cycles", UNSET))

        _trial_interval = d.pop("trialInterval", UNSET)
        trial_interval: CreateProductBodyVariantsItemPricingTrialInterval | Unset
        if isinstance(_trial_interval, Unset):
            trial_interval = UNSET
        else:
            trial_interval = CreateProductBodyVariantsItemPricingTrialInterval(
                _trial_interval
            )

        trial_interval_count = d.pop("trialIntervalCount", UNSET)

        _tiers_mode = d.pop("tiersMode", UNSET)
        tiers_mode: CreateProductBodyVariantsItemPricingTiersMode | Unset
        if isinstance(_tiers_mode, Unset):
            tiers_mode = UNSET
        else:
            tiers_mode = CreateProductBodyVariantsItemPricingTiersMode(_tiers_mode)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[CreateProductBodyVariantsItemPricingTiersItem] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = CreateProductBodyVariantsItemPricingTiersItem.from_dict(
                    tiers_item_data
                )

                tiers.append(tiers_item)

        _transform_quantity = d.pop("transformQuantity", UNSET)
        transform_quantity: (
            CreateProductBodyVariantsItemPricingTransformQuantity | Unset
        )
        if isinstance(_transform_quantity, Unset):
            transform_quantity = UNSET
        else:
            transform_quantity = (
                CreateProductBodyVariantsItemPricingTransformQuantity.from_dict(
                    _transform_quantity
                )
            )

        _usage_type = d.pop("usageType", UNSET)
        usage_type: CreateProductBodyVariantsItemPricingUsageType | Unset
        if isinstance(_usage_type, Unset):
            usage_type = UNSET
        else:
            usage_type = CreateProductBodyVariantsItemPricingUsageType(_usage_type)

        _usage_aggregation = d.pop("usageAggregation", UNSET)
        usage_aggregation: CreateProductBodyVariantsItemPricingUsageAggregation | Unset
        if isinstance(_usage_aggregation, Unset):
            usage_aggregation = UNSET
        else:
            usage_aggregation = CreateProductBodyVariantsItemPricingUsageAggregation(
                _usage_aggregation
            )

        meter_event_name = d.pop("meterEventName", UNSET)

        renewal_shipping = d.pop("renewalShipping", UNSET)

        renewal_method_discount = d.pop("renewalMethodDiscount", UNSET)

        create_product_body_variants_item_pricing = cls(
            unit_price=unit_price,
            old_price=old_price,
            cost_per_item=cost_per_item,
            currency=currency,
            schema=schema,
            type_=type_,
            days_trial=days_trial,
            billing_type=billing_type,
            billing_frequency=billing_frequency,
            billing_frequency_count=billing_frequency_count,
            billing_exact_day=billing_exact_day,
            cycles=cycles,
            trial_interval=trial_interval,
            trial_interval_count=trial_interval_count,
            tiers_mode=tiers_mode,
            tiers=tiers,
            transform_quantity=transform_quantity,
            usage_type=usage_type,
            usage_aggregation=usage_aggregation,
            meter_event_name=meter_event_name,
            renewal_shipping=renewal_shipping,
            renewal_method_discount=renewal_method_discount,
        )

        create_product_body_variants_item_pricing.additional_properties = d
        return create_product_body_variants_item_pricing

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
