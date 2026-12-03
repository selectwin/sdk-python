from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SearchTransactionsResponse200DataItemItemsSummaryType0")


@_attrs_define
class SearchTransactionsResponse200DataItemItemsSummaryType0:
    """
    Attributes:
        name (None | str): The name of the first item; `null` when it has none.
        count (int): How many item lines the charge has.
    """

    name: None | str
    count: int

    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        count = self.count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        count = d.pop("count")

        search_transactions_response_200_data_item_items_summary_type_0 = cls(
            name=name,
            count=count,
        )

        return search_transactions_response_200_data_item_items_summary_type_0
