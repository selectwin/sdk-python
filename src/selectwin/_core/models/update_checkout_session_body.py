from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_checkout_session_body_ambient import (
    UpdateCheckoutSessionBodyAmbient,
)
from ..models.update_checkout_session_body_status import UpdateCheckoutSessionBodyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_checkout_session_body_address import (
        UpdateCheckoutSessionBodyAddress,
    )
    from ..models.update_checkout_session_body_client import (
        UpdateCheckoutSessionBodyClient,
    )
    from ..models.update_checkout_session_body_cookies import (
        UpdateCheckoutSessionBodyCookies,
    )
    from ..models.update_checkout_session_body_coupons_item_type_1 import (
        UpdateCheckoutSessionBodyCouponsItemType1,
    )
    from ..models.update_checkout_session_body_customer import (
        UpdateCheckoutSessionBodyCustomer,
    )
    from ..models.update_checkout_session_body_items_item import (
        UpdateCheckoutSessionBodyItemsItem,
    )
    from ..models.update_checkout_session_body_line_items_item import (
        UpdateCheckoutSessionBodyLineItemsItem,
    )
    from ..models.update_checkout_session_body_metadata import (
        UpdateCheckoutSessionBodyMetadata,
    )
    from ..models.update_checkout_session_body_payment_methods_item_type_1 import (
        UpdateCheckoutSessionBodyPaymentMethodsItemType1,
    )
    from ..models.update_checkout_session_body_redirect_urls import (
        UpdateCheckoutSessionBodyRedirectUrls,
    )
    from ..models.update_checkout_session_body_shipping_delivery import (
        UpdateCheckoutSessionBodyShippingDelivery,
    )
    from ..models.update_checkout_session_body_utm import UpdateCheckoutSessionBodyUtm


T = TypeVar("T", bound="UpdateCheckoutSessionBody")


