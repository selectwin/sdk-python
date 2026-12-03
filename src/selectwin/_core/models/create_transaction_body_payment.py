from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_transaction_body_payment_method import (
    CreateTransactionBodyPaymentMethod,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_transaction_body_payment_billet import (
        CreateTransactionBodyPaymentBillet,
    )
    from ..models.create_transaction_body_payment_card import (
        CreateTransactionBodyPaymentCard,
    )
    from ..models.create_transaction_body_payment_nupay import (
        CreateTransactionBodyPaymentNupay,
    )
    from ..models.create_transaction_body_payment_pix import (
        CreateTransactionBodyPaymentPix,
    )


T = TypeVar("T", bound="CreateTransactionBodyPayment")


@_attrs_define
class CreateTransactionBodyPayment:
    """How to charge.

    **Rule:** With `method=credit`, `card` is **required** (`card.id` of a saved card, or the full inline card:
    holderName, expirationMonth, expirationYear, numbering, securityCode).

        Attributes:
            method (CreateTransactionBodyPaymentMethod): Payment method: `credit` (card), `pix`, `billet` (boleto) or
                `nupay`.
            currency (str | Unset): ISO 4217 currency code Default: 'BRL'.
            installments (int | Unset): Number of installments (credit only). The ceiling is the one configured on your
                account. Default: 1.
            capture (bool | Unset): `true` (default) captures right away; `false` only pre-authorizes — capture later with
                `POST /v1/transactions/{id}/capture`. Default: True.
            finance_installments (bool | Unset): `true` (default): the buyer pays the installment interest configured on
                your account, so `amount` is inflated to the financed total — exactly as the simulator shows. Send `false` only
                when `amount` already is the financed total. Default: True.
            card (CreateTransactionBodyPaymentCard | Unset): The card of a credit charge: a saved card (`id`), a token
                minted in the buyer browser (`token`), or the full card inline. The inline card is tokenized before the charge.
            pix (CreateTransactionBodyPaymentPix | Unset): Pix options.
            nupay (CreateTransactionBodyPaymentNupay | Unset): NuPay options — required with `method=nupay`. The charge
                comes back with `payment.nupayPaymentUrl`, where the buyer approves it.
            billet (CreateTransactionBodyPaymentBillet | Unset): Boleto options.
    """

    method: CreateTransactionBodyPaymentMethod
    currency: str | Unset = "BRL"
    installments: int | Unset = 1
    capture: bool | Unset = True
    finance_installments: bool | Unset = True
    card: CreateTransactionBodyPaymentCard | Unset = UNSET
    pix: CreateTransactionBodyPaymentPix | Unset = UNSET
    nupay: CreateTransactionBodyPaymentNupay | Unset = UNSET
    billet: CreateTransactionBodyPaymentBillet | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method = self.method.value

        currency = self.currency

        installments = self.installments

        capture = self.capture

        finance_installments = self.finance_installments

        card: dict[str, Any] | Unset = UNSET
        if not isinstance(self.card, Unset):
            card = self.card.to_dict()

        pix: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pix, Unset):
            pix = self.pix.to_dict()

        nupay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.nupay, Unset):
            nupay = self.nupay.to_dict()

        billet: dict[str, Any] | Unset = UNSET
        if not isinstance(self.billet, Unset):
            billet = self.billet.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if installments is not UNSET:
            field_dict["installments"] = installments
        if capture is not UNSET:
            field_dict["capture"] = capture
        if finance_installments is not UNSET:
            field_dict["financeInstallments"] = finance_installments
        if card is not UNSET:
            field_dict["card"] = card
        if pix is not UNSET:
            field_dict["pix"] = pix
        if nupay is not UNSET:
            field_dict["nupay"] = nupay
        if billet is not UNSET:
            field_dict["billet"] = billet

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_transaction_body_payment_billet import (
            CreateTransactionBodyPaymentBillet,
        )
        from ..models.create_transaction_body_payment_card import (
            CreateTransactionBodyPaymentCard,
        )
        from ..models.create_transaction_body_payment_nupay import (
            CreateTransactionBodyPaymentNupay,
        )
        from ..models.create_transaction_body_payment_pix import (
            CreateTransactionBodyPaymentPix,
        )

        d = dict(src_dict)
        method = CreateTransactionBodyPaymentMethod(d.pop("method"))

        currency = d.pop("currency", UNSET)

        installments = d.pop("installments", UNSET)

        capture = d.pop("capture", UNSET)

        finance_installments = d.pop("financeInstallments", UNSET)

        _card = d.pop("card", UNSET)
        card: CreateTransactionBodyPaymentCard | Unset
        if isinstance(_card, Unset):
            card = UNSET
        else:
            card = CreateTransactionBodyPaymentCard.from_dict(_card)

        _pix = d.pop("pix", UNSET)
        pix: CreateTransactionBodyPaymentPix | Unset
        if isinstance(_pix, Unset):
            pix = UNSET
        else:
            pix = CreateTransactionBodyPaymentPix.from_dict(_pix)

        _nupay = d.pop("nupay", UNSET)
        nupay: CreateTransactionBodyPaymentNupay | Unset
        if isinstance(_nupay, Unset):
            nupay = UNSET
        else:
            nupay = CreateTransactionBodyPaymentNupay.from_dict(_nupay)

        _billet = d.pop("billet", UNSET)
        billet: CreateTransactionBodyPaymentBillet | Unset
        if isinstance(_billet, Unset):
            billet = UNSET
        else:
            billet = CreateTransactionBodyPaymentBillet.from_dict(_billet)

        create_transaction_body_payment = cls(
            method=method,
            currency=currency,
            installments=installments,
            capture=capture,
            finance_installments=finance_installments,
            card=card,
            pix=pix,
            nupay=nupay,
            billet=billet,
        )

        create_transaction_body_payment.additional_properties = d
        return create_transaction_body_payment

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
