from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.list_checkout_session_events_response_200_object import (
    ListCheckoutSessionEventsResponse200Object,
)

if TYPE_CHECKING:
    from ..models.list_checkout_session_events_response_200_data_item import (
        ListCheckoutSessionEventsResponse200DataItem,
    )


T = TypeVar("T", bound="ListCheckoutSessionEventsResponse200")


@_attrs_define
class ListCheckoutSessionEventsResponse200:
    """
    Attributes:
        object_ (ListCheckoutSessionEventsResponse200Object): Always `list`.
        id (str): Public identifier (sess_/ckts_/ses_…)
        total (int): Total number of events of the session.
        has_more (bool): `true` when there are events after the last one returned (page with `afterSeq`).
        data (list[ListCheckoutSessionEventsResponse200DataItem]): The events, in sequence order.
    """

    object_: ListCheckoutSessionEventsResponse200Object
    id: str
    total: int
    has_more: bool
    data: list[ListCheckoutSessionEventsResponse200DataItem]

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        total = self.total

        has_more = self.has_more

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "total": total,
                "hasMore": has_more,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_checkout_session_events_response_200_data_item import (
            ListCheckoutSessionEventsResponse200DataItem,
        )

        d = dict(src_dict)
        object_ = ListCheckoutSessionEventsResponse200Object(d.pop("object"))

        id = d.pop("id")

        total = d.pop("total")

        has_more = d.pop("hasMore")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ListCheckoutSessionEventsResponse200DataItem.from_dict(
                data_item_data
            )

            data.append(data_item)

        list_checkout_session_events_response_200 = cls(
            object_=object_,
            id=id,
            total=total,
            has_more=has_more,
            data=data,
        )

        return list_checkout_session_events_response_200