@_attrs_define
class UpdateCheckoutSessionBody:
    """
    Attributes:
        items (list[UpdateCheckoutSessionBodyItemsItem] | Unset): The cart: one object per line (`id` of the variant,
            `quantity`…). Validated against your catalog when the session is submitted for payment.
        line_items (list[UpdateCheckoutSessionBodyLineItemsItem] | Unset): Alias of `items`.
        expires_at (datetime.datetime | Unset): When the session expires; derived from your settings when omitted.
        customer (UpdateCheckoutSessionBodyCustomer | Unset): The buyer, as filled in so far (free JSON).
        address (UpdateCheckoutSessionBodyAddress | Unset): The address, as filled in so far (free JSON).
        client (UpdateCheckoutSessionBodyClient | Unset): Client data, including the UTM of the first visit (free JSON;
            immutable after the first initialization).
        cookies (UpdateCheckoutSessionBodyCookies | Unset): Tracking cookies of the buyer, keyed by cookie name (`_fbp`,
            `_fbc`, `_ga`, `gclid`…), for pixel attribution.
        coupons (list[str | UpdateCheckoutSessionBodyCouponsItemType1] | Unset): Coupons applied: codes, or objects with
            `code`.
        payment_methods (list[str | UpdateCheckoutSessionBodyPaymentMethodsItemType1] | Unset): Payment methods offered
            in this session.
        redirect_urls (UpdateCheckoutSessionBodyRedirectUrls | Unset): Where the buyer is sent after the payment, by
            outcome (`paid`, `refused`, `pending`): `https://` URLs; empty or `null` = not set.
        shipping_delivery (UpdateCheckoutSessionBodyShippingDelivery | Unset): The shipping option chosen (free JSON).
        source (str | Unset): Where the session came from (free text, up to 20 characters). `platform-billing`,
            `subscription` and `upsell` are reserved.
        language (str | Unset): Language of the buyer (e.g. `pt-BR`).
        timezone (str | Unset): Time zone of the buyer (e.g. `America/Sao_Paulo`).
        total_amount (int | Unset): Cart total, in cents.
        total_discount (int | Unset): Total discount, in cents.
        total_shipping (int | Unset): Shipping total, in cents.
        total_tax (int | Unset): Tax total, in cents.
        utm (UpdateCheckoutSessionBodyUtm | Unset): Marketing attribution (`source`, `medium`, `campaign`, `content`,
            `term`). Captured once; immutable on update.
        metadata (UpdateCheckoutSessionBodyMetadata | Unset): Your key-value metadata.
        integration_type (str | Unset): Type of the integration the session belongs to: the type slug of the integration
            that generated it.
        integration_id (str | Unset): Public id of that integration.
        external_transaction_id (str | Unset): Your own order id for this session.
        on_behalf_of (str | Unset): Marketplace: the charge this session settles is made ON this sub-account of yours
            (it becomes the merchant of record); your platform fee is collected as a split.
        ambient (UpdateCheckoutSessionBodyAmbient | Unset): Accepted for compatibility; the environment always comes
            from your credential.
        status (UpdateCheckoutSessionBodyStatus | Unset): Mark the session `abandoned`, or back to `active`.
    """

    items: list[UpdateCheckoutSessionBodyItemsItem] | Unset = UNSET
    line_items: list[UpdateCheckoutSessionBodyLineItemsItem] | Unset = UNSET
    expires_at: datetime.datetime | Unset = UNSET
    customer: UpdateCheckoutSessionBodyCustomer | Unset = UNSET
    address: UpdateCheckoutSessionBodyAddress | Unset = UNSET
    client: UpdateCheckoutSessionBodyClient | Unset = UNSET
    cookies: UpdateCheckoutSessionBodyCookies | Unset = UNSET
    coupons: list[str | UpdateCheckoutSessionBodyCouponsItemType1] | Unset = UNSET
    payment_methods: (
        list[str | UpdateCheckoutSessionBodyPaymentMethodsItemType1] | Unset
    ) = UNSET
    redirect_urls: UpdateCheckoutSessionBodyRedirectUrls | Unset = UNSET
    shipping_delivery: UpdateCheckoutSessionBodyShippingDelivery | Unset = UNSET
    source: str | Unset = UNSET
    language: str | Unset = UNSET
    timezone: str | Unset = UNSET
    total_amount: int | Unset = UNSET
    total_discount: int | Unset = UNSET
    total_shipping: int | Unset = UNSET
    total_tax: int | Unset = UNSET
    utm: UpdateCheckoutSessionBodyUtm | Unset = UNSET
    metadata: UpdateCheckoutSessionBodyMetadata | Unset = UNSET
    integration_type: str | Unset = UNSET
    integration_id: str | Unset = UNSET
    external_transaction_id: str | Unset = UNSET
    on_behalf_of: str | Unset = UNSET
    ambient: UpdateCheckoutSessionBodyAmbient | Unset = UNSET
    status: UpdateCheckoutSessionBodyStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_checkout_session_body_coupons_item_type_1 import (
            UpdateCheckoutSessionBodyCouponsItemType1,
        )
        from ..models.update_checkout_session_body_payment_methods_item_type_1 import (
            UpdateCheckoutSessionBodyPaymentMethodsItemType1,
        )

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        expires_at: str | Unset = UNSET
        if not isinstance(self.expires_at, Unset):
            expires_at = self.expires_at.isoformat()

        customer: dict[str, Any] | Unset = UNSET
        if not isinstance(self.customer, Unset):
            customer = self.customer.to_dict()

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        client: dict[str, Any] | Unset = UNSET
        if not isinstance(self.client, Unset):
            client = self.client.to_dict()

        cookies: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cookies, Unset):
            cookies = self.cookies.to_dict()

        coupons: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.coupons, Unset):
            coupons = []
            for coupons_item_data in self.coupons:
                coupons_item: dict[str, Any] | str
                if isinstance(
                    coupons_item_data, UpdateCheckoutSessionBodyCouponsItemType1
                ):
                    coupons_item = coupons_item_data.to_dict()
                else:
                    coupons_item = coupons_item_data
                coupons.append(coupons_item)

        payment_methods: list[dict[str, Any] | str] | Unset = UNSET
        if not isinstance(self.payment_methods, Unset):
            payment_methods = []
            for payment_methods_item_data in self.payment_methods:
                payment_methods_item: dict[str, Any] | str
                if isinstance(
                    payment_methods_item_data,
                    UpdateCheckoutSessionBodyPaymentMethodsItemType1,
                ):
                    payment_methods_item = payment_methods_item_data.to_dict()
                else:
                    payment_methods_item = payment_methods_item_data
                payment_methods.append(payment_methods_item)

        redirect_urls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.redirect_urls, Unset):
            redirect_urls = self.redirect_urls.to_dict()

        shipping_delivery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.shipping_delivery, Unset):
            shipping_delivery = self.shipping_delivery.to_dict()

        source = self.source

        language = self.language

        timezone = self.timezone

        total_amount = self.total_amount

        total_discount = self.total_discount

        total_shipping = self.total_shipping

        total_tax = self.total_tax

        utm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.utm, Unset):
            utm = self.utm.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        integration_type = self.integration_type

        integration_id = self.integration_id

        external_transaction_id = self.external_transaction_id

        on_behalf_of = self.on_behalf_of

        ambient: str | Unset = UNSET
        if not isinstance(self.ambient, Unset):
            ambient = self.ambient.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if customer is not UNSET:
            field_dict["customer"] = customer
        if address is not UNSET:
            field_dict["address"] = address
        if client is not UNSET:
            field_dict["client"] = client
        if cookies is not UNSET:
            field_dict["cookies"] = cookies
        if coupons is not UNSET:
            field_dict["coupons"] = coupons
        if payment_methods is not UNSET:
            field_dict["paymentMethods"] = payment_methods
        if redirect_urls is not UNSET:
            field_dict["redirectUrls"] = redirect_urls
        if shipping_delivery is not UNSET:
            field_dict["shippingDelivery"] = shipping_delivery
        if source is not UNSET:
            field_dict["source"] = source
        if language is not UNSET:
            field_dict["language"] = language
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if total_discount is not UNSET:
            field_dict["totalDiscount"] = total_discount
        if total_shipping is not UNSET:
            field_dict["totalShipping"] = total_shipping
        if total_tax is not UNSET:
            field_dict["totalTax"] = total_tax
        if utm is not UNSET:
            field_dict["utm"] = utm
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if integration_type is not UNSET:
            field_dict["integrationType"] = integration_type
        if integration_id is not UNSET:
            field_dict["integrationId"] = integration_id
        if external_transaction_id is not UNSET:
            field_dict["externalTransactionId"] = external_transaction_id
        if on_behalf_of is not UNSET:
            field_dict["onBehalfOf"] = on_behalf_of
        if ambient is not UNSET:
            field_dict["ambient"] = ambient
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_checkout_session_body_address import (
            UpdateCheckoutSessionBodyAddress,
        )
        from ..models.update_checkout_session_body_client import (
            UpdateCheckoutSessionBodyClient,
        )
        from ..models.update_checkout_session_body_cookies import (
            UpdateCheckoutSessionBodyCookies,
        )
        from ..models.update_checkout_session_body_coupons_item_type_1 import (
            UpdateCheckoutSessionBodyCouponsItemType1,
        )
        from ..models.update_checkout_session_body_customer import (
            UpdateCheckoutSessionBodyCustomer,
        )
        from ..models.update_checkout_session_body_items_item import (
            UpdateCheckoutSessionBodyItemsItem,
        )
        from ..models.update_checkout_session_body_line_items_item import (
            UpdateCheckoutSessionBodyLineItemsItem,
        )
        from ..models.update_checkout_session_body_metadata import (
            UpdateCheckoutSessionBodyMetadata,
        )
        from ..models.update_checkout_session_body_payment_methods_item_type_1 import (
            UpdateCheckoutSessionBodyPaymentMethodsItemType1,
        )
        from ..models.update_checkout_session_body_redirect_urls import (
            UpdateCheckoutSessionBodyRedirectUrls,
        )
        from ..models.update_checkout_session_body_shipping_delivery import (
            UpdateCheckoutSessionBodyShippingDelivery,
        )
        from ..models.update_checkout_session_body_utm import (
            UpdateCheckoutSessionBodyUtm,
        )

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[UpdateCheckoutSessionBodyItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = UpdateCheckoutSessionBodyItemsItem.from_dict(
                    items_item_data
                )

                items.append(items_item)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[UpdateCheckoutSessionBodyLineItemsItem] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = UpdateCheckoutSessionBodyLineItemsItem.from_dict(
                    line_items_item_data
                )

                line_items.append(line_items_item)

        _expires_at = d.pop("expiresAt", UNSET)
        expires_at: datetime.datetime | Unset
        if isinstance(_expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = datetime.datetime.fromisoformat(_expires_at)

        _customer = d.pop("customer", UNSET)
        customer: UpdateCheckoutSessionBodyCustomer | Unset
        if isinstance(_customer, Unset):
            customer = UNSET
        else:
            customer = UpdateCheckoutSessionBodyCustomer.from_dict(_customer)

        _address = d.pop("address", UNSET)
        address: UpdateCheckoutSessionBodyAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = UpdateCheckoutSessionBodyAddress.from_dict(_address)

        _client = d.pop("client", UNSET)
        client: UpdateCheckoutSessionBodyClient | Unset
        if isinstance(_client, Unset):
            client = UNSET
        else:
            client = UpdateCheckoutSessionBodyClient.from_dict(_client)

        _cookies = d.pop("cookies", UNSET)
        cookies: UpdateCheckoutSessionBodyCookies | Unset
        if isinstance(_cookies, Unset):
            cookies = UNSET
        else:
            cookies = UpdateCheckoutSessionBodyCookies.from_dict(_cookies)

        _coupons = d.pop("coupons", UNSET)
        coupons: list[str | UpdateCheckoutSessionBodyCouponsItemType1] | Unset = UNSET
        if _coupons is not UNSET:
            coupons = []
            for coupons_item_data in _coupons:

                def _parse_coupons_item(
                    data: object,
                ) -> str | UpdateCheckoutSessionBodyCouponsItemType1:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        coupons_item_type_1 = (
                            UpdateCheckoutSessionBodyCouponsItemType1.from_dict(data)
                        )

                        return coupons_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(str | UpdateCheckoutSessionBodyCouponsItemType1, data)

                coupons_item = _parse_coupons_item(coupons_item_data)

                coupons.append(coupons_item)

        _payment_methods = d.pop("paymentMethods", UNSET)
        payment_methods: (
            list[str | UpdateCheckoutSessionBodyPaymentMethodsItemType1] | Unset
        ) = UNSET
        if _payment_methods is not UNSET:
            payment_methods = []
            for payment_methods_item_data in _payment_methods:

                def _parse_payment_methods_item(
                    data: object,
                ) -> str | UpdateCheckoutSessionBodyPaymentMethodsItemType1:
                    try:
                        if not isinstance(data, dict):
                            raise TypeError()
                        payment_methods_item_type_1 = (
                            UpdateCheckoutSessionBodyPaymentMethodsItemType1.from_dict(
                                data
                            )
                        )

                        return payment_methods_item_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(
                        str | UpdateCheckoutSessionBodyPaymentMethodsItemType1, data
                    )

                payment_methods_item = _parse_payment_methods_item(
                    payment_methods_item_data
                )

                payment_methods.append(payment_methods_item)

        _redirect_urls = d.pop("redirectUrls", UNSET)
        redirect_urls: UpdateCheckoutSessionBodyRedirectUrls | Unset
        if isinstance(_redirect_urls, Unset):
            redirect_urls = UNSET
        else:
            redirect_urls = UpdateCheckoutSessionBodyRedirectUrls.from_dict(
                _redirect_urls
            )

        _shipping_delivery = d.pop("shippingDelivery", UNSET)
        shipping_delivery: UpdateCheckoutSessionBodyShippingDelivery | Unset
        if isinstance(_shipping_delivery, Unset):
            shipping_delivery = UNSET
        else:
            shipping_delivery = UpdateCheckoutSessionBodyShippingDelivery.from_dict(
                _shipping_delivery
            )

        source = d.pop("source", UNSET)

        language = d.pop("language", UNSET)

        timezone = d.pop("timezone", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        total_discount = d.pop("totalDiscount", UNSET)

        total_shipping = d.pop("totalShipping", UNSET)

        total_tax = d.pop("totalTax", UNSET)

        _utm = d.pop("utm", UNSET)
        utm: UpdateCheckoutSessionBodyUtm | Unset
        if isinstance(_utm, Unset):
            utm = UNSET
        else:
            utm = UpdateCheckoutSessionBodyUtm.from_dict(_utm)

        _metadata = d.pop("metadata", UNSET)
        metadata: UpdateCheckoutSessionBodyMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = UpdateCheckoutSessionBodyMetadata.from_dict(_metadata)

        integration_type = d.pop("integrationType", UNSET)

        integration_id = d.pop("integrationId", UNSET)

        external_transaction_id = d.pop("externalTransactionId", UNSET)

        on_behalf_of = d.pop("onBehalfOf", UNSET)

        _ambient = d.pop("ambient", UNSET)
        ambient: UpdateCheckoutSessionBodyAmbient | Unset
        if isinstance(_ambient, Unset):
            ambient = UNSET
        else:
            ambient = UpdateCheckoutSessionBodyAmbient(_ambient)

        _status = d.pop("status", UNSET)
        status: UpdateCheckoutSessionBodyStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = UpdateCheckoutSessionBodyStatus(_status)

        update_checkout_session_body = cls(
            items=items,
            line_items=line_items,
            expires_at=expires_at,
            customer=customer,
            address=address,
            client=client,
            cookies=cookies,
            coupons=coupons,
            payment_methods=payment_methods,
            redirect_urls=redirect_urls,
            shipping_delivery=shipping_delivery,
            source=source,
            language=language,
            timezone=timezone,
            total_amount=total_amount,
            total_discount=total_discount,
            total_shipping=total_shipping,
            total_tax=total_tax,
            utm=utm,
            metadata=metadata,
            integration_type=integration_type,
            integration_id=integration_id,
            external_transaction_id=external_transaction_id,
            on_behalf_of=on_behalf_of,
            ambient=ambient,
            status=status,
        )

        update_checkout_session_body.additional_properties = d
        return update_checkout_session_body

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
