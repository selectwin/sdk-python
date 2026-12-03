from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.get_checkout_session_response_200_currency import (
    GetCheckoutSessionResponse200Currency,
)
from ..models.get_checkout_session_response_200_object import (
    GetCheckoutSessionResponse200Object,
)
from ..models.get_checkout_session_response_200_status import (
    GetCheckoutSessionResponse200Status,
)

if TYPE_CHECKING:
    from ..models.get_checkout_session_response_200_address_type_0 import (
        GetCheckoutSessionResponse200AddressType0,
    )
    from ..models.get_checkout_session_response_200_cookies_type_0 import (
        GetCheckoutSessionResponse200CookiesType0,
    )
    from ..models.get_checkout_session_response_200_coupons_item import (
        GetCheckoutSessionResponse200CouponsItem,
    )
    from ..models.get_checkout_session_response_200_custom_field_answers_type_0_item import (
        GetCheckoutSessionResponse200CustomFieldAnswersType0Item,
    )
    from ..models.get_checkout_session_response_200_custom_fields_type_0 import (
        GetCheckoutSessionResponse200CustomFieldsType0,
    )
    from ..models.get_checkout_session_response_200_customer_type_0 import (
        GetCheckoutSessionResponse200CustomerType0,
    )
    from ..models.get_checkout_session_response_200_installments_type_0 import (
        GetCheckoutSessionResponse200InstallmentsType0,
    )
    from ..models.get_checkout_session_response_200_line_items_item import (
        GetCheckoutSessionResponse200LineItemsItem,
    )
    from ..models.get_checkout_session_response_200_metadata_type_0 import (
        GetCheckoutSessionResponse200MetadataType0,
    )
    from ..models.get_checkout_session_response_200_payment_methods_item_type_1 import (
        GetCheckoutSessionResponse200PaymentMethodsItemType1,
    )
    from ..models.get_checkout_session_response_200_payment_selection_type_0 import (
        GetCheckoutSessionResponse200PaymentSelectionType0,
    )
    from ..models.get_checkout_session_response_200_redirect_urls import (
        GetCheckoutSessionResponse200RedirectUrls,
    )
    from ..models.get_checkout_session_response_200_totals import (
        GetCheckoutSessionResponse200Totals,
    )
    from ..models.get_checkout_session_response_200_utm_type_0 import (
        GetCheckoutSessionResponse200UtmType0,
    )


T = TypeVar("T", bound="GetCheckoutSessionResponse200")


