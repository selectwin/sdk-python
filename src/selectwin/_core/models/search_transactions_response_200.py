from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.search_transactions_response_200_searched_by_item import (
    SearchTransactionsResponse200SearchedByItem,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.search_transactions_response_200_data_item import (
        SearchTransactionsResponse200DataItem,
    )
    from ..models.search_transactions_response_200_links import (
        SearchTransactionsResponse200Links,
    )
    from ..models.search_transactions_response_200_merchant import (
        SearchTransactionsResponse200Merchant,
    )
    from ..models.search_transactions_response_200_page import (
        SearchTransactionsResponse200Page,
    )


T = TypeVar("T", bound="SearchTransactionsResponse200")


@_attrs_define
class SearchTransactionsResponse200:
    """
    Attributes:
        offset (int): Offset of the first item of this page, as requested.
        limit (int): Page size, as requested.
        total (int): Total number of items that match the filters.
        page (SearchTransactionsResponse200Page): Paging cursors of the list.
        has_more (bool): `true` when there are more items after this page.
        data (list[SearchTransactionsResponse200DataItem]): The items of this page.
        searched_by (list[SearchTransactionsResponse200SearchedByItem]): The buyer identifiers this search used:
            `email`, `document` and/or `phone`.
        merchant (SearchTransactionsResponse200Merchant | Unset): The account that owns the resource (the merchant of
            record).
        field_links (SearchTransactionsResponse200Links | Unset): Links to related operations, keyed by action (`self`,
            `create`, `update`, `delete`, `list`…).
    """

    offset: int
    limit: int
    total: int
    page: SearchTransactionsResponse200Page
    has_more: bool
    data: list[SearchTransactionsResponse200DataItem]
    searched_by: list[SearchTransactionsResponse200SearchedByItem]
    merchant: SearchTransactionsResponse200Merchant | Unset = UNSET
    field_links: SearchTransactionsResponse200Links | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        offset = self.offset

        limit = self.limit

        total = self.total

        page = self.page.to_dict()

        has_more = self.has_more

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        searched_by = []
        for searched_by_item_data in self.searched_by:
            searched_by_item = searched_by_item_data.value
            searched_by.append(searched_by_item)

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "offset": offset,
                "limit": limit,
                "total": total,
                "page": page,
                "hasMore": has_more,
                "data": data,
                "searchedBy": searched_by,
            }
        )
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_transactions_response_200_data_item import (
            SearchTransactionsResponse200DataItem,
        )
        from ..models.search_transactions_response_200_links import (
            SearchTransactionsResponse200Links,
        )
        from ..models.search_transactions_response_200_merchant import (
            SearchTransactionsResponse200Merchant,
        )
        from ..models.search_transactions_response_200_page import (
            SearchTransactionsResponse200Page,
        )

        d = dict(src_dict)
        offset = d.pop("offset")

        limit = d.pop("limit")

        total = d.pop("total")

        page = SearchTransactionsResponse200Page.from_dict(d.pop("page"))

        has_more = d.pop("hasMore")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SearchTransactionsResponse200DataItem.from_dict(data_item_data)

            data.append(data_item)

        searched_by = []
        _searched_by = d.pop("searchedBy")
        for searched_by_item_data in _searched_by:
            searched_by_item = SearchTransactionsResponse200SearchedByItem(
                searched_by_item_data
            )

            searched_by.append(searched_by_item)

        _merchant = d.pop("merchant", UNSET)
        merchant: SearchTransactionsResponse200Merchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = SearchTransactionsResponse200Merchant.from_dict(_merchant)

        _field_links = d.pop("_links", UNSET)
        field_links: SearchTransactionsResponse200Links | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = SearchTransactionsResponse200Links.from_dict(_field_links)

        search_transactions_response_200 = cls(
            offset=offset,
            limit=limit,
            total=total,
            page=page,
            has_more=has_more,
            data=data,
            searched_by=searched_by,
            merchant=merchant,
            field_links=field_links,
        )

        return search_transactions_response_200
