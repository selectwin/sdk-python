from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_marketplace_plan_body_boleto import (
        CreateMarketplacePlanBodyBoleto,
    )
    from ..models.create_marketplace_plan_body_card_brand_fees_item import (
        CreateMarketplacePlanBodyCardBrandFeesItem,
    )
    from ..models.create_marketplace_plan_body_credit import (
        CreateMarketplacePlanBodyCredit,
    )
    from ..models.create_marketplace_plan_body_debit import (
        CreateMarketplacePlanBodyDebit,
    )
    from ..models.create_marketplace_plan_body_pix import CreateMarketplacePlanBodyPix


T = TypeVar("T", bound="CreateMarketplacePlanBody")


@_attrs_define
class CreateMarketplacePlanBody:
    """
    Attributes:
        name (str): Plan name.
        pix (CreateMarketplacePlanBodyPix | Unset): The fee of one payment method.
        boleto (CreateMarketplacePlanBodyBoleto | Unset): The fee of one payment method.
        credit (CreateMarketplacePlanBodyCredit | Unset): The fee of credit-card sales, optionally per number of
            installments.
        debit (CreateMarketplacePlanBodyDebit | Unset): The fee of one payment method.
        card_brand_fees (list[CreateMarketplacePlanBodyCardBrandFeesItem] | Unset): The card fee per brand and number of
            installments. On credit the sub-account pays ONE rate per number of installments, on every brand: the highest of
            the sheet for that number — send the same `credit` for every brand. On debit each brand pays its own; a brand
            not listed pays the plan’s `debit`, and an unset debit is charged at your own rate (no margin). Each item is its
            own brand.
        withdrawal_fee (int | Unset): Flat fee charged to the sub-account on each withdrawal, in cents.
    """

    name: str
    pix: CreateMarketplacePlanBodyPix | Unset = UNSET
    boleto: CreateMarketplacePlanBodyBoleto | Unset = UNSET
    credit: CreateMarketplacePlanBodyCredit | Unset = UNSET
    debit: CreateMarketplacePlanBodyDebit | Unset = UNSET
    card_brand_fees: list[CreateMarketplacePlanBodyCardBrandFeesItem] | Unset = UNSET
    withdrawal_fee: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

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

        card_brand_fees: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.card_brand_fees, Unset):
            card_brand_fees = []
            for card_brand_fees_item_data in self.card_brand_fees:
                card_brand_fees_item = card_brand_fees_item_data.to_dict()
                card_brand_fees.append(card_brand_fees_item)

        withdrawal_fee = self.withdrawal_fee

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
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
        from ..models.create_marketplace_plan_body_boleto import (
            CreateMarketplacePlanBodyBoleto,
        )
        from ..models.create_marketplace_plan_body_card_brand_fees_item import (
            CreateMarketplacePlanBodyCardBrandFeesItem,
        )
        from ..models.create_marketplace_plan_body_credit import (
            CreateMarketplacePlanBodyCredit,
        )
        from ..models.create_marketplace_plan_body_debit import (
            CreateMarketplacePlanBodyDebit,
        )
        from ..models.create_marketplace_plan_body_pix import (
            CreateMarketplacePlanBodyPix,
        )

        d = dict(src_dict)
        name = d.pop("name")

        _pix = d.pop("pix", UNSET)
        pix: CreateMarketplacePlanBodyPix | Unset
        if isinstance(_pix, Unset):
            pix = UNSET
        else:
            pix = CreateMarketplacePlanBodyPix.from_dict(_pix)

        _boleto = d.pop("boleto", UNSET)
        boleto: CreateMarketplacePlanBodyBoleto | Unset
        if isinstance(_boleto, Unset):
            boleto = UNSET
        else:
            boleto = CreateMarketplacePlanBodyBoleto.from_dict(_boleto)

        _credit = d.pop("credit", UNSET)
        credit: CreateMarketplacePlanBodyCredit | Unset
        if isinstance(_credit, Unset):
            credit = UNSET
        else:
            credit = CreateMarketplacePlanBodyCredit.from_dict(_credit)

        _debit = d.pop("debit", UNSET)
        debit: CreateMarketplacePlanBodyDebit | Unset
        if isinstance(_debit, Unset):
            debit = UNSET
        else:
            debit = CreateMarketplacePlanBodyDebit.from_dict(_debit)

        _card_brand_fees = d.pop("cardBrandFees", UNSET)
        card_brand_fees: list[CreateMarketplacePlanBodyCardBrandFeesItem] | Unset = (
            UNSET
        )
        if _card_brand_fees is not UNSET:
            card_brand_fees = []
            for card_brand_fees_item_data in _card_brand_fees:
                card_brand_fees_item = (
                    CreateMarketplacePlanBodyCardBrandFeesItem.from_dict(
                        card_brand_fees_item_data
                    )
                )

                card_brand_fees.append(card_brand_fees_item)

        withdrawal_fee = d.pop("withdrawalFee", UNSET)

        create_marketplace_plan_body = cls(
            name=name,
            pix=pix,
            boleto=boleto,
            credit=credit,
            debit=debit,
            card_brand_fees=card_brand_fees,
            withdrawal_fee=withdrawal_fee,
        )

        create_marketplace_plan_body.additional_properties = d
        return create_marketplace_plan_body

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
