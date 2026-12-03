from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_marketplace_plan_body_boleto import (
        UpdateMarketplacePlanBodyBoleto,
    )
    from ..models.update_marketplace_plan_body_card_brand_fees_type_0_item import (
        UpdateMarketplacePlanBodyCardBrandFeesType0Item,
    )
    from ..models.update_marketplace_plan_body_credit import (
        UpdateMarketplacePlanBodyCredit,
    )
    from ..models.update_marketplace_plan_body_debit import (
        UpdateMarketplacePlanBodyDebit,
    )
    from ..models.update_marketplace_plan_body_pix import UpdateMarketplacePlanBodyPix


T = TypeVar("T", bound="UpdateMarketplacePlanBody")


@_attrs_define
class UpdateMarketplacePlanBody:
    """
    Attributes:
        name (str | Unset): Plan name.
        pix (UpdateMarketplacePlanBodyPix | Unset): The fee of one payment method.
        boleto (UpdateMarketplacePlanBodyBoleto | Unset): The fee of one payment method.
        credit (UpdateMarketplacePlanBodyCredit | Unset): The fee of credit-card sales, optionally per number of
            installments.
        debit (UpdateMarketplacePlanBodyDebit | Unset): The fee of one payment method.
        card_brand_fees (list[UpdateMarketplacePlanBodyCardBrandFeesType0Item] | None | Unset): The card fee per brand.
            Omitted ⇒ kept as it is; `null` ⇒ removed.
        withdrawal_fee (int | Unset): Flat fee charged to the sub-account on each withdrawal, in cents.
    """

    name: str | Unset = UNSET
    pix: UpdateMarketplacePlanBodyPix | Unset = UNSET
    boleto: UpdateMarketplacePlanBodyBoleto | Unset = UNSET
    credit: UpdateMarketplacePlanBodyCredit | Unset = UNSET
    debit: UpdateMarketplacePlanBodyDebit | Unset = UNSET
    card_brand_fees: (
        list[UpdateMarketplacePlanBodyCardBrandFeesType0Item] | None | Unset
    ) = UNSET
    withdrawal_fee: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        pix: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pix, Unset):
            pix = self.pix.to_dict()

        boleto: dict[str, Any] | Unset = UNSET
        if not isinstance(self.boleto, Unset):
            boleto = self.boleto.to_dict()

        credit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit, Unset):
            credit = self.credit.to_dict()

        debit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.debit, Unset):
            debit = self.debit.to_dict()

        card_brand_fees: list[dict[str, Any]] | None | Unset
        if isinstance(self.card_brand_fees, Unset):
            card_brand_fees = UNSET
        elif isinstance(self.card_brand_fees, list):
            card_brand_fees = []
            for card_brand_fees_type_0_item_data in self.card_brand_fees:
                card_brand_fees_type_0_item = card_brand_fees_type_0_item_data.to_dict()
                card_brand_fees.append(card_brand_fees_type_0_item)

        else:
            card_brand_fees = self.card_brand_fees

        withdrawal_fee = self.withdrawal_fee

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if pix is not UNSET:
            field_dict["pix"] = pix
        if boleto is not UNSET:
            field_dict["boleto"] = boleto
        if credit is not UNSET:
            field_dict["credit"] = credit
        if debit is not UNSET:
            field_dict["debit"] = debit
        if card_brand_fees is not UNSET:
            field_dict["cardBrandFees"] = card_brand_fees
        if withdrawal_fee is not UNSET:
            field_dict["withdrawalFee"] = withdrawal_fee

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_marketplace_plan_body_boleto import (
            UpdateMarketplacePlanBodyBoleto,
        )
        from ..models.update_marketplace_plan_body_card_brand_fees_type_0_item import (
            UpdateMarketplacePlanBodyCardBrandFeesType0Item,
        )
        from ..models.update_marketplace_plan_body_credit import (
            UpdateMarketplacePlanBodyCredit,
        )
        from ..models.update_marketplace_plan_body_debit import (
            UpdateMarketplacePlanBodyDebit,
        )
        from ..models.update_marketplace_plan_body_pix import (
            UpdateMarketplacePlanBodyPix,
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _pix = d.pop("pix", UNSET)
        pix: UpdateMarketplacePlanBodyPix | Unset
        if isinstance(_pix, Unset):
            pix = UNSET
        else:
            pix = UpdateMarketplacePlanBodyPix.from_dict(_pix)

        _boleto = d.pop("boleto", UNSET)
        boleto: UpdateMarketplacePlanBodyBoleto | Unset
        if isinstance(_boleto, Unset):
            boleto = UNSET
        else:
            boleto = UpdateMarketplacePlanBodyBoleto.from_dict(_boleto)

        _credit = d.pop("credit", UNSET)
        credit: UpdateMarketplacePlanBodyCredit | Unset
        if isinstance(_credit, Unset):
            credit = UNSET
        else:
            credit = UpdateMarketplacePlanBodyCredit.from_dict(_credit)

        _debit = d.pop("debit", UNSET)
        debit: UpdateMarketplacePlanBodyDebit | Unset
        if isinstance(_debit, Unset):
            debit = UNSET
        else:
            debit = UpdateMarketplacePlanBodyDebit.from_dict(_debit)

        def _parse_card_brand_fees(
            data: object,
        ) -> list[UpdateMarketplacePlanBodyCardBrandFeesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                card_brand_fees_type_0 = []
                _card_brand_fees_type_0 = data
                for card_brand_fees_type_0_item_data in _card_brand_fees_type_0:
                    card_brand_fees_type_0_item = (
                        UpdateMarketplacePlanBodyCardBrandFeesType0Item.from_dict(
                            card_brand_fees_type_0_item_data
                        )
                    )

                    card_brand_fees_type_0.append(card_brand_fees_type_0_item)

                return card_brand_fees_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[UpdateMarketplacePlanBodyCardBrandFeesType0Item] | None | Unset,
                data,
            )

        card_brand_fees = _parse_card_brand_fees(d.pop("cardBrandFees", UNSET))

        withdrawal_fee = d.pop("withdrawalFee", UNSET)

        update_marketplace_plan_body = cls(
            name=name,
            pix=pix,
            boleto=boleto,
            credit=credit,
            debit=debit,
            card_brand_fees=card_brand_fees,
            withdrawal_fee=withdrawal_fee,
        )

        return update_marketplace_plan_body
