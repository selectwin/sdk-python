from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.submit_transaction_dispute_response_200_payment_provider import (
    SubmitTransactionDisputeResponse200PaymentProvider,
)
from ..models.submit_transaction_dispute_response_200_payment_version import (
    SubmitTransactionDisputeResponse200PaymentVersion,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_transaction_dispute_response_200_payment_refused_type_0 import (
        SubmitTransactionDisputeResponse200PaymentRefusedType0,
    )


T = TypeVar("T", bound="SubmitTransactionDisputeResponse200Payment")


@_attrs_define
class SubmitTransactionDisputeResponse200Payment:
    """How the charge is paid: the Pix code, the boleto, the card used, the refusal.

    Attributes:
        provider (SubmitTransactionDisputeResponse200PaymentProvider): Always `selectwin`.
        version (SubmitTransactionDisputeResponse200PaymentVersion): Version of the payment object.
        refused (None | SubmitTransactionDisputeResponse200PaymentRefusedType0): Why the charge was refused; `null` when
            it was not.
        reusable (bool): Whether the payment can be reused (always `false` today).
        billet_url (None | str): URL of the boleto (PDF); `null` for the other methods and until it is issued.
        billet_barcode (None | str): Digitable line of the boleto.
        billet_sequence (None | str): Sequence number of the boleto.
        billet_document_number (None | str): Document number of the boleto.
        billet_reference_number (None | str): Reference number of the boleto.
        pix_qr_code_emv (None | str): Pix copy-and-paste code (EMV); `null` until it is issued.
        pix_qr_code_url (None | str): URL of the Pix QR code image.
        pix_qr_code_image (None | str): Pix QR code image (base64); `null` when not available.
        acquirer_transaction_number (None | str): Number of the charge at the payment provider (NSU).
        card_first_digits (None | str): First six digits of the card; `null` for the other methods.
        card_last_digits (None | str): Last four digits of the card.
        card_brand (None | str): Card brand.
        card_registered (bool): Whether the card was saved on the customer.
        card_id (None | str): Public id (`card_…`) of the card this charge used, when it was saved on the customer — the
            same `GET /v1/cards` lists. Use it to charge renewals with `payment.card.id`. `null` without a card.
        installments (int | None): Number of installments.
        expiration_date (None | str): When the Pix or the boleto expires; `null` for cards.
        paid_at (None | str): When the charge was paid; `null` until then.
        allow_renew_payment (bool): Whether a new Pix/boleto can be issued for this charge (`true` for those methods).
        invoice_link (None | str): URL of the hosted receipt of this charge (`{host}/r/…`), on your checkout domain
            where the sale was made (else your ready checkout domain; the platform domain only when your store has none).
            `null` on the create response — filled on the read and on the webhooks.
        invoice_path_link (None | str): The same receipt, as a path (`/r/{env}/{token}`) to render on your own domain.
            `null` only when the receipt cannot be signed, and on the create response.
        nupay_payment_url (None | str | Unset): NuPay: the approval link in the Nubank app, where the buyer is sent.
            `null` for the other methods.
    """

    provider: SubmitTransactionDisputeResponse200PaymentProvider
    version: SubmitTransactionDisputeResponse200PaymentVersion
    refused: None | SubmitTransactionDisputeResponse200PaymentRefusedType0
    reusable: bool
    billet_url: None | str
    billet_barcode: None | str
    billet_sequence: None | str
    billet_document_number: None | str
    billet_reference_number: None | str
    pix_qr_code_emv: None | str
    pix_qr_code_url: None | str
    pix_qr_code_image: None | str
    acquirer_transaction_number: None | str
    card_first_digits: None | str
    card_last_digits: None | str
    card_brand: None | str
    card_registered: bool
    card_id: None | str
    installments: int | None
    expiration_date: None | str
    paid_at: None | str
    allow_renew_payment: bool
    invoice_link: None | str
    invoice_path_link: None | str
    nupay_payment_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_transaction_dispute_response_200_payment_refused_type_0 import (
            SubmitTransactionDisputeResponse200PaymentRefusedType0,
        )

        provider = self.provider.value

        version = self.version.value

        refused: dict[str, Any] | None
        if isinstance(
            self.refused, SubmitTransactionDisputeResponse200PaymentRefusedType0
        ):
            refused = self.refused.to_dict()
        else:
            refused = self.refused

        reusable = self.reusable

        billet_url: None | str
        billet_url = self.billet_url

        billet_barcode: None | str
        billet_barcode = self.billet_barcode

        billet_sequence: None | str
        billet_sequence = self.billet_sequence

        billet_document_number: None | str
        billet_document_number = self.billet_document_number

        billet_reference_number: None | str
        billet_reference_number = self.billet_reference_number

        pix_qr_code_emv: None | str
        pix_qr_code_emv = self.pix_qr_code_emv

        pix_qr_code_url: None | str
        pix_qr_code_url = self.pix_qr_code_url

        pix_qr_code_image: None | str
        pix_qr_code_image = self.pix_qr_code_image

        acquirer_transaction_number: None | str
        acquirer_transaction_number = self.acquirer_transaction_number

        card_first_digits: None | str
        card_first_digits = self.card_first_digits

        card_last_digits: None | str
        card_last_digits = self.card_last_digits

        card_brand: None | str
        card_brand = self.card_brand

        card_registered = self.card_registered

        card_id: None | str
        card_id = self.card_id

        installments: int | None
        installments = self.installments

        expiration_date: None | str
        expiration_date = self.expiration_date

        paid_at: None | str
        paid_at = self.paid_at

        allow_renew_payment = self.allow_renew_payment

        invoice_link: None | str
        invoice_link = self.invoice_link

        invoice_path_link: None | str
        invoice_path_link = self.invoice_path_link

        nupay_payment_url: None | str | Unset
        if isinstance(self.nupay_payment_url, Unset):
            nupay_payment_url = UNSET
        else:
            nupay_payment_url = self.nupay_payment_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "version": version,
                "refused": refused,
                "reusable": reusable,
                "billetUrl": billet_url,
                "billetBarcode": billet_barcode,
                "billetSequence": billet_sequence,
                "billetDocumentNumber": billet_document_number,
                "billetReferenceNumber": billet_reference_number,
                "pixQrCodeEmv": pix_qr_code_emv,
                "pixQrCodeUrl": pix_qr_code_url,
                "pixQrCodeImage": pix_qr_code_image,
                "acquirerTransactionNumber": acquirer_transaction_number,
                "cardFirstDigits": card_first_digits,
                "cardLastDigits": card_last_digits,
                "cardBrand": card_brand,
                "cardRegistered": card_registered,
                "cardId": card_id,
                "installments": installments,
                "expirationDate": expiration_date,
                "paidAt": paid_at,
                "allowRenewPayment": allow_renew_payment,
                "invoiceLink": invoice_link,
                "invoicePathLink": invoice_path_link,
            }
        )
        if nupay_payment_url is not UNSET:
            field_dict["nupayPaymentUrl"] = nupay_payment_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_transaction_dispute_response_200_payment_refused_type_0 import (
            SubmitTransactionDisputeResponse200PaymentRefusedType0,
        )

        d = dict(src_dict)
        provider = SubmitTransactionDisputeResponse200PaymentProvider(d.pop("provider"))

        version = SubmitTransactionDisputeResponse200PaymentVersion(d.pop("version"))

        def _parse_refused(
            data: object,
        ) -> None | SubmitTransactionDisputeResponse200PaymentRefusedType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refused_type_0 = (
                    SubmitTransactionDisputeResponse200PaymentRefusedType0.from_dict(
                        data
                    )
                )

                return refused_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | SubmitTransactionDisputeResponse200PaymentRefusedType0, data
            )

        refused = _parse_refused(d.pop("refused"))

        reusable = d.pop("reusable")

        def _parse_billet_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billet_url = _parse_billet_url(d.pop("billetUrl"))

        def _parse_billet_barcode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billet_barcode = _parse_billet_barcode(d.pop("billetBarcode"))

        def _parse_billet_sequence(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billet_sequence = _parse_billet_sequence(d.pop("billetSequence"))

        def _parse_billet_document_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billet_document_number = _parse_billet_document_number(
            d.pop("billetDocumentNumber")
        )

        def _parse_billet_reference_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billet_reference_number = _parse_billet_reference_number(
            d.pop("billetReferenceNumber")
        )

        def _parse_pix_qr_code_emv(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pix_qr_code_emv = _parse_pix_qr_code_emv(d.pop("pixQrCodeEmv"))

        def _parse_pix_qr_code_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pix_qr_code_url = _parse_pix_qr_code_url(d.pop("pixQrCodeUrl"))

        def _parse_pix_qr_code_image(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        pix_qr_code_image = _parse_pix_qr_code_image(d.pop("pixQrCodeImage"))

        def _parse_acquirer_transaction_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        acquirer_transaction_number = _parse_acquirer_transaction_number(
            d.pop("acquirerTransactionNumber")
        )

        def _parse_card_first_digits(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        card_first_digits = _parse_card_first_digits(d.pop("cardFirstDigits"))

        def _parse_card_last_digits(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        card_last_digits = _parse_card_last_digits(d.pop("cardLastDigits"))

        def _parse_card_brand(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        card_brand = _parse_card_brand(d.pop("cardBrand"))

        card_registered = d.pop("cardRegistered")

        def _parse_card_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        card_id = _parse_card_id(d.pop("cardId"))

        def _parse_installments(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        installments = _parse_installments(d.pop("installments"))

        def _parse_expiration_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        expiration_date = _parse_expiration_date(d.pop("expirationDate"))

        def _parse_paid_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        paid_at = _parse_paid_at(d.pop("paidAt"))

        allow_renew_payment = d.pop("allowRenewPayment")

        def _parse_invoice_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_link = _parse_invoice_link(d.pop("invoiceLink"))

        def _parse_invoice_path_link(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invoice_path_link = _parse_invoice_path_link(d.pop("invoicePathLink"))

        def _parse_nupay_payment_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nupay_payment_url = _parse_nupay_payment_url(d.pop("nupayPaymentUrl", UNSET))

        submit_transaction_dispute_response_200_payment = cls(
            provider=provider,
            version=version,
            refused=refused,
            reusable=reusable,
            billet_url=billet_url,
            billet_barcode=billet_barcode,
            billet_sequence=billet_sequence,
            billet_document_number=billet_document_number,
            billet_reference_number=billet_reference_number,
            pix_qr_code_emv=pix_qr_code_emv,
            pix_qr_code_url=pix_qr_code_url,
            pix_qr_code_image=pix_qr_code_image,
            acquirer_transaction_number=acquirer_transaction_number,
            card_first_digits=card_first_digits,
            card_last_digits=card_last_digits,
            card_brand=card_brand,
            card_registered=card_registered,
            card_id=card_id,
            installments=installments,
            expiration_date=expiration_date,
            paid_at=paid_at,
            allow_renew_payment=allow_renew_payment,
            invoice_link=invoice_link,
            invoice_path_link=invoice_path_link,
            nupay_payment_url=nupay_payment_url,
        )

        return submit_transaction_dispute_response_200_payment
