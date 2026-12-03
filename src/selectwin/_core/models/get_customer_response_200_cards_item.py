from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_customer_response_200_cards_item_links import (
        GetCustomerResponse200CardsItemLinks,
    )
    from ..models.get_customer_response_200_cards_item_merchant import (
        GetCustomerResponse200CardsItemMerchant,
    )


T = TypeVar("T", bound="GetCustomerResponse200CardsItem")


@_attrs_define
class GetCustomerResponse200CardsItem:
    """
    Attributes:
        id (str): Public identifier (card_…)
        holder_name (None | str): Name printed on the card.
        brand (str): Card brand (e.g. `visa`, `mastercard`).
        first_digits (str): First six digits of the card (BIN).
        last_digits (str): Last four digits of the card.
        expiration_month (str): Expiry month (`MM`).
        expiration_year (str): Expiry year (`YYYY`).
        primary (bool): Whether this is the primary card of the customer.
        active (bool): Whether the card can be charged.
        valid (bool): Whether the card passed validation.
        verified (bool): Whether the card was verified with the issuer.
        associated (bool | None): Whether the card is linked to the customer for charging. `null` = pending: the card
            came in through a buyer surface and has no approved charge yet.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        merchant (GetCustomerResponse200CardsItemMerchant | Unset): The account that owns the resource (the merchant of
            record).
        field_links (GetCustomerResponse200CardsItemLinks | Unset): Links to related operations, keyed by action
            (`self`, `create`, `update`, `delete`, `list`…).
    """

    id: str
    holder_name: None | str
    brand: str
    first_digits: str
    last_digits: str
    expiration_month: str
    expiration_year: str
    primary: bool
    active: bool
    valid: bool
    verified: bool
    associated: bool | None
    updated_at: str
    created_at: str
    merchant: GetCustomerResponse200CardsItemMerchant | Unset = UNSET
    field_links: GetCustomerResponse200CardsItemLinks | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        holder_name: None | str
        holder_name = self.holder_name

        brand = self.brand

        first_digits = self.first_digits

        last_digits = self.last_digits

        expiration_month = self.expiration_month

        expiration_year = self.expiration_year

        primary = self.primary

        active = self.active

        valid = self.valid

        verified = self.verified

        associated: bool | None
        associated = self.associated

        updated_at = self.updated_at

        created_at = self.created_at

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "holderName": holder_name,
                "brand": brand,
                "firstDigits": first_digits,
                "lastDigits": last_digits,
                "expirationMonth": expiration_month,
                "expirationYear": expiration_year,
                "primary": primary,
                "active": active,
                "valid": valid,
                "verified": verified,
                "associated": associated,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_customer_response_200_cards_item_links import (
            GetCustomerResponse200CardsItemLinks,
        )
        from ..models.get_customer_response_200_cards_item_merchant import (
            GetCustomerResponse200CardsItemMerchant,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_holder_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        holder_name = _parse_holder_name(d.pop("holderName"))

        brand = d.pop("brand")

        first_digits = d.pop("firstDigits")

        last_digits = d.pop("lastDigits")

        expiration_month = d.pop("expirationMonth")

        expiration_year = d.pop("expirationYear")

        primary = d.pop("primary")

        active = d.pop("active")

        valid = d.pop("valid")

        verified = d.pop("verified")

        def _parse_associated(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        associated = _parse_associated(d.pop("associated"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        _merchant = d.pop("merchant", UNSET)
        merchant: GetCustomerResponse200CardsItemMerchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = GetCustomerResponse200CardsItemMerchant.from_dict(_merchant)

        _field_links = d.pop("_links", UNSET)
        field_links: GetCustomerResponse200CardsItemLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = GetCustomerResponse200CardsItemLinks.from_dict(_field_links)

        get_customer_response_200_cards_item = cls(
            id=id,
            holder_name=holder_name,
            brand=brand,
            first_digits=first_digits,
            last_digits=last_digits,
            expiration_month=expiration_month,
            expiration_year=expiration_year,
            primary=primary,
            active=active,
            valid=valid,
            verified=verified,
            associated=associated,
            updated_at=updated_at,
            created_at=created_at,
            merchant=merchant,
            field_links=field_links,
        )

        return get_customer_response_200_cards_item
