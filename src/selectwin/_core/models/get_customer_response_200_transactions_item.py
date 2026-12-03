from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_customer_response_200_transactions_item_customer_type_0 import (
        GetCustomerResponse200TransactionsItemCustomerType0,
    )
    from ..models.get_customer_response_200_transactions_item_delivery_type_0 import (
        GetCustomerResponse200TransactionsItemDeliveryType0,
    )
    from ..models.get_customer_response_200_transactions_item_items_summary_type_0 import (
        GetCustomerResponse200TransactionsItemItemsSummaryType0,
    )


T = TypeVar("T", bound="GetCustomerResponse200TransactionsItem")


@_attrs_define
class GetCustomerResponse200TransactionsItem:
    """
    Attributes:
        id (str): Public identifier (tra_/trx_…)
        custom_id (None | str): Your custom id of the charge; `null` on old charges.
        customer_id (None | str): The buyer.
        card_brand (None | str): Card brand; `null` for the other methods.
        amount (str): Amount charged, in cents (as a string).
        original_amount (str): Amount before discounts, in cents (as a string).
        status (str): Status of the charge.
        method (str): Payment method.
        currency (str): Currency (ISO 4217).
        fees (int): Total fees, in cents.
        approved_at (None | str): When the charge was approved; `null` otherwise.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        images (list[str]): Image URLs of the items.
        delivery (GetCustomerResponse200TransactionsItemDeliveryType0 | None): The delivery of the sale, in short (the
            full block is on the read); `null` when the sale has no physical item.
        net (int): What you receive: `amount − fees`, in cents.
        refunded_amount (int): How much of this charge was already refunded, in cents (the settled refunds).
        installments (int | None): Number of installments.
        source (None | str): Where the sale came from: `direct` (the checkout page of your site), `link` (a payment
            link), `api`, `checkout`, `subscription`, `upsell`, `platform-billing`, or the text your integration sent;
            `null` when it was not recorded (old sales).
        checkout_session_id (None | str): The checkout session the sale came from; `null` when it did not come from one.
        payment_link_id (None | str): The payment link the sale came from; `null` when it did not come from one.
        title (None | str): What was bought: the description of the charge or, without one, the name of its first item;
            `null` when it has neither.
        customer (GetCustomerResponse200TransactionsItemCustomerType0 | None): The buyer, in short (the full block, with
            the document and the phone, is on the read); `null` when the charge has none.
        items_summary (GetCustomerResponse200TransactionsItemItemsSummaryType0 | None): The items, in short: the first
            one and how many there are; `null` when the charge has no item.
    """

    id: str
    custom_id: None | str
    customer_id: None | str
    card_brand: None | str
    amount: str
    original_amount: str
    status: str
    method: str
    currency: str
    fees: int
    approved_at: None | str
    updated_at: str
    created_at: str
    images: list[str]
    delivery: GetCustomerResponse200TransactionsItemDeliveryType0 | None
    net: int
    refunded_amount: int
    installments: int | None
    source: None | str
    checkout_session_id: None | str
    payment_link_id: None | str
    title: None | str
    customer: GetCustomerResponse200TransactionsItemCustomerType0 | None
    items_summary: GetCustomerResponse200TransactionsItemItemsSummaryType0 | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_customer_response_200_transactions_item_customer_type_0 import (
            GetCustomerResponse200TransactionsItemCustomerType0,
        )
        from ..models.get_customer_response_200_transactions_item_delivery_type_0 import (
            GetCustomerResponse200TransactionsItemDeliveryType0,
        )
        from ..models.get_customer_response_200_transactions_item_items_summary_type_0 import (
            GetCustomerResponse200TransactionsItemItemsSummaryType0,
        )

        id = self.id

        custom_id: None | str
        custom_id = self.custom_id

        customer_id: None | str
        customer_id = self.customer_id

        card_brand: None | str
        card_brand = self.card_brand

        amount = self.amount

        original_amount = self.original_amount

        status = self.status

        method = self.method

        currency = self.currency

        fees = self.fees

        approved_at: None | str
        approved_at = self.approved_at

        updated_at = self.updated_at

        created_at = self.created_at

        images = self.images

        delivery: dict[str, Any] | None
        if isinstance(
            self.delivery, GetCustomerResponse200TransactionsItemDeliveryType0
        ):
            delivery = self.delivery.to_dict()
        else:
            delivery = self.delivery

        net = self.net

        refunded_amount = self.refunded_amount

        installments: int | None
        installments = self.installments

        source: None | str
        source = self.source

        checkout_session_id: None | str
        checkout_session_id = self.checkout_session_id

        payment_link_id: None | str
        payment_link_id = self.payment_link_id

        title: None | str
        title = self.title

        customer: dict[str, Any] | None
        if isinstance(
            self.customer, GetCustomerResponse200TransactionsItemCustomerType0
        ):
            customer = self.customer.to_dict()
        else:
            customer = self.customer

        items_summary: dict[str, Any] | None
        if isinstance(
            self.items_summary, GetCustomerResponse200TransactionsItemItemsSummaryType0
        ):
            items_summary = self.items_summary.to_dict()
        else:
            items_summary = self.items_summary

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "customId": custom_id,
                "customerId": customer_id,
                "cardBrand": card_brand,
                "amount": amount,
                "originalAmount": original_amount,
                "status": status,
                "method": method,
                "currency": currency,
                "fees": fees,
                "approvedAt": approved_at,
                "updatedAt": updated_at,
                "createdAt": created_at,
                "images": images,
                "delivery": delivery,
                "net": net,
                "refundedAmount": refunded_amount,
                "installments": installments,
                "source": source,
                "checkoutSessionId": checkout_session_id,
                "paymentLinkId": payment_link_id,
                "title": title,
                "customer": customer,
                "itemsSummary": items_summary,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_customer_response_200_transactions_item_customer_type_0 import (
            GetCustomerResponse200TransactionsItemCustomerType0,
        )
        from ..models.get_customer_response_200_transactions_item_delivery_type_0 import (
            GetCustomerResponse200TransactionsItemDeliveryType0,
        )
        from ..models.get_customer_response_200_transactions_item_items_summary_type_0 import (
            GetCustomerResponse200TransactionsItemItemsSummaryType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_custom_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        custom_id = _parse_custom_id(d.pop("customId"))

        def _parse_customer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        customer_id = _parse_customer_id(d.pop("customerId"))

        def _parse_card_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        card_brand = _parse_card_brand(d.pop("cardBrand"))

        amount = d.pop("amount")

        original_amount = d.pop("originalAmount")

        status = d.pop("status")

        method = d.pop("method")

        currency = d.pop("currency")

        fees = d.pop("fees")

        def _parse_approved_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approved_at = _parse_approved_at(d.pop("approvedAt"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        images = cast(list[str], d.pop("images"))

        def _parse_delivery(
            data: object,
        ) -> GetCustomerResponse200TransactionsItemDeliveryType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                delivery_type_0 = (
                    GetCustomerResponse200TransactionsItemDeliveryType0.from_dict(data)
                )

                return delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200TransactionsItemDeliveryType0 | None, data
            )

        delivery = _parse_delivery(d.pop("delivery"))

        net = d.pop("net")

        refunded_amount = d.pop("refundedAmount")

        def _parse_installments(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        installments = _parse_installments(d.pop("installments"))

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        def _parse_checkout_session_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        checkout_session_id = _parse_checkout_session_id(d.pop("checkoutSessionId"))

        def _parse_payment_link_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        payment_link_id = _parse_payment_link_id(d.pop("paymentLinkId"))

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_customer(
            data: object,
        ) -> GetCustomerResponse200TransactionsItemCustomerType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                customer_type_0 = (
                    GetCustomerResponse200TransactionsItemCustomerType0.from_dict(data)
                )

                return customer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200TransactionsItemCustomerType0 | None, data
            )

        customer = _parse_customer(d.pop("customer"))

        def _parse_items_summary(
            data: object,
        ) -> GetCustomerResponse200TransactionsItemItemsSummaryType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                items_summary_type_0 = (
                    GetCustomerResponse200TransactionsItemItemsSummaryType0.from_dict(
                        data
                    )
                )

                return items_summary_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                GetCustomerResponse200TransactionsItemItemsSummaryType0 | None, data
            )

        items_summary = _parse_items_summary(d.pop("itemsSummary"))

        get_customer_response_200_transactions_item = cls(
            id=id,
            custom_id=custom_id,
            customer_id=customer_id,
            card_brand=card_brand,
            amount=amount,
            original_amount=original_amount,
            status=status,
            method=method,
            currency=currency,
            fees=fees,
            approved_at=approved_at,
            updated_at=updated_at,
            created_at=created_at,
            images=images,
            delivery=delivery,
            net=net,
            refunded_amount=refunded_amount,
            installments=installments,
            source=source,
            checkout_session_id=checkout_session_id,
            payment_link_id=payment_link_id,
            title=title,
            customer=customer,
            items_summary=items_summary,
        )

        return get_customer_response_200_transactions_item
