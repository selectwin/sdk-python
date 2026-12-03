from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remove_subscription_split_response_200_splits_item_links import (
        RemoveSubscriptionSplitResponse200SplitsItemLinks,
    )
    from ..models.remove_subscription_split_response_200_splits_item_merchant import (
        RemoveSubscriptionSplitResponse200SplitsItemMerchant,
    )


T = TypeVar("T", bound="RemoveSubscriptionSplitResponse200SplitsItem")


@_attrs_define
class RemoveSubscriptionSplitResponse200SplitsItem:
    """
    Attributes:
        id (str): Public identifier (ssp_/split_…)
        recipient (None | str): The account that receives the share.
        type_ (str): `percentage` or `flat`.
        value (float): The percentage (0–100) or the flat amount, per `type`.
        charge_processing_fee (bool): Whether the recipient pays the processing fee of the share.
        liable (bool): Whether the recipient bears the chargebacks of the share.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        merchant (RemoveSubscriptionSplitResponse200SplitsItemMerchant | Unset): The account that owns the resource (the
            merchant of record).
        field_links (RemoveSubscriptionSplitResponse200SplitsItemLinks | Unset): Links to related operations, keyed by
            action (`self`, `create`, `update`, `delete`, `list`…).
    """

    id: str
    recipient: None | str
    type_: str
    value: float
    charge_processing_fee: bool
    liable: bool
    updated_at: str
    created_at: str
    merchant: RemoveSubscriptionSplitResponse200SplitsItemMerchant | Unset = UNSET
    field_links: RemoveSubscriptionSplitResponse200SplitsItemLinks | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        recipient: None | str
        recipient = self.recipient

        type_ = self.type_

        value = self.value

        charge_processing_fee = self.charge_processing_fee

        liable = self.liable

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
                "recipient": recipient,
                "type": type_,
                "value": value,
                "chargeProcessingFee": charge_processing_fee,
                "liable": liable,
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
        from ..models.remove_subscription_split_response_200_splits_item_links import (
            RemoveSubscriptionSplitResponse200SplitsItemLinks,
        )
        from ..models.remove_subscription_split_response_200_splits_item_merchant import (
            RemoveSubscriptionSplitResponse200SplitsItemMerchant,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_recipient(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        recipient = _parse_recipient(d.pop("recipient"))

        type_ = d.pop("type")

        value = d.pop("value")

        charge_processing_fee = d.pop("chargeProcessingFee")

        liable = d.pop("liable")

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        _merchant = d.pop("merchant", UNSET)
        merchant: RemoveSubscriptionSplitResponse200SplitsItemMerchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = RemoveSubscriptionSplitResponse200SplitsItemMerchant.from_dict(
                _merchant
            )

        _field_links = d.pop("_links", UNSET)
        field_links: RemoveSubscriptionSplitResponse200SplitsItemLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = RemoveSubscriptionSplitResponse200SplitsItemLinks.from_dict(
                _field_links
            )

        remove_subscription_split_response_200_splits_item = cls(
            id=id,
            recipient=recipient,
            type_=type_,
            value=value,
            charge_processing_fee=charge_processing_fee,
            liable=liable,
            updated_at=updated_at,
            created_at=created_at,
            merchant=merchant,
            field_links=field_links,
        )

        return remove_subscription_split_response_200_splits_item