@_attrs_define
class GetCheckoutSessionResponse200:
    """
    Attributes:
        object_ (GetCheckoutSessionResponse200Object): Always `checkout.session`.
        id (str): Public identifier (sess_/ckts_/ses_…)
        url (None | str): URL of the hosted checkout of this session; `null` when none.
        status (GetCheckoutSessionResponse200Status): `active` (the buyer is in the checkout), `completed` (paid),
            `cancelled`, `abandoned` or `expired`.
        abandon_reason (None | str): Why the buyer left, once the session was abandoned: `early_bounce`, `tab_closed`,
            `form_friction`, `payment_invalid_card`, `payment_abandoned` or `distracted_inactive`; `null` otherwise or when
            it could not be told.
        ambient (str): Environment: `live` or `sandbox`.
        source (None | str): Where the session came from; `null` when unknown.
        currency (GetCheckoutSessionResponse200Currency): Always `BRL`.
        line_items (list[GetCheckoutSessionResponse200LineItemsItem]): The cart.
        totals (GetCheckoutSessionResponse200Totals): The totals of the cart; all `null` when it was never priced.
        coupons (list[GetCheckoutSessionResponse200CouponsItem]): Coupons applied.
        customer (GetCheckoutSessionResponse200CustomerType0 | None): The buyer, as filled in; `null` when nothing yet.
        address (GetCheckoutSessionResponse200AddressType0 | None): The address, as filled in; `null` when nothing yet.
        payment_methods (list[GetCheckoutSessionResponse200PaymentMethodsItemType1 | str]): Payment methods offered.
        payment_selection (GetCheckoutSessionResponse200PaymentSelectionType0 | None): The payment method the buyer
            chose; `null` until then.
        installments (GetCheckoutSessionResponse200InstallmentsType0 | None): The installments chosen for this session
            at creation; `null` = the range and the interest of your account.
        redirect_urls (GetCheckoutSessionResponse200RedirectUrls): Where the buyer is sent after the payment, by
            outcome.
        utm (GetCheckoutSessionResponse200UtmType0 | None): Marketing attribution; `null` when none.
        cookies (GetCheckoutSessionResponse200CookiesType0 | None): Tracking cookies of the buyer, keyed by cookie name;
            `null` when none.
        metadata (GetCheckoutSessionResponse200MetadataType0 | None): Your key-value metadata; `null` when none.
        custom_inputs (None): Always `null`.
        custom_fields (GetCheckoutSessionResponse200CustomFieldsType0 | None): Answers of the buyer to the extra fields
            of the checkout, keyed by field id; `null` when none.
        integration_type (None | str): Type of the integration the session belongs to; `null` when none.
        integration_id (None | str): Public id of that integration; `null` when none.
        external_transaction_id (None | str): Your own order id; `null` when none.
        first_initialization (bool): Whether this is the first time the session was initialized.
        online (bool): Whether the buyer is in the checkout right now (a fresh signal from the page).
        expires_at (None | str): When the session expires.
        created_at (str): When the resource was created (ISO 8601, UTC).
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        custom_field_answers (list[GetCheckoutSessionResponse200CustomFieldAnswersType0Item] | None): The answers of the
            buyer to the extra fields, each with the current label of its field: first in the order of the checkout, then
            the answers whose field no longer exists. `null` when there are no answers. Only in the read of one session.
    """

    object_: GetCheckoutSessionResponse200Object
    id: str
    url: None | str
    status: GetCheckoutSessionResponse200Status
    abandon_reason: None | str
    ambient: str
    source: None | str
    currency: GetCheckoutSessionResponse200Currency
    line_items: list[GetCheckoutSessionResponse200LineItemsItem]
    totals: GetCheckoutSessionResponse200Totals
    coupons: list[GetCheckoutSessionResponse200CouponsItem]
    customer: GetCheckoutSessionResponse200CustomerType0 | None
    address: GetCheckoutSessionResponse200AddressType0 | None
    payment_methods: list[GetCheckoutSessionResponse200PaymentMethodsItemType1 | str]
    payment_selection: GetCheckoutSessionResponse200PaymentSelectionType0 | None
    installments: GetCheckoutSessionResponse200InstallmentsType0 | None
    redirect_urls: GetCheckoutSessionResponse200RedirectUrls
    utm: GetCheckoutSessionResponse200UtmType0 | None
    cookies: GetCheckoutSessionResponse200CookiesType0 | None
    metadata: GetCheckoutSessionResponse200MetadataType0 | None
    custom_inputs: None
    custom_fields: GetCheckoutSessionResponse200CustomFieldsType0 | None
    integration_type: None | str
    integration_id: None | str
    external_transaction_id: None | str
    first_initialization: bool
    online: bool
    expires_at: None | str
    created_at: str
    updated_at: str
    custom_field_answers: (
        list[GetCheckoutSessionResponse200CustomFieldAnswersType0Item] | None
    )

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_checkout_session_response_200_address_type_0 import (
            GetCheckoutSessionResponse200AddressType0,
        )
        from ..models.get_checkout_session_response_200_cookies_type_0 import (
            GetCheckoutSessionResponse200CookiesType0,
        )
        from ..models.get_checkout_session_response_200_custom_fields_type_0 import (
            GetCheckoutSessionResponse200CustomFieldsType0,
        )
        from ..models.get_checkout_session_response_200_customer_type_0 import (
            GetCheckoutSessionResponse200CustomerType0,
        )
        from ..models.get_checkout_session_response_200_installments_type_0 import (
            GetCheckoutSessionResponse200InstallmentsType0,
        )
        from ..models.get_checkout_session_response_200_metadata_type_0 import (
            GetCheckoutSessionResponse200MetadataType0,
        )
        from ..models.get_checkout_session_response_200_payment_methods_item_type_1 import (
            GetCheckoutSessionResponse200PaymentMethodsItemType1,
        )
        from ..models.get_checkout_session_response_200_payment_selection_type_0 import (
            GetCheckoutSessionResponse200PaymentSelectionType0,
        )
        from ..models.get_checkout_session_response_200_utm_type_0 import (
            GetCheckoutSessionResponse200UtmType0,
        )

        object_ = self.object_.value

        id = self.id

        url: None | str
        url = self.url

        status = self.status.value

        abandon_reason: None | str
        abandon_reason = self.abandon_reason

        ambient = self.ambient

        source: None | str
        source = self.source

        currency = self.currency.value

        line_items = []
        for line_items_item_data in self.line_items:
            line_items_item = line_items_item_data.to_dict()
            line_items.append(line_items_item)

        totals = self.totals.to_dict()

        coupons = []
        for coupons_item_data in self.coupons:
            coupons_item = coupons_item_data.to_dict()
            coupons.append(coupons_item)

        customer: dict[str, Any] | None
        if isinstance(self.customer, GetCheckoutSessionResponse200CustomerType0):
            customer = self.customer.to_dict()
        else:
            customer = self.customer

        address: dict[str, Any] | None
        if isinstance(self.address, GetCheckoutSessionResponse200AddressType0):
            address = self.address.to_dict()
        else:
            address = self.address

        payment_methods = []
        for payment_methods_item_data in self.payment_methods:
            payment_methods_item: dict[str, Any] | str
            if isinstance(
                payment_methods_item_data,
                GetCheckoutSessionResponse200PaymentMethodsItemType1,
            ):
                payment_methods_item = payment_methods_item_data.to_dict()
            else:
                payment_methods_item = payment_methods_item_data
            payment_methods.append(payment_methods_item)

        payment_selection: dict[str, Any] | None
        if isinstance(
            self.payment_selection, GetCheckoutSessionResponse200PaymentSelectionType0
        ):
            payment_selection = self.payment_selection.to_dict()
        else:
            payment_selection = self.payment_selection

        installments: dict[str, Any] | None
        if isinstance(
            self.installments, GetCheckoutSessionResponse200InstallmentsType0
        ):
            installments = self.installments.to_dict()
        else:
            installments = self.installments

        redirect_urls = self.redirect_urls.to_dict()

        utm: dict[str, Any] | None
        if isinstance(self.utm, GetCheckoutSessionResponse200UtmType0):
            utm = self.utm.to_dict()
        else:
            utm = self.utm

        cookies: dict[str, Any] | None
        if isinstance(self.cookies, GetCheckoutSessionResponse200CookiesType0):
            cookies = self.cookies.to_dict()
        else:
            cookies = self.cookies

        metadata: dict[str, Any] | None
        if isinstance(self.metadata, GetCheckoutSessionResponse200MetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        custom_inputs = self.custom_inputs

        custom_fields: dict[str, Any] | None
        if isinstance(
            self.custom_fields, GetCheckoutSessionResponse200CustomFieldsType0
        ):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        integration_type: None | str
        integration_type = self.integration_type

        integration_id: None | str
        integration_id = self.integration_id

        external_transaction_id: None | str
        external_transaction_id = self.external_transaction_id

        first_initialization = self.first_initialization

        online = self.online

        expires_at: None | str
        expires_at = self.expires_at

        created_at = self.created_at

        updated_at = self.updated_at

        custom_field_answers: list[dict[str, Any]] | None
        if isinstance(self.custom_field_answers, list):
            custom_field_answers = []
            for custom_field_answers_type_0_item_data in self.custom_field_answers:
                custom_field_answers_type_0_item = (
                    custom_field_answers_type_0_item_data.to_dict()
                )
                custom_field_answers.append(custom_field_answers_type_0_item)

        else:
            custom_field_answers = self.custom_field_answers

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "url": url,
                "status": status,
                "abandonReason": abandon_reason,
                "ambient": ambient,
                "source": source,
                "currency": currency,
                "lineItems": line_items,
                "totals": totals,
                "coupons": coupons,
                "customer": customer,
                "address": address,
                "paymentMethods": payment_methods,
                "paymentSelection": payment_selection,
                "installments": installments,
                "redirectUrls": redirect_urls,
                "utm": utm,
                "cookies": cookies,
                "metadata": metadata,
                "customInputs": custom_inputs,
                "customFields": custom_fields,
                "integrationType": integration_type,
                "integrationId": integration_id,
                "externalTransactionId": external_transaction_id,
                "firstInitialization": first_initialization,
                "online": online,
                "expiresAt": expires_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "customFieldAnswers": custom_field_answers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_checkout_session_response_200_address_type_0 import (
            GetCheckoutSessionResponse200AddressType0,
        )
        from ..models.get_checkout_session_response_200_cookies_type_0 import (
            GetCheckoutSessionResponse200CookiesType0,
        )
        from ..models.get_checkout_session_response_200_coupons_item import (
            GetCheckoutSessionResponse200CouponsItem,
        )
        from ..models.get_checkout_session_response_200_custom_field_answers_type_0_item import (
            GetCheckoutSessionResponse200CustomFieldAnswersType0Item,
        )
        from ..models.get_checkout_session_response_200_custom_fields_type_0 import (
            GetCheckoutSessionResponse200CustomFieldsType0,
        )
        from ..models.get_checkout_session_response_200_customer_type_0 import (
            GetCheckoutSessionResponse200CustomerType0,
        )
        from ..models.get_checkout_session_response_200_installments_type_0 import (
            GetCheckoutSessionResponse200InstallmentsType0,
        )
        from ..models.get_checkout_session_response_200_line_items_item import (
            GetCheckoutSessionResponse200LineItemsItem,
        )
        from ..models.get_checkout_session_response_200_metadata_type_0 import (
            GetCheckoutSessionResponse200MetadataType0,
        )
        from ..models.get_checkout_session_response_200_payment_methods_item_type_1 import (
            GetCheckoutSessionResponse200PaymentMethodsItemType1,
        )
        from ..models.get_checkout_session_response_200_payment_selection_type_0 import (
            GetCheckoutSessionResponse200PaymentSelectionType0,
        )
        from ..models.get_checkout_session_response_200_redirect_urls import (
            GetCheckoutSessionResponse200RedirectUrls,
        )
        from ..models.get_checkout_session_response_200_totals import (
            GetCheckoutSessionResponse200Totals,
        )
        from ..models.get_checkout_session_response_200_utm_type_0 import (
            GetCheckoutSessionResponse200UtmType0,
        )

        d = dict(src_dict)
        object_ = GetCheckoutSessionResponse200Object(d.pop("object"))

        id = d.pop("id")

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        status = GetCheckoutSessionResponse200Status(d.pop("status"))

        def _parse_abandon_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        abandon_reason = _parse_abandon_reason(d.pop("abandonReason"))

        ambient = d.pop("ambient")

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        currency = GetCheckoutSessionResponse200Currency(d.pop("currency"))

        line_items = []
        _line_items = d.pop("lineItems")
        for line_items_item_data in _line_items:
            line_items_item = GetCheckoutSessionResponse200LineItemsItem.from_dict(
                line_items_item_data
            )

            line_items.append(line_items_item)

        totals = GetCheckoutSessionResponse200Totals.from_dict(d.pop("totals"))

        coupons = []
        _coupons = d.pop("coupons")
        for coupons_item_data in _coupons:
            coupons_item = GetCheckoutSessionResponse200CouponsItem.from_dict(
                coupons_item_data
            )

            coupons.append(coupons_item)

        def _parse_customer(
            data: object,
        ) -> GetCheckoutSessionResponse200CustomerType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                customer_type_0 = GetCheckoutSessionResponse200CustomerType0.from_dict(
                    data
                )

                return customer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200CustomerType0 | None, data)

        customer = _parse_customer(d.pop("customer"))

        def _parse_address(
            data: object,
        ) -> GetCheckoutSessionResponse200AddressType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                address_type_0 = GetCheckoutSessionResponse200AddressType0.from_dict(
                    data
                )

                return address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200AddressType0 | None, data)

        address = _parse_address(d.pop("address"))

        payment_methods = []
        _payment_methods = d.pop("paymentMethods")
        for payment_methods_item_data in _payment_methods:

            def _parse_payment_methods_item(
                data: object,
            ) -> GetCheckoutSessionResponse200PaymentMethodsItemType1 | str:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    payment_methods_item_type_1 = (
                        GetCheckoutSessionResponse200PaymentMethodsItemType1.from_dict(
                            data
                        )
                    )

                    return payment_methods_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(
                    GetCheckoutSessionResponse200PaymentMethodsItemType1 | str, data
                )

            payment_methods_item = _parse_payment_methods_item(
                payment_methods_item_data
            )

            payment_methods.append(payment_methods_item)

        def _parse_payment_selection(
            data: object,
        ) -> GetCheckoutSessionResponse200PaymentSelectionType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_selection_type_0 = (
                    GetCheckoutSessionResponse200PaymentSelectionType0.from_dict(data)
                )

                return payment_selection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200PaymentSelectionType0 | None, data)

        payment_selection = _parse_payment_selection(d.pop("paymentSelection"))

        def _parse_installments(
            data: object,
        ) -> GetCheckoutSessionResponse200InstallmentsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                installments_type_0 = (
                    GetCheckoutSessionResponse200InstallmentsType0.from_dict(data)
                )

                return installments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200InstallmentsType0 | None, data)

        installments = _parse_installments(d.pop("installments"))

        redirect_urls = GetCheckoutSessionResponse200RedirectUrls.from_dict(
            d.pop("redirectUrls")
        )

        def _parse_utm(data: object) -> GetCheckoutSessionResponse200UtmType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                utm_type_0 = GetCheckoutSessionResponse200UtmType0.from_dict(data)

                return utm_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200UtmType0 | None, data)

        utm = _parse_utm(d.pop("utm"))

        def _parse_cookies(
            data: object,
        ) -> GetCheckoutSessionResponse200CookiesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cookies_type_0 = GetCheckoutSessionResponse200CookiesType0.from_dict(
                    data
                )

                return cookies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200CookiesType0 | None, data)

        cookies = _parse_cookies(d.pop("cookies"))

        def _parse_metadata(
            data: object,
        ) -> GetCheckoutSessionResponse200MetadataType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = GetCheckoutSessionResponse200MetadataType0.from_dict(
                    data
                )

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200MetadataType0 | None, data)

        metadata = _parse_metadata(d.pop("metadata"))

        custom_inputs = d.pop("customInputs")

        def _parse_custom_fields(
            data: object,
        ) -> GetCheckoutSessionResponse200CustomFieldsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = (
                    GetCheckoutSessionResponse200CustomFieldsType0.from_dict(data)
                )

                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCheckoutSessionResponse200CustomFieldsType0 | None, data)

        custom_fields = _parse_custom_fields(d.pop("customFields"))

        def _parse_integration_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        integration_type = _parse_integration_type(d.pop("integrationType"))

        def _parse_integration_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        integration_id = _parse_integration_id(d.pop("integrationId"))

        def _parse_external_transaction_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_transaction_id = _parse_external_transaction_id(
            d.pop("externalTransactionId")
        )

        first_initialization = d.pop("firstInitialization")

        online = d.pop("online")

        def _parse_expires_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expires_at = _parse_expires_at(d.pop("expiresAt"))

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        def _parse_custom_field_answers(
            data: object,
        ) -> list[GetCheckoutSessionResponse200CustomFieldAnswersType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_field_answers_type_0 = []
                _custom_field_answers_type_0 = data
                for (
                    custom_field_answers_type_0_item_data
                ) in _custom_field_answers_type_0:
                    custom_field_answers_type_0_item = GetCheckoutSessionResponse200CustomFieldAnswersType0Item.from_dict(
                        custom_field_answers_type_0_item_data
                    )

                    custom_field_answers_type_0.append(custom_field_answers_type_0_item)

                return custom_field_answers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[GetCheckoutSessionResponse200CustomFieldAnswersType0Item] | None,
                data,
            )

        custom_field_answers = _parse_custom_field_answers(d.pop("customFieldAnswers"))

        get_checkout_session_response_200 = cls(
            object_=object_,
            id=id,
            url=url,
            status=status,
            abandon_reason=abandon_reason,
            ambient=ambient,
            source=source,
            currency=currency,
            line_items=line_items,
            totals=totals,
            coupons=coupons,
            customer=customer,
            address=address,
            payment_methods=payment_methods,
            payment_selection=payment_selection,
            installments=installments,
            redirect_urls=redirect_urls,
            utm=utm,
            cookies=cookies,
            metadata=metadata,
            custom_inputs=custom_inputs,
            custom_fields=custom_fields,
            integration_type=integration_type,
            integration_id=integration_id,
            external_transaction_id=external_transaction_id,
            first_initialization=first_initialization,
            online=online,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            custom_field_answers=custom_field_answers,
        )

        return get_checkout_session_response_200
