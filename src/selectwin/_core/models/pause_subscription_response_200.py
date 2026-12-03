from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.pause_subscription_response_200_status import (
    PauseSubscriptionResponse200Status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pause_subscription_response_200_billing import (
        PauseSubscriptionResponse200Billing,
    )
    from ..models.pause_subscription_response_200_callback_type_0 import (
        PauseSubscriptionResponse200CallbackType0,
    )
    from ..models.pause_subscription_response_200_cancellation_type_0 import (
        PauseSubscriptionResponse200CancellationType0,
    )
    from ..models.pause_subscription_response_200_current_cycle_type_0 import (
        PauseSubscriptionResponse200CurrentCycleType0,
    )
    from ..models.pause_subscription_response_200_customer import (
        PauseSubscriptionResponse200Customer,
    )
    from ..models.pause_subscription_response_200_discount_type_0 import (
        PauseSubscriptionResponse200DiscountType0,
    )
    from ..models.pause_subscription_response_200_geolocation_type_0 import (
        PauseSubscriptionResponse200GeolocationType0,
    )
    from ..models.pause_subscription_response_200_items_item import (
        PauseSubscriptionResponse200ItemsItem,
    )
    from ..models.pause_subscription_response_200_links import (
        PauseSubscriptionResponse200Links,
    )
    from ..models.pause_subscription_response_200_merchant import (
        PauseSubscriptionResponse200Merchant,
    )
    from ..models.pause_subscription_response_200_metadata_type_0 import (
        PauseSubscriptionResponse200MetadataType0,
    )
    from ..models.pause_subscription_response_200_pause_type_0 import (
        PauseSubscriptionResponse200PauseType0,
    )
    from ..models.pause_subscription_response_200_renewal_terms_type_0 import (
        PauseSubscriptionResponse200RenewalTermsType0,
    )
    from ..models.pause_subscription_response_200_shipping_type_0 import (
        PauseSubscriptionResponse200ShippingType0,
    )
    from ..models.pause_subscription_response_200_splits_type_0_item import (
        PauseSubscriptionResponse200SplitsType0Item,
    )


T = TypeVar("T", bound="PauseSubscriptionResponse200")


@_attrs_define
class PauseSubscriptionResponse200:
    """
    Attributes:
        id (str): Public identifier (subs_/sub_…)
        status (PauseSubscriptionResponse200Status): Status: `active`, `trialing`, `pending`, `paused`, `pastdue`,
            `unpaid` or `canceled`.
        currency (None | str): Currency (ISO 4217).
        method (None | str): How the cycles are charged: `credit`, `pix` or `billet`.
        type_ (None | str): Subscription type: `prepaid` (each period is charged at its start) or `postpaid` (each
            period is charged at its end); old subscriptions may show `exactday`.
        current_cycle (None | PauseSubscriptionResponse200CurrentCycleType0): The current billing cycle; `null` when
            there is none.
        customer (PauseSubscriptionResponse200Customer): The buyer.
        billing (PauseSubscriptionResponse200Billing): Billing schedule and payer address.
        canceled_at (None | str): When the subscription was terminated; `null` while it is alive.
        cancellation (None | PauseSubscriptionResponse200CancellationType0): Why it was canceled; `null` while nobody
            asked to cancel it.
        pause (None | PauseSubscriptionResponse200PauseType0): Who paused the subscription and why; `null` while it is
            not paused.
        discount (None | PauseSubscriptionResponse200DiscountType0): Discount applied; `null` when none.
        discounts (list[Any] | None): The coupons applied; `null` when none.
        renewal_terms (None | PauseSubscriptionResponse200RenewalTermsType0): What each renewal charges besides the
            items, frozen at creation; `null` = nothing frozen (renewals charge items minus coupons).
        shippable (bool): Whether the subscription has physical items to ship.
        shipping (None | PauseSubscriptionResponse200ShippingType0): Shipping snapshot, as sent; `null` when none.
        spplited (bool): Whether the cycle charges are split with other accounts (see `splits`). The name keeps its
            historical spelling.
        splits (list[PauseSubscriptionResponse200SplitsType0Item] | None): Revenue shares of every cycle charge; `null`
            when none.
        items (list[PauseSubscriptionResponse200ItemsItem]): The line items.
        callback (None | PauseSubscriptionResponse200CallbackType0): Webhook override; `null` when none.
        geolocation (None | PauseSubscriptionResponse200GeolocationType0): Device and location signals of the buyer, as
            sent; `null` when none.
        external_reference (None | str): Your own identifier for the subscription; `null` when none.
        metadata (None | PauseSubscriptionResponse200MetadataType0): Your key-value metadata; `null` when none.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        merchant (PauseSubscriptionResponse200Merchant | Unset): The account that owns the resource (the merchant of
            record).
        field_links (PauseSubscriptionResponse200Links | Unset): Links to related operations, keyed by action (`self`,
            `create`, `update`, `delete`, `list`…).
    """

    id: str
    status: PauseSubscriptionResponse200Status
    currency: None | str
    method: None | str
    type_: None | str
    current_cycle: None | PauseSubscriptionResponse200CurrentCycleType0
    customer: PauseSubscriptionResponse200Customer
    billing: PauseSubscriptionResponse200Billing
    canceled_at: None | str
    cancellation: None | PauseSubscriptionResponse200CancellationType0
    pause: None | PauseSubscriptionResponse200PauseType0
    discount: None | PauseSubscriptionResponse200DiscountType0
    discounts: list[Any] | None
    renewal_terms: None | PauseSubscriptionResponse200RenewalTermsType0
    shippable: bool
    shipping: None | PauseSubscriptionResponse200ShippingType0
    spplited: bool
    splits: list[PauseSubscriptionResponse200SplitsType0Item] | None
    items: list[PauseSubscriptionResponse200ItemsItem]
    callback: None | PauseSubscriptionResponse200CallbackType0
    geolocation: None | PauseSubscriptionResponse200GeolocationType0
    external_reference: None | str
    metadata: None | PauseSubscriptionResponse200MetadataType0
    updated_at: str
    created_at: str
    merchant: PauseSubscriptionResponse200Merchant | Unset = UNSET
    field_links: PauseSubscriptionResponse200Links | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.pause_subscription_response_200_callback_type_0 import (
            PauseSubscriptionResponse200CallbackType0,
        )
        from ..models.pause_subscription_response_200_cancellation_type_0 import (
            PauseSubscriptionResponse200CancellationType0,
        )
        from ..models.pause_subscription_response_200_current_cycle_type_0 import (
            PauseSubscriptionResponse200CurrentCycleType0,
        )
        from ..models.pause_subscription_response_200_discount_type_0 import (
            PauseSubscriptionResponse200DiscountType0,
        )
        from ..models.pause_subscription_response_200_geolocation_type_0 import (
            PauseSubscriptionResponse200GeolocationType0,
        )
        from ..models.pause_subscription_response_200_metadata_type_0 import (
            PauseSubscriptionResponse200MetadataType0,
        )
        from ..models.pause_subscription_response_200_pause_type_0 import (
            PauseSubscriptionResponse200PauseType0,
        )
        from ..models.pause_subscription_response_200_renewal_terms_type_0 import (
            PauseSubscriptionResponse200RenewalTermsType0,
        )
        from ..models.pause_subscription_response_200_shipping_type_0 import (
            PauseSubscriptionResponse200ShippingType0,
        )

        id = self.id

        status = self.status.value

        currency: None | str
        currency = self.currency

        method: None | str
        method = self.method

        type_: None | str
        type_ = self.type_

        current_cycle: dict[str, Any] | None
        if isinstance(
            self.current_cycle, PauseSubscriptionResponse200CurrentCycleType0
        ):
            current_cycle = self.current_cycle.to_dict()
        else:
            current_cycle = self.current_cycle

        customer = self.customer.to_dict()

        billing = self.billing.to_dict()

        canceled_at: None | str
        canceled_at = self.canceled_at

        cancellation: dict[str, Any] | None
        if isinstance(self.cancellation, PauseSubscriptionResponse200CancellationType0):
            cancellation = self.cancellation.to_dict()
        else:
            cancellation = self.cancellation

        pause: dict[str, Any] | None
        if isinstance(self.pause, PauseSubscriptionResponse200PauseType0):
            pause = self.pause.to_dict()
        else:
            pause = self.pause

        discount: dict[str, Any] | None
        if isinstance(self.discount, PauseSubscriptionResponse200DiscountType0):
            discount = self.discount.to_dict()
        else:
            discount = self.discount

        discounts: list[Any] | None
        if isinstance(self.discounts, list):
            discounts = self.discounts

        else:
            discounts = self.discounts

        renewal_terms: dict[str, Any] | None
        if isinstance(
            self.renewal_terms, PauseSubscriptionResponse200RenewalTermsType0
        ):
            renewal_terms = self.renewal_terms.to_dict()
        else:
            renewal_terms = self.renewal_terms

        shippable = self.shippable

        shipping: dict[str, Any] | None
        if isinstance(self.shipping, PauseSubscriptionResponse200ShippingType0):
            shipping = self.shipping.to_dict()
        else:
            shipping = self.shipping

        spplited = self.spplited

        splits: list[dict[str, Any]] | None
        if isinstance(self.splits, list):
            splits = []
            for splits_type_0_item_data in self.splits:
                splits_type_0_item = splits_type_0_item_data.to_dict()
                splits.append(splits_type_0_item)

        else:
            splits = self.splits

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        callback: dict[str, Any] | None
        if isinstance(self.callback, PauseSubscriptionResponse200CallbackType0):
            callback = self.callback.to_dict()
        else:
            callback = self.callback

        geolocation: dict[str, Any] | None
        if isinstance(self.geolocation, PauseSubscriptionResponse200GeolocationType0):
            geolocation = self.geolocation.to_dict()
        else:
            geolocation = self.geolocation

        external_reference: None | str
        external_reference = self.external_reference

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, PauseSubscriptionResponse200MetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        updated_at = self.updated_at

        created_at = self.created_at

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "currency": currency,
                "method": method,
                "type": type_,
                "currentCycle": current_cycle,
                "customer": customer,
                "billing": billing,
                "canceledAt": canceled_at,
                "cancellation": cancellation,
                "pause": pause,
                "discount": discount,
                "discounts": discounts,
                "renewalTerms": renewal_terms,
                "shippable": shippable,
                "shipping": shipping,
                "spplited": spplited,
                "splits": splits,
                "items": items,
                "callback": callback,
                "geolocation": geolocation,
                "externalReference": external_reference,
                "metadata": metadata,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pause_subscription_response_200_billing import (
            PauseSubscriptionResponse200Billing,
        )
        from ..models.pause_subscription_response_200_callback_type_0 import (
            PauseSubscriptionResponse200CallbackType0,
        )
        from ..models.pause_subscription_response_200_cancellation_type_0 import (
            PauseSubscriptionResponse200CancellationType0,
        )
        from ..models.pause_subscription_response_200_current_cycle_type_0 import (
            PauseSubscriptionResponse200CurrentCycleType0,
        )
        from ..models.pause_subscription_response_200_customer import (
            PauseSubscriptionResponse200Customer,
        )
        from ..models.pause_subscription_response_200_discount_type_0 import (
            PauseSubscriptionResponse200DiscountType0,
        )
        from ..models.pause_subscription_response_200_geolocation_type_0 import (
            PauseSubscriptionResponse200GeolocationType0,
        )
        from ..models.pause_subscription_response_200_items_item import (
            PauseSubscriptionResponse200ItemsItem,
        )
        from ..models.pause_subscription_response_200_links import (
            PauseSubscriptionResponse200Links,
        )
        from ..models.pause_subscription_response_200_merchant import (
            PauseSubscriptionResponse200Merchant,
        )
        from ..models.pause_subscription_response_200_metadata_type_0 import (
            PauseSubscriptionResponse200MetadataType0,
        )
        from ..models.pause_subscription_response_200_pause_type_0 import (
            PauseSubscriptionResponse200PauseType0,
        )
        from ..models.pause_subscription_response_200_renewal_terms_type_0 import (
            PauseSubscriptionResponse200RenewalTermsType0,
        )
        from ..models.pause_subscription_response_200_shipping_type_0 import (
            PauseSubscriptionResponse200ShippingType0,
        )
        from ..models.pause_subscription_response_200_splits_type_0_item import (
            PauseSubscriptionResponse200SplitsType0Item,
        )

        d = dict(src_dict)
        id = d.pop("id")

        status = PauseSubscriptionResponse200Status(d.pop("status"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        method = _parse_method(d.pop("method"))

        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))

        def _parse_current_cycle(
            data: object,
        ) -> None | PauseSubscriptionResponse200CurrentCycleType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_cycle_type_0 = (
                    PauseSubscriptionResponse200CurrentCycleType0.from_dict(data)
                )

                return current_cycle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200CurrentCycleType0, data)

        current_cycle = _parse_current_cycle(d.pop("currentCycle"))

        customer = PauseSubscriptionResponse200Customer.from_dict(d.pop("customer"))

        billing = PauseSubscriptionResponse200Billing.from_dict(d.pop("billing"))

        def _parse_canceled_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        canceled_at = _parse_canceled_at(d.pop("canceledAt"))

        def _parse_cancellation(
            data: object,
        ) -> None | PauseSubscriptionResponse200CancellationType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cancellation_type_0 = (
                    PauseSubscriptionResponse200CancellationType0.from_dict(data)
                )

                return cancellation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200CancellationType0, data)

        cancellation = _parse_cancellation(d.pop("cancellation"))

        def _parse_pause(data: object) -> None | PauseSubscriptionResponse200PauseType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pause_type_0 = PauseSubscriptionResponse200PauseType0.from_dict(data)

                return pause_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200PauseType0, data)

        pause = _parse_pause(d.pop("pause"))

        def _parse_discount(
            data: object,
        ) -> None | PauseSubscriptionResponse200DiscountType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discount_type_0 = PauseSubscriptionResponse200DiscountType0.from_dict(
                    data
                )

                return discount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200DiscountType0, data)

        discount = _parse_discount(d.pop("discount"))

        def _parse_discounts(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                discounts_type_0 = cast(list[Any], data)

                return discounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        discounts = _parse_discounts(d.pop("discounts"))

        def _parse_renewal_terms(
            data: object,
        ) -> None | PauseSubscriptionResponse200RenewalTermsType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                renewal_terms_type_0 = (
                    PauseSubscriptionResponse200RenewalTermsType0.from_dict(data)
                )

                return renewal_terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200RenewalTermsType0, data)

        renewal_terms = _parse_renewal_terms(d.pop("renewalTerms"))

        shippable = d.pop("shippable")

        def _parse_shipping(
            data: object,
        ) -> None | PauseSubscriptionResponse200ShippingType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shipping_type_0 = PauseSubscriptionResponse200ShippingType0.from_dict(
                    data
                )

                return shipping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200ShippingType0, data)

        shipping = _parse_shipping(d.pop("shipping"))

        spplited = d.pop("spplited")

        def _parse_splits(
            data: object,
        ) -> list[PauseSubscriptionResponse200SplitsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                splits_type_0 = []
                _splits_type_0 = data
                for splits_type_0_item_data in _splits_type_0:
                    splits_type_0_item = (
                        PauseSubscriptionResponse200SplitsType0Item.from_dict(
                            splits_type_0_item_data
                        )
                    )

                    splits_type_0.append(splits_type_0_item)

                return splits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PauseSubscriptionResponse200SplitsType0Item] | None, data)

        splits = _parse_splits(d.pop("splits"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = PauseSubscriptionResponse200ItemsItem.from_dict(
                items_item_data
            )

            items.append(items_item)

        def _parse_callback(
            data: object,
        ) -> None | PauseSubscriptionResponse200CallbackType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                callback_type_0 = PauseSubscriptionResponse200CallbackType0.from_dict(
                    data
                )

                return callback_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200CallbackType0, data)

        callback = _parse_callback(d.pop("callback"))

        def _parse_geolocation(
            data: object,
        ) -> None | PauseSubscriptionResponse200GeolocationType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                geolocation_type_0 = (
                    PauseSubscriptionResponse200GeolocationType0.from_dict(data)
                )

                return geolocation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200GeolocationType0, data)

        geolocation = _parse_geolocation(d.pop("geolocation"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        def _parse_metadata(
            data: object,
        ) -> None | PauseSubscriptionResponse200MetadataType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = PauseSubscriptionResponse200MetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PauseSubscriptionResponse200MetadataType0, data)

        metadata = _parse_metadata(d.pop("metadata"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        _merchant = d.pop("merchant", UNSET)
        merchant: PauseSubscriptionResponse200Merchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = PauseSubscriptionResponse200Merchant.from_dict(_merchant)

        _field_links = d.pop("_links", UNSET)
        field_links: PauseSubscriptionResponse200Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = PauseSubscriptionResponse200Links.from_dict(_field_links)

        pause_subscription_response_200 = cls(
            id=id,
            status=status,
            currency=currency,
            method=method,
            type_=type_,
            current_cycle=current_cycle,
            customer=customer,
            billing=billing,
            canceled_at=canceled_at,
            cancellation=cancellation,
            pause=pause,
            discount=discount,
            discounts=discounts,
            renewal_terms=renewal_terms,
            shippable=shippable,
            shipping=shipping,
            spplited=spplited,
            splits=splits,
            items=items,
            callback=callback,
            geolocation=geolocation,
            external_reference=external_reference,
            metadata=metadata,
            updated_at=updated_at,
            created_at=created_at,
            merchant=merchant,
            field_links=field_links,
        )

        return pause_subscription_response_200
