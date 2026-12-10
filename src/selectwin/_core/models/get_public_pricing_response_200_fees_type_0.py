from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.get_public_pricing_response_200_fees_type_0_withdrawal import (
        GetPublicPricingResponse200FeesType0Withdrawal,
    )


T = TypeVar("T", bound="GetPublicPricingResponse200FeesType0")


@_attrs_define
class GetPublicPricingResponse200FeesType0:
    """
    Attributes:
        pix_fee (float): Pix: percent of the sale (`3.99` = 3.99%).
        pix_fee_flat (int): Pix: fixed amount per sale, in cents, on top of the percent.
        billet_fee (float): Boleto: percent of the sale.
        billet_fee_flat (int): Boleto: fixed amount per sale, in cents, on top of the percent.
        credit_installment_fees (list[float] | None): Credit card: the percent of the sale for each number of
            installments, the same for every card brand. Index 0 = single payment (1x), 1 = 2x, and so on; beyond the last,
            the last applies. `null` = no credit card rate.
        credit_fee_flat (int): Credit card: fixed amount per sale, in cents, on top of the percent.
        max_installments (float | None): The most installments a buyer can choose on a credit card.
        availability_days (float | None): Days after the sale until its money is available in the balance (D+n), the
            same for every payment method.
        chargeback_fee (float | None): Chargeback fee: percent of the gross amount of a card sale that is charged back
            (`10` = 10%).
        chargeback_recovery_fee (float | None): Chargeback recovery fee, as a decimal percent of the amount recovered
            (`20` = 20%): charged when the seller wins the dispute or chargeback of a card sale and its net amount returns
            to the balance. `0` = not charged.
        withdrawal (GetPublicPricingResponse200FeesType0Withdrawal): The withdrawal terms as a withdrawal applies them:
            the same block as `withdrawal` in the account's `GET /v1/companies/fees`.
    """

    pix_fee: float
    pix_fee_flat: int
    billet_fee: float
    billet_fee_flat: int
    credit_installment_fees: list[float] | None
    credit_fee_flat: int
    max_installments: float | None
    availability_days: float | None
    chargeback_fee: float | None
    chargeback_recovery_fee: float | None
    withdrawal: GetPublicPricingResponse200FeesType0Withdrawal

    def to_dict(self) -> dict[str, Any]:
        pix_fee = self.pix_fee

        pix_fee_flat = self.pix_fee_flat

        billet_fee = self.billet_fee

        billet_fee_flat = self.billet_fee_flat

        credit_installment_fees: list[float] | None
        if isinstance(self.credit_installment_fees, list):
            credit_installment_fees = self.credit_installment_fees

        else:
            credit_installment_fees = self.credit_installment_fees

        credit_fee_flat = self.credit_fee_flat

        max_installments: float | None
        max_installments = self.max_installments

        availability_days: float | None
        availability_days = self.availability_days

        chargeback_fee: float | None
        chargeback_fee = self.chargeback_fee

        chargeback_recovery_fee: float | None
        chargeback_recovery_fee = self.chargeback_recovery_fee

        withdrawal = self.withdrawal.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pixFee": pix_fee,
                "pixFeeFlat": pix_fee_flat,
                "billetFee": billet_fee,
                "billetFeeFlat": billet_fee_flat,
                "creditInstallmentFees": credit_installment_fees,
                "creditFeeFlat": credit_fee_flat,
                "maxInstallments": max_installments,
                "availabilityDays": availability_days,
                "chargebackFee": chargeback_fee,
                "chargebackRecoveryFee": chargeback_recovery_fee,
                "withdrawal": withdrawal,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_public_pricing_response_200_fees_type_0_withdrawal import (
            GetPublicPricingResponse200FeesType0Withdrawal,
        )

        d = dict(src_dict)
        pix_fee = d.pop("pixFee")

        pix_fee_flat = d.pop("pixFeeFlat")

        billet_fee = d.pop("billetFee")

        billet_fee_flat = d.pop("billetFeeFlat")

        def _parse_credit_installment_fees(data: object) -> list[float] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                credit_installment_fees_type_0 = cast(list[float], data)

                return credit_installment_fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None, data)

        credit_installment_fees = _parse_credit_installment_fees(
            d.pop("creditInstallmentFees")
        )

        credit_fee_flat = d.pop("creditFeeFlat")

        def _parse_max_installments(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        max_installments = _parse_max_installments(d.pop("maxInstallments"))

        def _parse_availability_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        availability_days = _parse_availability_days(d.pop("availabilityDays"))

        def _parse_chargeback_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        chargeback_fee = _parse_chargeback_fee(d.pop("chargebackFee"))

        def _parse_chargeback_recovery_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        chargeback_recovery_fee = _parse_chargeback_recovery_fee(
            d.pop("chargebackRecoveryFee")
        )

        withdrawal = GetPublicPricingResponse200FeesType0Withdrawal.from_dict(
            d.pop("withdrawal")
        )

        get_public_pricing_response_200_fees_type_0 = cls(
            pix_fee=pix_fee,
            pix_fee_flat=pix_fee_flat,
            billet_fee=billet_fee,
            billet_fee_flat=billet_fee_flat,
            credit_installment_fees=credit_installment_fees,
            credit_fee_flat=credit_fee_flat,
            max_installments=max_installments,
            availability_days=availability_days,
            chargeback_fee=chargeback_fee,
            chargeback_recovery_fee=chargeback_recovery_fee,
            withdrawal=withdrawal,
        )

        return get_public_pricing_response_200_fees_type_0
