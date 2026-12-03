from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_transaction_body_billing import CreateTransactionBodyBilling
    from ..models.create_transaction_body_callback import CreateTransactionBodyCallback
    from ..models.create_transaction_body_customer import CreateTransactionBodyCustomer
    from ..models.create_transaction_body_discounts_item import (
        CreateTransactionBodyDiscountsItem,
    )
    from ..models.create_transaction_body_geolocation import (
        CreateTransactionBodyGeolocation,
    )
    from ..models.create_transaction_body_items_item import (
        CreateTransactionBodyItemsItem,
    )
    from ..models.create_transaction_body_metadata import CreateTransactionBodyMetadata
    from ..models.create_transaction_body_payment import CreateTransactionBodyPayment
    from ..models.create_transaction_body_shipping import CreateTransactionBodyShipping
    from ..models.create_transaction_body_splits_item import (
        CreateTransactionBodySplitsItem,
    )
    from ..models.create_transaction_body_utm import CreateTransactionBodyUtm


T = TypeVar("T", bound="CreateTransactionBody")


@_attrs_define
class CreateTransactionBody:
    """
    Attributes:
        amount (int): Amount in cents, before discounts (minimum 500 = R$ 5,00). With `items[]`, it must equal the sum
            of `unitPrice × quantity`.
        payment (CreateTransactionBodyPayment): How to charge.

            **Rule:** With `method=credit`, `card` is **required** (`card.id` of a saved card, or the full inline card:
            holderName, expirationMonth, expirationYear, numbering, securityCode).
        customer (CreateTransactionBodyCustomer): The buyer: a saved customer (`id`), or inline data (`firstName`,
            `lastName` and `email`) that is found or created.

            **Rule:** Provide either `id` (a saved customer) **OR** the inline data `firstName` + `lastName` + `email` (the
            API does find-or-create). Sending `customer: {}` is rejected.
        billing (CreateTransactionBodyBilling | Unset): Billing block: the payer address.

            **Rule:** Required when `payment.method=billet` (payer address): `billing.address.id` (saved) or an inline
            address with postcode + street + number.
        items (list[CreateTransactionBodyItemsItem] | Unset): Cart items (up to 100).
        discounts (list[CreateTransactionBodyDiscountsItem] | Unset): Coupon codes from your catalog (up to 20), applied
            in order.
        splits (list[CreateTransactionBodySplitsItem] | Unset): Shares of this charge routed to other accounts (up to
            10).
        on_behalf_of (str | Unset): Marketplace: charge ON this sub-account of yours — it becomes the merchant of record
            and your platform fee is collected as a split. Absent = you are the merchant.
        geolocation (CreateTransactionBodyGeolocation | Unset): Device and location signals of the buyer, for the fraud
            analysis. All optional: the request headers are used when omitted.
        shipping (CreateTransactionBodyShipping | Unset): Shipping snapshot (free JSON): stored as sent and echoed back
            on read.
        callback (CreateTransactionBodyCallback | Unset): Webhook override for THIS charge: its events go to this URL
            instead of the endpoints configured on the account.
        description (str | Unset): Free-text note, stored in `metadata.description`.
        external_reference (str | Unset): Your own identifier for the charge (e.g. your order number), echoed back.
        metadata (CreateTransactionBodyMetadata | Unset): Free JSON object — at most 50 keys, keys up to 40 characters,
            each value up to 500 characters (its JSON, when not a string), the whole object up to 8192 bytes as JSON.
        utm (CreateTransactionBodyUtm | Unset): Marketing attribution of the sale: `utm_source`, `utm_medium`,
            `utm_campaign`, `utm_content`, `utm_term` (or `source`, `medium`…).
        source (str | Unset): Where the sale came from (free text, up to 20 characters). `platform-billing`,
            `subscription` and `upsell` are reserved.
    """

    amount: int
    payment: CreateTransactionBodyPayment
    customer: CreateTransactionBodyCustomer
    billing: CreateTransactionBodyBilling | Unset = UNSET
    items: list[CreateTransactionBodyItemsItem] | Unset = UNSET
    discounts: list[CreateTransactionBodyDiscountsItem] | Unset = UNSET
    splits: list[CreateTransactionBodySplitsItem] | Unset = UNSET
    on_behalf_of: str | Unset = UNSET
    geolocation: CreateTransactionBodyGeolocation | Unset = UNSET
    shipping: CreateTransactionBodyShipping | Unset = UNSET
    callback: CreateTransactionBodyCallback | Unset = UNSET
    description: str | Unset = UNSET
    external_reference: str | Unset = UNSET
    metadata: CreateTransactionBodyMetadata | Unset = UNSET
    utm: CreateTransactionBodyUtm | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        payment = self.payment.to_dict()

        customer = self.customer.to_dict()

        billing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billing, Unset):
            billing = self.billing.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        discounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.discounts, Unset):
            discounts = []
            for discounts_item_data in self.discounts:
                discounts_item = discounts_item_data.to_dict()
                discounts.append(discounts_item)

        splits: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.splits, Unset):
            splits = []
            for splits_item_data in self.splits:
                splits_item = splits_item_data.to_dict()
                splits.append(splits_item)

        on_behalf_of = self.on_behalf_of

        geolocation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.geolocation, Unset):
            geolocation = self.geolocation.to_dict()

        shipping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping, Unset):
            shipping = self.shipping.to_dict()

        callback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.callback, Unset):
            callback = self.callback.to_dict()

        description = self.description

        external_reference = self.external_reference

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        utm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.utm, Unset):
            utm = self.utm.to_dict()

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "amount": amount,
                "payment": payment,
                "customer": customer,
            }
        )
        if billing is not UNSET:
            field_dict["billing"] = billing
        if items is not UNSET:
            field_dict["items"] = items
        if discounts is not UNSET:
            field_dict["discounts"] = discounts
        if splits is not UNSET:
            field_dict["splits"] = splits
        if on_behalf_of is not UNSET:
            field_dict["onBehalfOf"] = on_behalf_of
        if geolocation is not UNSET:
            field_dict["geolocation"] = geolocation
        if shipping is not UNSET:
            field_dict["shipping"] = shipping
        if callback is not UNSET:
            field_dict["callback"] = callback
        if description is not UNSET:
            field_dict["description"] = description
        if external_reference is not UNSET:
            field_dict["externalReference"] = external_reference
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if utm is not UNSET:
            field_dict["utm"] = utm
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_billing import (
            CreateTransactionBodyBilling,
        )
        from ..models.create_transaction_body_callback import (
            CreateTransactionBodyCallback,
        )
        from ..models.create_transaction_body_customer import (
            CreateTransactionBodyCustomer,
        )
        from ..models.create_transaction_body_discounts_item import (
            CreateTransactionBodyDiscountsItem,
        )
        from ..models.create_transaction_body_geolocation import (
            CreateTransactionBodyGeolocation,
        )
        from ..models.create_transaction_body_items_item import (
            CreateTransactionBodyItemsItem,
        )
        from ..models.create_transaction_body_metadata import (
            CreateTransactionBodyMetadata,
        )
        from ..models.create_transaction_body_payment import (
            CreateTransactionBodyPayment,
        )
        from ..models.create_transaction_body_shipping import (
            CreateTransactionBodyShipping,
        )
        from ..models.create_transaction_body_splits_item import (
            CreateTransactionBodySplitsItem,
        )
        from ..models.create_transaction_body_utm import CreateTransactionBodyUtm

        d = dict(src_dict)
        amount = d.pop("amount")

        payment = CreateTransactionBodyPayment.from_dict(d.pop("payment"))

        customer = CreateTransactionBodyCustomer.from_dict(d.pop("customer"))

        _billing = d.pop("billing", UNSET)
        billing: CreateTransactionBodyBilling | Unset
        if isinstance(_billing, Unset):
            billing = UNSET
        else:
            billing = CreateTransactionBodyBilling.from_dict(_billing)

        _items = d.pop("items", UNSET)
        items: list[CreateTransactionBodyItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = CreateTransactionBodyItemsItem.from_dict(items_item_data)

                items.append(items_item)

        _discounts = d.pop("discounts", UNSET)
        discounts: list[CreateTransactionBodyDiscountsItem] | Unset = UNSET
        if _discounts is not UNSET:
            discounts = []
            for discounts_item_data in _discounts:
                discounts_item = CreateTransactionBodyDiscountsItem.from_dict(
                    discounts_item_data
                )

                discounts.append(discounts_item)

        _splits = d.pop("splits", UNSET)
        splits: list[CreateTransactionBodySplitsItem] | Unset = UNSET
        if _splits is not UNSET:
            splits = []
            for splits_item_data in _splits:
                splits_item = CreateTransactionBodySplitsItem.from_dict(
                    splits_item_data
                )

                splits.append(splits_item)

        on_behalf_of = d.pop("onBehalfOf", UNSET)

        _geolocation = d.pop("geolocation", UNSET)
        geolocation: CreateTransactionBodyGeolocation | Unset
        if isinstance(_geolocation, Unset):
            geolocation = UNSET
        else:
            geolocation = CreateTransactionBodyGeolocation.from_dict(_geolocation)

        _shipping = d.pop("shipping", UNSET)
        shipping: CreateTransactionBodyShipping | Unset
        if isinstance(_shipping, Unset):
            shipping = UNSET
        else:
            shipping = CreateTransactionBodyShipping.from_dict(_shipping)

        _callback = d.pop("callback", UNSET)
        callback: CreateTransactionBodyCallback | Unset
        if isinstance(_callback, Unset):
            callback = UNSET
        else:
            callback = CreateTransactionBodyCallback.from_dict(_callback)

        description = d.pop("description", UNSET)

        external_reference = d.pop("externalReference", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: CreateTransactionBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = CreateTransactionBodyMetadata.from_dict(_metadata)

        _utm = d.pop("utm", UNSET)
        utm: CreateTransactionBodyUtm | Unset
        if isinstance(_utm, Unset):
            utm = UNSET
        else:
            utm = CreateTransactionBodyUtm.from_dict(_utm)

        source = d.pop("source", UNSET)

        create_transaction_body = cls(
            amount=amount,
            payment=payment,
            customer=customer,
            billing=billing,
            items=items,
            discounts=discounts,
            splits=splits,
            on_behalf_of=on_behalf_of,
            geolocation=geolocation,
            shipping=shipping,
            callback=callback,
            description=description,
            external_reference=external_reference,
            metadata=metadata,
            utm=utm,
            source=source,
        )

        create_transaction_body.additional_properties = d
        return create_transaction_body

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
