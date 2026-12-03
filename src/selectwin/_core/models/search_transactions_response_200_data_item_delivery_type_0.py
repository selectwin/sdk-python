from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.search_transactions_response_200_data_item_delivery_type_0_state import (
    SearchTransactionsResponse200DataItemDeliveryType0State,
)

T = TypeVar("T", bound="SearchTransactionsResponse200DataItemDeliveryType0")


@_attrs_define
class SearchTransactionsResponse200DataItemDeliveryType0:
    """
    Attributes:
        state (SearchTransactionsResponse200DataItemDeliveryType0State): `shipped` (tracking recorded), `pending`
            (approved less than 5 days ago, no tracking) or `late` (approved 5+ days ago, no tracking).
        tracking_code (None | str): The tracking code recorded in `shipping.trackingCode`; `null` when none.
    """

    state: SearchTransactionsResponse200DataItemDeliveryType0State
    tracking_code: None | str

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        tracking_code: None | str
        tracking_code = self.tracking_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "trackingCode": tracking_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = SearchTransactionsResponse200DataItemDeliveryType0State(d.pop("state"))

        def _parse_tracking_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracking_code = _parse_tracking_code(d.pop("trackingCode"))

        search_transactions_response_200_data_item_delivery_type_0 = cls(
            state=state,
            tracking_code=tracking_code,
        )

        return search_transactions_response_200_data_item_delivery_type_0
