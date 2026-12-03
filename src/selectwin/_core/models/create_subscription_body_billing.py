from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_subscription_body_billing_frequency import (
    CreateSubscriptionBodyBillingFrequency,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_subscription_body_billing_address import (
        CreateSubscriptionBodyBillingAddress,
    )
    from ..models.create_subscription_body_billing_free_trial import (
        CreateSubscriptionBodyBillingFreeTrial,
    )


T = TypeVar("T", bound="CreateSubscriptionBodyBilling")


@_attrs_define
class CreateSubscriptionBodyBilling:
    """Billing schedule and payer address. The recurring amount is never here: it comes from the catalog variants.

    Attributes:
        frequency (CreateSubscriptionBodyBillingFrequency | Unset): Billing interval unit. Default:
            CreateSubscriptionBodyBillingFrequency.MONTHLY.
        frequency_count (int | Unset): How many units per cycle (e.g. `monthly` × 3 = quarterly). Default: 1.
        exact_day (int | Unset): Bill on this day of the month.
        start_date (str | Unset): When the subscription starts (`YYYY-MM-DD`); default today.
        end_date (str | Unset): When the subscription ends (`YYYY-MM-DD`); default never.
        free_trial (CreateSubscriptionBodyBillingFreeTrial | Unset): Free trial: the subscription is born `trialing` and
            nothing is charged until the trial ends.
        address (CreateSubscriptionBodyBillingAddress | Unset): Payer address: a saved address (`id`) or inline fields
            (`postcode`, `street` and `number` at least). Required for boleto; stored as a snapshot for the other methods.
    """

    frequency: CreateSubscriptionBodyBillingFrequency | Unset = (
        CreateSubscriptionBodyBillingFrequency.MONTHLY
    )
    frequency_count: int | Unset = 1
    exact_day: int | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET
    free_trial: CreateSubscriptionBodyBillingFreeTrial | Unset = UNSET
    address: CreateSubscriptionBodyBillingAddress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        frequency: str | Unset = UNSET
        if not isinstance(self.frequency, Unset):
            frequency = self.frequency.value

        frequency_count = self.frequency_count

        exact_day = self.exact_day

        start_date = self.start_date

        end_date = self.end_date

        free_trial: dict[str, Any] | Unset = UNSET
        if not isinstance(self.free_trial, Unset):
            free_trial = self.free_trial.to_dict()

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if frequency_count is not UNSET:
            field_dict["frequencyCount"] = frequency_count
        if exact_day is not UNSET:
            field_dict["exactDay"] = exact_day
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if free_trial is not UNSET:
            field_dict["freeTrial"] = free_trial
        if address is not UNSET:
            field_dict["address"] = address

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_subscription_body_billing_address import (
            CreateSubscriptionBodyBillingAddress,
        )
        from ..models.create_subscription_body_billing_free_trial import (
            CreateSubscriptionBodyBillingFreeTrial,
        )

        d = dict(src_dict)
        _frequency = d.pop("frequency", UNSET)
        frequency: CreateSubscriptionBodyBillingFrequency | Unset
        if isinstance(_frequency, Unset):
            frequency = UNSET
        else:
            frequency = CreateSubscriptionBodyBillingFrequency(_frequency)

        frequency_count = d.pop("frequencyCount", UNSET)

        exact_day = d.pop("exactDay", UNSET)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        _free_trial = d.pop("freeTrial", UNSET)
        free_trial: CreateSubscriptionBodyBillingFreeTrial | Unset
        if isinstance(_free_trial, Unset):
            free_trial = UNSET
        else:
            free_trial = CreateSubscriptionBodyBillingFreeTrial.from_dict(_free_trial)

        _address = d.pop("address", UNSET)
        address: CreateSubscriptionBodyBillingAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = CreateSubscriptionBodyBillingAddress.from_dict(_address)

        create_subscription_body_billing = cls(
            frequency=frequency,
            frequency_count=frequency_count,
            exact_day=exact_day,
            start_date=start_date,
            end_date=end_date,
            free_trial=free_trial,
            address=address,
        )

        create_subscription_body_billing.additional_properties = d
        return create_subscription_body_billing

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
