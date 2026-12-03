from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.list_marketplace_plans_response_200_data_item import (
        ListMarketplacePlansResponse200DataItem,
    )


T = TypeVar("T", bound="ListMarketplacePlansResponse200")


@_attrs_define
class ListMarketplacePlansResponse200:
    """
    Attributes:
        data (list[ListMarketplacePlansResponse200DataItem]): Your fee plans.
        count (int): How many plans.
    """

    data: list[ListMarketplacePlansResponse200DataItem]
    count: int

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        count = self.count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_marketplace_plans_response_200_data_item import (
            ListMarketplacePlansResponse200DataItem,
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ListMarketplacePlansResponse200DataItem.from_dict(
                data_item_data
            )

            data.append(data_item)

        count = d.pop("count")

        list_marketplace_plans_response_200 = cls(
            data=data,
            count=count,
        )

        return list_marketplace_plans_response_200
