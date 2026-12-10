from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_company_fees_response_200_priced_by_type_0 import (
        GetCompanyFeesResponse200PricedByType0,
    )
    from ..models.get_company_fees_response_200_release_days_type_0 import (
        GetCompanyFeesResponse200ReleaseDaysType0,
    )
    from ..models.get_company_fees_response_200_withdrawal import (
        GetCompanyFeesResponse200Withdrawal,
    )


T = TypeVar("T", bound="GetCompanyFeesResponse200")


@_attrs_define
class GetCompanyFeesResponse200:
    """
    Attributes:
        fee_id (None | str):
        custom (bool):
        min_value_cashout (float | None):
        cashout_enabled (bool):
        cashout_fee (float | None):
        transaction_limit (float | None):
        anticipation_days (float | None):
        anticipation_fee (float | None):
        anticipation_enabled (bool):
        availability_days (float | None):
        release_days (GetCompanyFeesResponse200ReleaseDaysType0 | None):
        max_installments (float | None):
        debit_fee (float | None):
        debit_fee_flat (float | None):
        credit_fee_flat (float | None):
        pix_fee (float | None):
        pix_fee_flat (float | None):
        billet_fee (float | None):
        billet_fee_flat (float | None):
        nupay_fee (float | None):
        nupay_installment_fees (list[float] | None):
        fix_transaction_fee (float | None):
        warranty_percentage (float | None):
        warranty_percentage_enabled (bool):
        warranty_days (float | None):
        chargeback_recovery_fee (float | None): Chargeback recovery fee, as a decimal percent of the amount recovered
            (`20` = 20%): charged when the seller wins the dispute or chargeback of a card sale and its net amount returns
            to the balance. `0` = not charged.
        credit_installment_fees (list[float] | None):
        withdrawal (GetCompanyFeesResponse200Withdrawal):
        priced_by (GetCompanyFeesResponse200PricedByType0 | None):
        updated_at (None | str):
        created_at (None | str):
        credit_fees (Any | None | Unset):
    """

    fee_id: None | str
    custom: bool
    min_value_cashout: float | None
    cashout_enabled: bool
    cashout_fee: float | None
    transaction_limit: float | None
    anticipation_days: float | None
    anticipation_fee: float | None
    anticipation_enabled: bool
    availability_days: float | None
    release_days: GetCompanyFeesResponse200ReleaseDaysType0 | None
    max_installments: float | None
    debit_fee: float | None
    debit_fee_flat: float | None
    credit_fee_flat: float | None
    pix_fee: float | None
    pix_fee_flat: float | None
    billet_fee: float | None
    billet_fee_flat: float | None
    nupay_fee: float | None
    nupay_installment_fees: list[float] | None
    fix_transaction_fee: float | None
    warranty_percentage: float | None
    warranty_percentage_enabled: bool
    warranty_days: float | None
    chargeback_recovery_fee: float | None
    credit_installment_fees: list[float] | None
    withdrawal: GetCompanyFeesResponse200Withdrawal
    priced_by: GetCompanyFeesResponse200PricedByType0 | None
    updated_at: None | str
    created_at: None | str
    credit_fees: Any | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_company_fees_response_200_priced_by_type_0 import (
            GetCompanyFeesResponse200PricedByType0,
        )
        from ..models.get_company_fees_response_200_release_days_type_0 import (
            GetCompanyFeesResponse200ReleaseDaysType0,
        )

        fee_id: None | str
        fee_id = self.fee_id

        custom = self.custom

        min_value_cashout: float | None
        min_value_cashout = self.min_value_cashout

        cashout_enabled = self.cashout_enabled

        cashout_fee: float | None
        cashout_fee = self.cashout_fee

        transaction_limit: float | None
        transaction_limit = self.transaction_limit

        anticipation_days: float | None
        anticipation_days = self.anticipation_days

        anticipation_fee: float | None
        anticipation_fee = self.anticipation_fee

        anticipation_enabled = self.anticipation_enabled

        availability_days: float | None
        availability_days = self.availability_days

        release_days: dict[str, Any] | None
        if isinstance(self.release_days, GetCompanyFeesResponse200ReleaseDaysType0):
            release_days = self.release_days.to_dict()
        else:
            release_days = self.release_days

        max_installments: float | None
        max_installments = self.max_installments

        debit_fee: float | None
        debit_fee = self.debit_fee

        debit_fee_flat: float | None
        debit_fee_flat = self.debit_fee_flat

        credit_fee_flat: float | None
        credit_fee_flat = self.credit_fee_flat

        pix_fee: float | None
        pix_fee = self.pix_fee

        pix_fee_flat: float | None
        pix_fee_flat = self.pix_fee_flat

        billet_fee: float | None
        billet_fee = self.billet_fee

        billet_fee_flat: float | None
        billet_fee_flat = self.billet_fee_flat

        nupay_fee: float | None
        nupay_fee = self.nupay_fee

        nupay_installment_fees: list[float] | None
        if isinstance(self.nupay_installment_fees, list):
            nupay_installment_fees = self.nupay_installment_fees

        else:
            nupay_installment_fees = self.nupay_installment_fees

        fix_transaction_fee: float | None
        fix_transaction_fee = self.fix_transaction_fee

        warranty_percentage: float | None
        warranty_percentage = self.warranty_percentage

        warranty_percentage_enabled = self.warranty_percentage_enabled

        warranty_days: float | None
        warranty_days = self.warranty_days

        chargeback_recovery_fee: float | None
        chargeback_recovery_fee = self.chargeback_recovery_fee

        credit_installment_fees: list[float] | None
        if isinstance(self.credit_installment_fees, list):
            credit_installment_fees = self.credit_installment_fees

        else:
            credit_installment_fees = self.credit_installment_fees

        withdrawal = self.withdrawal.to_dict()

        priced_by: dict[str, Any] | None
        if isinstance(self.priced_by, GetCompanyFeesResponse200PricedByType0):
            priced_by = self.priced_by.to_dict()
        else:
            priced_by = self.priced_by

        updated_at: None | str
        updated_at = self.updated_at

        created_at: None | str
        created_at = self.created_at

        credit_fees: Any | None | Unset
        if isinstance(self.credit_fees, Unset):
            credit_fees = UNSET
        else:
            credit_fees = self.credit_fees

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "feeId": fee_id,
                "custom": custom,
                "minValueCashout": min_value_cashout,
                "cashoutEnabled": cashout_enabled,
                "cashoutFee": cashout_fee,
                "transactionLimit": transaction_limit,
                "anticipationDays": anticipation_days,
                "anticipationFee": anticipation_fee,
                "anticipationEnabled": anticipation_enabled,
                "availabilityDays": availability_days,
                "releaseDays": release_days,
                "maxInstallments": max_installments,
                "debitFee": debit_fee,
                "debitFeeFlat": debit_fee_flat,
                "creditFeeFlat": credit_fee_flat,
                "pixFee": pix_fee,
                "pixFeeFlat": pix_fee_flat,
                "billetFee": billet_fee,
                "billetFeeFlat": billet_fee_flat,
                "nupayFee": nupay_fee,
                "nupayInstallmentFees": nupay_installment_fees,
                "fixTransactionFee": fix_transaction_fee,
                "warrantyPercentage": warranty_percentage,
                "warrantyPercentageEnabled": warranty_percentage_enabled,
                "warrantyDays": warranty_days,
                "chargebackRecoveryFee": chargeback_recovery_fee,
                "creditInstallmentFees": credit_installment_fees,
                "withdrawal": withdrawal,
                "pricedBy": priced_by,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if credit_fees is not UNSET:
            field_dict["creditFees"] = credit_fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_company_fees_response_200_priced_by_type_0 import (
            GetCompanyFeesResponse200PricedByType0,
        )
        from ..models.get_company_fees_response_200_release_days_type_0 import (
            GetCompanyFeesResponse200ReleaseDaysType0,
        )
        from ..models.get_company_fees_response_200_withdrawal import (
            GetCompanyFeesResponse200Withdrawal,
        )

        d = dict(src_dict)

        def _parse_fee_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        fee_id = _parse_fee_id(d.pop("feeId"))

        custom = d.pop("custom")

        def _parse_min_value_cashout(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        min_value_cashout = _parse_min_value_cashout(d.pop("minValueCashout"))

        cashout_enabled = d.pop("cashoutEnabled")

        def _parse_cashout_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cashout_fee = _parse_cashout_fee(d.pop("cashoutFee"))

        def _parse_transaction_limit(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        transaction_limit = _parse_transaction_limit(d.pop("transactionLimit"))

        def _parse_anticipation_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        anticipation_days = _parse_anticipation_days(d.pop("anticipationDays"))

        def _parse_anticipation_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        anticipation_fee = _parse_anticipation_fee(d.pop("anticipationFee"))

        anticipation_enabled = d.pop("anticipationEnabled")

        def _parse_availability_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        availability_days = _parse_availability_days(d.pop("availabilityDays"))

        def _parse_release_days(
            data: object,
        ) -> GetCompanyFeesResponse200ReleaseDaysType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                release_days_type_0 = (
                    GetCompanyFeesResponse200ReleaseDaysType0.from_dict(data)
                )

                return release_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCompanyFeesResponse200ReleaseDaysType0 | None, data)

        release_days = _parse_release_days(d.pop("releaseDays"))

        def _parse_max_installments(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        max_installments = _parse_max_installments(d.pop("maxInstallments"))

        def _parse_debit_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        debit_fee = _parse_debit_fee(d.pop("debitFee"))

        def _parse_debit_fee_flat(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        debit_fee_flat = _parse_debit_fee_flat(d.pop("debitFeeFlat"))

        def _parse_credit_fee_flat(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        credit_fee_flat = _parse_credit_fee_flat(d.pop("creditFeeFlat"))

        def _parse_pix_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        pix_fee = _parse_pix_fee(d.pop("pixFee"))

        def _parse_pix_fee_flat(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        pix_fee_flat = _parse_pix_fee_flat(d.pop("pixFeeFlat"))

        def _parse_billet_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        billet_fee = _parse_billet_fee(d.pop("billetFee"))

        def _parse_billet_fee_flat(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        billet_fee_flat = _parse_billet_fee_flat(d.pop("billetFeeFlat"))

        def _parse_nupay_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        nupay_fee = _parse_nupay_fee(d.pop("nupayFee"))

        def _parse_nupay_installment_fees(data: object) -> list[float] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                nupay_installment_fees_type_0 = cast(list[float], data)

                return nupay_installment_fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None, data)

        nupay_installment_fees = _parse_nupay_installment_fees(
            d.pop("nupayInstallmentFees")
        )

        def _parse_fix_transaction_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        fix_transaction_fee = _parse_fix_transaction_fee(d.pop("fixTransactionFee"))

        def _parse_warranty_percentage(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        warranty_percentage = _parse_warranty_percentage(d.pop("warrantyPercentage"))

        warranty_percentage_enabled = d.pop("warrantyPercentageEnabled")

        def _parse_warranty_days(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        warranty_days = _parse_warranty_days(d.pop("warrantyDays"))

        def _parse_chargeback_recovery_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        chargeback_recovery_fee = _parse_chargeback_recovery_fee(
            d.pop("chargebackRecoveryFee")
        )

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

        withdrawal = GetCompanyFeesResponse200Withdrawal.from_dict(d.pop("withdrawal"))

        def _parse_priced_by(
            data: object,
        ) -> GetCompanyFeesResponse200PricedByType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                priced_by_type_0 = GetCompanyFeesResponse200PricedByType0.from_dict(
                    data
                )

                return priced_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetCompanyFeesResponse200PricedByType0 | None, data)

        priced_by = _parse_priced_by(d.pop("pricedBy"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        def _parse_credit_fees(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        credit_fees = _parse_credit_fees(d.pop("creditFees", UNSET))

        get_company_fees_response_200 = cls(
            fee_id=fee_id,
            custom=custom,
            min_value_cashout=min_value_cashout,
            cashout_enabled=cashout_enabled,
            cashout_fee=cashout_fee,
            transaction_limit=transaction_limit,
            anticipation_days=anticipation_days,
            anticipation_fee=anticipation_fee,
            anticipation_enabled=anticipation_enabled,
            availability_days=availability_days,
            release_days=release_days,
            max_installments=max_installments,
            debit_fee=debit_fee,
            debit_fee_flat=debit_fee_flat,
            credit_fee_flat=credit_fee_flat,
            pix_fee=pix_fee,
            pix_fee_flat=pix_fee_flat,
            billet_fee=billet_fee,
            billet_fee_flat=billet_fee_flat,
            nupay_fee=nupay_fee,
            nupay_installment_fees=nupay_installment_fees,
            fix_transaction_fee=fix_transaction_fee,
            warranty_percentage=warranty_percentage,
            warranty_percentage_enabled=warranty_percentage_enabled,
            warranty_days=warranty_days,
            chargeback_recovery_fee=chargeback_recovery_fee,
            credit_installment_fees=credit_installment_fees,
            withdrawal=withdrawal,
            priced_by=priced_by,
            updated_at=updated_at,
            created_at=created_at,
            credit_fees=credit_fees,
        )

        return get_company_fees_response_200
