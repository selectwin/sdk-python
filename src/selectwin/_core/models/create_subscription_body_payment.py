from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_subscription_body_payment_method import (
    CreateSubscriptionBodyPaymentMethod,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_subscription_body_payment_billet import (
        CreateSubscriptionBodyPaymentBillet,
    )
    from ..models.create_subscription_body_payment_card import (
        CreateSubscriptionBodyPaymentCard,
    )
    from ..models.create_subscription_body_payment_pix import (
        CreateSubscriptionBodyPaymentPix,
    )


T = TypeVar("T", bound="CreateSubscriptionBodyPayment")


@_attrs_define
class CreateSubscriptionBodyPayment:
    """How each cycle is charged.

    **Rule:** With `method=credit`, `card` is **required** (`card.id` of a saved card, or the full inline card:
    holderName, expirationMonth, expirationYear, numbering, securityCode).

        Attributes:
            method (CreateSubscriptionBodyPaymentMethod | Unset): `credit` charges the saved card every cycle; `pix` and
                `billet` issue a fresh QR code / boleto every cycle for the buyer to pay. Default:
                CreateSubscriptionBodyPaymentMethod.CREDIT.
            card (CreateSubscriptionBodyPaymentCard | Unset): The card of a credit charge: a saved card (`id`), a token
                minted in the buyer browser (`token`), or the full card inline. The inline card is tokenized before the charge.
            installments (int | Unset): Installments of each cycle charge (credit only). Default: 1.
            pix (CreateSubscriptionBodyPaymentPix | Unset): Pix options.
            billet (CreateSubscriptionBodyPaymentBillet | Unset): Boleto options.
    """

    method: CreateSubscriptionBodyPaymentMethod | Unset = (
        CreateSubscriptionBodyPaymentMethod.CREDIT
    )
    card: CreateSubscriptionBodyPaymentCard | Unset = UNSET
    installments: int | Unset = 1
    pix: CreateSubscriptionBodyPaymentPix | Unset = UNSET
    billet: CreateSubscriptionBodyPaymentBillet | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        installments = self.installments

        pix: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pix, Unset):
            pix = self.pix.to_dict()

        billet: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billet, Unset):
            billet = self.billet.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if card is not UNSET:
            field_dict["card"] = card
        if installments is not UNSET:
            field_dict["installments"] = installments
        if pix is not UNSET:
            field_dict["pix"] = pix
        if billet is not UNSET:
            field_dict["billet"] = billet

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_subscription_body_payment_billet import (
            CreateSubscriptionBodyPaymentBillet,
        )
        from ..models.create_subscription_body_payment_card import (
            CreateSubscriptionBodyPaymentCard,
        )
        from ..models.create_subscription_body_payment_pix import (
            CreateSubscriptionBodyPaymentPix,
        )

        d = dict(src_dict)
        _method = d.pop("method", UNSET)
        method: CreateSubscriptionBodyPaymentMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = CreateSubscriptionBodyPaymentMethod(_method)

        _card = d.pop("card", UNSET)
        card: CreateSubscriptionBodyPaymentCard | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = CreateSubscriptionBodyPaymentCard.from_dict(_card)

        installments = d.pop("installments", UNSET)

        _pix = d.pop("pix", UNSET)
        pix: CreateSubscriptionBodyPaymentPix | Unset
        if isinstance(_pix, Unset):
            pix = UNSET
        else:
            pix = CreateSubscriptionBodyPaymentPix.from_dict(_pix)

        _billet = d.pop("billet", UNSET)
        billet: CreateSubscriptionBodyPaymentBillet | Unset
        if isinstance(_billet, Unset):
            billet = UNSET
        else:
            billet = CreateSubscriptionBodyPaymentBillet.from_dict(_billet)

        create_subscription_body_payment = cls(
            method=method,
            card=card,
            installments=installments,
            pix=pix,
            billet=billet,
        )

        create_subscription_body_payment.additional_properties = d
        return create_subscription_body_payment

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
