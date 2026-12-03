from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.search_transactions_response_200_page_offset import (
        SearchTransactionsResponse200PageOffset,
    )


T = TypeVar("T", bound="SearchTransactionsResponse200Page")


@_attrs_define
class SearchTransactionsResponse200Page:
    """Paging cursors of the list.

    Attributes:
        offset (SearchTransactionsResponse200PageOffset): The `offset` to request the first, previous, next and last
            pages.
        current (int): Current page number (1-based).
        total (int): Total number of pages.
    """

    offset: SearchTransactionsResponse200PageOffset
    current: int
    total: int

    def to_dict(self) -> dict[str, Any]:
        offset = self.offset.to_dict()

        current = self.current

        total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "offset": offset,
                "current": current,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_transactions_response_200_page_offset import (
            SearchTransactionsResponse200PageOffset,
        )

        d = dict(src_dict)
        offset = SearchTransactionsResponse200PageOffset.from_dict(d.pop("offset"))

        current = d.pop("current")

        total = d.pop("total")

        search_transactions_response_200_page = cls(
            offset=offset,
            current=current,
            total=total,
        )

        return search_transactions_response_200_page
