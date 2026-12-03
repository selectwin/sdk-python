from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.create_subscription_response_201_status import (
    CreateSubscriptionResponse201Status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_subscription_response_201_billing import (
        CreateSubscriptionResponse201Billing,
    )
    from ..models.create_subscription_response_201_callback_type_0 import (
        CreateSubscriptionResponse201CallbackType0,
    )
    from ..models.create_subscription_response_201_cancellation_type_0 import (
        CreateSubscriptionResponse201CancellationType0,
    )
    from ..models.create_subscription_response_201_current_cycle_type_0 import (
        CreateSubscriptionResponse201CurrentCycleType0,
    )
    from ..models.create_subscription_response_201_customer import (
        CreateSubscriptionResponse201Customer,
    )
    from ..models.create_subscription_response_201_discount_type_0 import (
        CreateSubscriptionResponse201DiscountType0,
    )
    from ..models.create_subscription_response_201_geolocation_type_0 import (
        CreateSubscriptionResponse201GeolocationType0,
    )
    from ..models.create_subscription_response_201_items_item import (
        CreateSubscriptionResponse201ItemsItem,
    )
    from ..models.create_subscription_response_201_links import (
        CreateSubscriptionResponse201Links,
    )
    from ..models.create_subscription_response_201_merchant import (
        CreateSubscriptionResponse201Merchant,
    )
    from ..models.create_subscription_response_201_metadata_type_0 import (
        CreateSubscriptionResponse201MetadataType0,
    )
    from ..models.create_subscription_response_201_pause_type_0 import (
        CreateSubscriptionResponse201PauseType0,
    )
    from ..models.create_subscription_response_201_renewal_terms_type_0 import (
        CreateSubscriptionResponse201RenewalTermsType0,
    )
    from ..models.create_subscription_response_201_shipping_type_0 import (
        CreateSubscriptionResponse201ShippingType0,
    )
    from ..models.create_subscription_response_201_splits_type_0_item import (
        CreateSubscriptionResponse201SplitsType0Item,
    )


T = TypeVar("T", bound="CreateSubscriptionResponse201")


@_attrs_define
class CreateSubscriptionResponse201:
    """
    Attributes:
        id (str): Public identifier (subs_/sub_…)
        status (CreateSubscriptionResponse201Status): Status: `active`, `trialing`, `pending`, `paused`, `pastdue`,
            `unpaid` or `canceled`.
        currency (None | str): Currency (ISO 4217).
        method (None | str): How the cycles are charged: `credit`, `pix` or `billet`.
        type_ (None | str): Subscription type: `prepaid` (each period is charged at its start) or `postpaid` (each
            period is charged at its end); old subscriptions may show `exactday`.
        current_cycle (CreateSubscriptionResponse201CurrentCycleType0 | None): The current billing cycle; `null` when
            there is none.
        customer (CreateSubscriptionResponse201Customer): The buyer.
        billing (CreateSubscriptionResponse201Billing): Billing schedule and payer address.
        canceled_at (None | str): When the subscription was terminated; `null` while it is alive.
        cancellation (CreateSubscriptionResponse201CancellationType0 | None): Why it was canceled; `null` while nobody
            asked to cancel it.
        pause (CreateSubscriptionResponse201PauseType0 | None): Who paused the subscription and why; `null` while it is
            not paused.
        discount (CreateSubscriptionResponse201DiscountType0 | None): Discount applied; `null` when none.
        discounts (list[Any] | None): The coupons applied; `null` when none.
        renewal_terms (CreateSubscriptionResponse201RenewalTermsType0 | None): What each renewal charges besides the
            items, frozen at creation; `null` = nothing frozen (renewals charge items minus coupons).
        shippable (bool): Whether the subscription has physical items to ship.
        shipping (CreateSubscriptionResponse201ShippingType0 | None): Shipping snapshot, as sent; `null` when none.
        spplited (bool): Whether the cycle charges are split with other accounts (see `splits`). The name keeps its
            historical spelling.
        splits (list[CreateSubscriptionResponse201SplitsType0Item] | None): Revenue shares of every cycle charge; `null`
            when none.
        items (list[CreateSubscriptionResponse201ItemsItem]): The line items.
        callback (CreateSubscriptionResponse201CallbackType0 | None): Webhook override; `null` when none.
        geolocation (CreateSubscriptionResponse201GeolocationType0 | None): Device and location signals of the buyer, as
            sent; `null` when none.
        external_reference (None | str): Your own identifier for the subscription; `null` when none.
        metadata (CreateSubscriptionResponse201MetadataType0 | None): Your key-value metadata; `null` when none.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        merchant (CreateSubscriptionResponse201Merchant | Unset): The account that owns the resource (the merchant of
            record).
        field_links (CreateSubscriptionResponse201Links | Unset): Links to related operations, keyed by action (`self`,
            `create`, `update`, `delete`, `list`…).
    """

    id: str
    status: CreateSubscriptionResponse201Status
    currency: None | str
    method: None | str
    type_: None | str
    current_cycle: CreateSubscriptionResponse201CurrentCycleType0 | None
    customer: CreateSubscriptionResponse201Customer
    billing: CreateSubscriptionResponse201Billing
    canceled_at: None | str
    cancellation: CreateSubscriptionResponse201CancellationType0 | None
    pause: CreateSubscriptionResponse201PauseType0 | None
    discount: CreateSubscriptionResponse201DiscountType0 | None
    discounts: list[Any] | None
    renewal_terms: CreateSubscriptionResponse201RenewalTermsType0 | None
    shippable: bool
    shipping: CreateSubscriptionResponse201ShippingType0 | None
    spplited: bool
    splits: list[CreateSubscriptionResponse201SplitsType0Item] | None
    items: list[CreateSubscriptionResponse201ItemsItem]
    callback: CreateSubscriptionResponse201CallbackType0 | None
    geolocation: CreateSubscriptionResponse201GeolocationType0 | None
    external_reference: None | str
    metadata: CreateSubscriptionResponse201MetadataType0 | None
    updated_at: str
    created_at: str
    merchant: CreateSubscriptionResponse201Merchant | Unset = UNSET
    field_links: CreateSubscriptionResponse201Links | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_subscription_response_201_callback_type_0 import (
            CreateSubscriptionResponse201CallbackType0,
        )
        from ..models.create_subscription_response_201_cancellation_type_0 import (
            CreateSubscriptionResponse201CancellationType0,
        )
        from ..models.create_subscription_response_201_current_cycle_type_0 import (
            CreateSubscriptionResponse201CurrentCycleType0,
        )
        from ..models.create_subscription_response_201_discount_type_0 import (
            CreateSubscriptionResponse201DiscountType0,
        )
        from ..models.create_subscription_response_201_geolocation_type_0 import (
            CreateSubscriptionResponse201GeolocationType0,
        )
        from ..models.create_subscription_response_201_metadata_type_0 import (
            CreateSubscriptionResponse201MetadataType0,
        )
        from ..models.create_subscription_response_201_pause_type_0 import (
            CreateSubscriptionResponse201PauseType0,
        )
        from ..models.create_subscription_response_201_renewal_terms_type_0 import (
            CreateSubscriptionResponse201RenewalTermsType0,
        )
        from ..models.create_subscription_response_201_shipping_type_0 import (
            CreateSubscriptionResponse201ShippingType0,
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
            self.current_cycle, CreateSubscriptionResponse201CurrentCycleType0
        ):
            current_cycle = self.current_cycle.to_dict()
        else:
            current_cycle = self.current_cycle

        customer = self.customer.to_dict()

        billing = self.billing.to_dict()

        canceled_at: None | str
        canceled_at = self.canceled_at

        cancellation: dict[str, Any] | None
        if isinstance(
            self.cancellation, CreateSubscriptionResponse201CancellationType0
        ):
            cancellation = self.cancellation.to_dict()
        else:
            cancellation = self.cancellation

        pause: dict[str, Any] | None
        if isinstance(self.pause, CreateSubscriptionResponse201PauseType0):
            pause = self.pause.to_dict()
        else:
            pause = self.pause

        discount: dict[str, Any] | None
        if isinstance(self.discount, CreateSubscriptionResponse201DiscountType0):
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
            self.renewal_terms, CreateSubscriptionResponse201RenewalTermsType0
        ):
            renewal_terms = self.renewal_terms.to_dict()
        else:
            renewal_terms = self.renewal_terms

        shippable = self.shippable

        shipping: dict[str, Any] | None
        if isinstance(self.shipping, CreateSubscriptionResponse201ShippingType0):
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
        if isinstance(self.callback, CreateSubscriptionResponse201CallbackType0):
            callback = self.callback.to_dict()
        else:
            callback = self.callback

        geolocation: dict[str, Any] | None
        if isinstance(self.geolocation, CreateSubscriptionResponse201GeolocationType0):
            geolocation = self.geolocation.to_dict()
        else:
            geolocation = self.geolocation

        external_reference: None | str
        external_reference = self.external_reference

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, CreateSubscriptionResponse201MetadataType0):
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
        from ..models.create_subscription_response_201_billing import (
            CreateSubscriptionResponse201Billing,
        )
        from ..models.create_subscription_response_201_callback_type_0 import (
            CreateSubscriptionResponse201CallbackType0,
        )
        from ..models.create_subscription_response_201_cancellation_type_0 import (
            CreateSubscriptionResponse201CancellationType0,
        )
        from ..models.create_subscription_response_201_current_cycle_type_0 import (
            CreateSubscriptionResponse201CurrentCycleType0,
        )
        from ..models.create_subscription_response_201_customer import (
            CreateSubscriptionResponse201Customer,
        )
        from ..models.create_subscription_response_201_discount_type_0 import (
            CreateSubscriptionResponse201DiscountType0,
        )
        from ..models.create_subscription_response_201_geolocation_type_0 import (
            CreateSubscriptionResponse201GeolocationType0,
        )
        from ..models.create_subscription_response_201_items_item import (
            CreateSubscriptionResponse201ItemsItem,
        )
        from ..models.create_subscription_response_201_links import (
            CreateSubscriptionResponse201Links,
        )
        from ..models.create_subscription_response_201_merchant import (
            CreateSubscriptionResponse201Merchant,
        )
        from ..models.create_subscription_response_201_metadata_type_0 import (
            CreateSubscriptionResponse201MetadataType0,
        )
        from ..models.create_subscription_response_201_pause_type_0 import (
            CreateSubscriptionResponse201PauseType0,
        )
        from ..models.create_subscription_response_201_renewal_terms_type_0 import (
            CreateSubscriptionResponse201RenewalTermsType0,
        )
        from ..models.create_subscription_response_201_shipping_type_0 import (
            CreateSubscriptionResponse201ShippingType0,
        )
        from ..models.create_subscription_response_201_splits_type_0_item import (
            CreateSubscriptionResponse201SplitsType0Item,
        )

        d = dict(src_dict)
        id = d.pop("id")

        status = CreateSubscriptionResponse201Status(d.pop("status"))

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
        ) -> CreateSubscriptionResponse201CurrentCycleType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                current_cycle_type_0 = (
                    CreateSubscriptionResponse201CurrentCycleType0.from_dict(data)
                )

                return current_cycle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201CurrentCycleType0 | None, data)

        current_cycle = _parse_current_cycle(d.pop("currentCycle"))

        customer = CreateSubscriptionResponse201Customer.from_dict(d.pop("customer"))

        billing = CreateSubscriptionResponse201Billing.from_dict(d.pop("billing"))

        def _parse_canceled_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        canceled_at = _parse_canceled_at(d.pop("canceledAt"))

        def _parse_cancellation(
            data: object,
        ) -> CreateSubscriptionResponse201CancellationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cancellation_type_0 = (
                    CreateSubscriptionResponse201CancellationType0.from_dict(data)
                )

                return cancellation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201CancellationType0 | None, data)

        cancellation = _parse_cancellation(d.pop("cancellation"))

        def _parse_pause(
            data: object,
        ) -> CreateSubscriptionResponse201PauseType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pause_type_0 = CreateSubscriptionResponse201PauseType0.from_dict(data)

                return pause_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201PauseType0 | None, data)

        pause = _parse_pause(d.pop("pause"))

        def _parse_discount(
            data: object,
        ) -> CreateSubscriptionResponse201DiscountType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discount_type_0 = CreateSubscriptionResponse201DiscountType0.from_dict(
                    data
                )

                return discount_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201DiscountType0 | None, data)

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
        ) -> CreateSubscriptionResponse201RenewalTermsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                renewal_terms_type_0 = (
                    CreateSubscriptionResponse201RenewalTermsType0.from_dict(data)
                )

                return renewal_terms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201RenewalTermsType0 | None, data)

        renewal_terms = _parse_renewal_terms(d.pop("renewalTerms"))

        shippable = d.pop("shippable")

        def _parse_shipping(
            data: object,
        ) -> CreateSubscriptionResponse201ShippingType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shipping_type_0 = CreateSubscriptionResponse201ShippingType0.from_dict(
                    data
                )

                return shipping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201ShippingType0 | None, data)

        shipping = _parse_shipping(d.pop("shipping"))

        spplited = d.pop("spplited")

        def _parse_splits(
            data: object,
        ) -> list[CreateSubscriptionResponse201SplitsType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                splits_type_0 = []
                _splits_type_0 = data
                for splits_type_0_item_data in _splits_type_0:
                    splits_type_0_item = (
                        CreateSubscriptionResponse201SplitsType0Item.from_dict(
                            splits_type_0_item_data
                        )
                    )

                    splits_type_0.append(splits_type_0_item)

                return splits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CreateSubscriptionResponse201SplitsType0Item] | None, data)

        splits = _parse_splits(d.pop("splits"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = CreateSubscriptionResponse201ItemsItem.from_dict(
                items_item_data
            )

            items.append(items_item)

        def _parse_callback(
            data: object,
        ) -> CreateSubscriptionResponse201CallbackType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                callback_type_0 = CreateSubscriptionResponse201CallbackType0.from_dict(
                    data
                )

                return callback_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201CallbackType0 | None, data)

        callback = _parse_callback(d.pop("callback"))

        def _parse_geolocation(
            data: object,
        ) -> CreateSubscriptionResponse201GeolocationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                geolocation_type_0 = (
                    CreateSubscriptionResponse201GeolocationType0.from_dict(data)
                )

                return geolocation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201GeolocationType0 | None, data)

        geolocation = _parse_geolocation(d.pop("geolocation"))

        def _parse_external_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_reference = _parse_external_reference(d.pop("externalReference"))

        def _parse_metadata(
            data: object,
        ) -> CreateSubscriptionResponse201MetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = CreateSubscriptionResponse201MetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateSubscriptionResponse201MetadataType0 | None, data)

        metadata = _parse_metadata(d.pop("metadata"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        _merchant = d.pop("merchant", UNSET)
        merchant: CreateSubscriptionResponse201Merchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = CreateSubscriptionResponse201Merchant.from_dict(_merchant)

        _field_links = d.pop("_links", UNSET)
        field_links: CreateSubscriptionResponse201Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = CreateSubscriptionResponse201Links.from_dict(_field_links)

        create_subscription_response_201 = cls(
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

        return create_subscription_response_201
