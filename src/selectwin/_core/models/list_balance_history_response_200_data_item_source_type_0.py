from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.list_balance_history_response_200_data_item_source_type_0_object import (
    ListBalanceHistoryResponse200DataItemSourceType0Object,
)

T = TypeVar("T", bound="ListBalanceHistoryResponse200DataItemSourceType0")


@_attrs_define
class ListBalanceHistoryResponse200DataItemSourceType0:
    """
    Attributes:
        object_ (ListBalanceHistoryResponse200DataItemSourceType0Object): Kind of the source (e.g. `transaction`,
            `withdrawal`).
        id (str): Public id of the source.
    """

    object_: ListBalanceHistoryResponse200DataItemSourceType0Object
    id: str

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ListBalanceHistoryResponse200DataItemSourceType0Object(
            d.pop("object")
        )

        id = d.pop("id")

        list_balance_history_response_200_data_item_source_type_0 = cls(
            object_=object_,
            id=id,
        )

        return list_balance_history_response_200_data_item_source_type_0
