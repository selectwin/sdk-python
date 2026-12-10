from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.list_marketplace_plans_response_200_data_item_boleto import (
        ListMarketplacePlansResponse200DataItemBoleto,
    )
    from ..models.list_marketplace_plans_response_200_data_item_card_brand_fees_type_0_item import (
        ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item,
    )
    from ..models.list_marketplace_plans_response_200_data_item_credit import (
        ListMarketplacePlansResponse200DataItemCredit,
    )
    from ..models.list_marketplace_plans_response_200_data_item_debit import (
        ListMarketplacePlansResponse200DataItemDebit,
    )
    from ..models.list_marketplace_plans_response_200_data_item_pix import (
        ListMarketplacePlansResponse200DataItemPix,
    )


T = TypeVar("T", bound="ListMarketplacePlansResponse200DataItem")


@_attrs_define
class ListMarketplacePlansResponse200DataItem:
    """
    Attributes:
        id (str): Public identifier (rate_…)
        name (None | str): Plan name.
        pix (ListMarketplacePlansResponse200DataItemPix): The fee of one payment method.
        boleto (ListMarketplacePlansResponse200DataItemBoleto): The fee of one payment method.
        credit (ListMarketplacePlansResponse200DataItemCredit): The fee of credit-card sales.
        debit (ListMarketplacePlansResponse200DataItemDebit): The fee of one payment method.
        card_brand_fees (list[ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item] | None): The card fee per
            brand and number of installments; `null` when the plan has none.
        credit_installment_fees (list[float] | None): The credit fee the sub-account pays on every card brand, percent,
            by number of installments (first item = 1x): for each number, the highest of `cardBrandFees`. `null` when the
            plan has no card sheet.
        withdrawal_fee (float | None): Flat fee charged to the sub-account on each withdrawal, in cents; `null` when
            none.
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    id: str
    name: None | str
    pix: ListMarketplacePlansResponse200DataItemPix
    boleto: ListMarketplacePlansResponse200DataItemBoleto
    credit: ListMarketplacePlansResponse200DataItemCredit
    debit: ListMarketplacePlansResponse200DataItemDebit
    card_brand_fees: (
        list[ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item] | None
    )
    credit_installment_fees: list[float] | None
    withdrawal_fee: float | None
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        pix = self.pix.to_dict()

        boleto = self.boleto.to_dict()

        credit = self.credit.to_dict()

        debit = self.debit.to_dict()

        card_brand_fees: list[dict[str, Any]] | None
        if isinstance(self.card_brand_fees, list):
            card_brand_fees = []
            for card_brand_fees_type_0_item_data in self.card_brand_fees:
                card_brand_fees_type_0_item = card_brand_fees_type_0_item_data.to_dict()
                card_brand_fees.append(card_brand_fees_type_0_item)

        else:
            card_brand_fees = self.card_brand_fees

        credit_installment_fees: list[float] | None
        if isinstance(self.credit_installment_fees, list):
            credit_installment_fees = self.credit_installment_fees

        else:
            credit_installment_fees = self.credit_installment_fees

        withdrawal_fee: float | None
        withdrawal_fee = self.withdrawal_fee

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "pix": pix,
                "boleto": boleto,
                "credit": credit,
                "debit": debit,
                "cardBrandFees": card_brand_fees,
                "creditInstallmentFees": credit_installment_fees,
                "withdrawalFee": withdrawal_fee,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_marketplace_plans_response_200_data_item_boleto import (
            ListMarketplacePlansResponse200DataItemBoleto,
        )
        from ..models.list_marketplace_plans_response_200_data_item_card_brand_fees_type_0_item import (
            ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item,
        )
        from ..models.list_marketplace_plans_response_200_data_item_credit import (
            ListMarketplacePlansResponse200DataItemCredit,
        )
        from ..models.list_marketplace_plans_response_200_data_item_debit import (
            ListMarketplacePlansResponse200DataItemDebit,
        )
        from ..models.list_marketplace_plans_response_200_data_item_pix import (
            ListMarketplacePlansResponse200DataItemPix,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        pix = ListMarketplacePlansResponse200DataItemPix.from_dict(d.pop("pix"))

        boleto = ListMarketplacePlansResponse200DataItemBoleto.from_dict(
            d.pop("boleto")
        )

        credit = ListMarketplacePlansResponse200DataItemCredit.from_dict(
            d.pop("credit")
        )

        debit = ListMarketplacePlansResponse200DataItemDebit.from_dict(d.pop("debit"))

        def _parse_card_brand_fees(
            data: object,
        ) -> list[ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                card_brand_fees_type_0 = []
                _card_brand_fees_type_0 = data
                for card_brand_fees_type_0_item_data in _card_brand_fees_type_0:
                    card_brand_fees_type_0_item = ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item.from_dict(
                        card_brand_fees_type_0_item_data
                    )

                    card_brand_fees_type_0.append(card_brand_fees_type_0_item)

                return card_brand_fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[ListMarketplacePlansResponse200DataItemCardBrandFeesType0Item]
                | None,
                data,
            )

        card_brand_fees = _parse_card_brand_fees(d.pop("cardBrandFees"))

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

        def _parse_withdrawal_fee(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        withdrawal_fee = _parse_withdrawal_fee(d.pop("withdrawalFee"))

        created_at = d.pop("createdAt")

        list_marketplace_plans_response_200_data_item = cls(
            id=id,
            name=name,
            pix=pix,
            boleto=boleto,
            credit=credit,
            debit=debit,
            card_brand_fees=card_brand_fees,
            credit_installment_fees=credit_installment_fees,
            withdrawal_fee=withdrawal_fee,
            created_at=created_at,
        )

        return list_marketplace_plans_response_200_data_item
