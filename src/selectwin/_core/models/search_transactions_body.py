from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.search_transactions_body_method import SearchTransactionsBodyMethod
from ..models.search_transactions_body_status import SearchTransactionsBodyStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.search_transactions_body_customer import (
        SearchTransactionsBodyCustomer,
    )


T = TypeVar("T", bound="SearchTransactionsBody")


@_attrs_define
class SearchTransactionsBody:
    """
    Attributes:
        customer (SearchTransactionsBodyCustomer): Who bought: the charges of a buyer that matches ANY of these (e-mail
            OR document OR phone). At least one.
        status (SearchTransactionsBodyStatus | Unset): Only charges with this status.
        method (SearchTransactionsBodyMethod | Unset): Only charges with this payment method.
        source (str | Unset): Only the charges from this source.
        daterangegte (datetime.datetime | Unset): Created at or after this instant (inclusive).
        daterangelte (datetime.datetime | Unset): Created at or before this instant (inclusive).
        limit (int | Unset): Page size (items per page). Default: 20.
        offset (int | Unset): Offset of the first item (0-based). Default: 0.
        sort (str | Unset): Order of the list by creation: `createdAt` (or `ascending`) for the oldest first; any other
            value keeps the default, newest first (`-createdAt`).
    """

    customer: SearchTransactionsBodyCustomer
    status: SearchTransactionsBodyStatus | Unset = UNSET
    method: SearchTransactionsBodyMethod | Unset = UNSET
    source: str | Unset = UNSET
    daterangegte: datetime.datetime | Unset = UNSET
    daterangelte: datetime.datetime | Unset = UNSET
    limit: int | Unset = 20
    offset: int | Unset = 0
    sort: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        customer = self.customer.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method.value

        source = self.source

        daterangegte: str | Unset = UNSET
        if not isinstance(self.daterangegte, Unset):
            daterangegte = self.daterangegte.isoformat()

        daterangelte: str | Unset = UNSET
        if not isinstance(self.daterangelte, Unset):
            daterangelte = self.daterangelte.isoformat()

        limit = self.limit

        offset = self.offset

        sort = self.sort

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "customer": customer,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if method is not UNSET:
            field_dict["method"] = method
        if source is not UNSET:
            field_dict["source"] = source
        if daterangegte is not UNSET:
            field_dict["daterangegte"] = daterangegte
        if daterangelte is not UNSET:
            field_dict["daterangelte"] = daterangelte
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset
        if sort is not UNSET:
            field_dict["sort"] = sort

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.search_transactions_body_customer import (
            SearchTransactionsBodyCustomer,
        )

        d = dict(src_dict)
        customer = SearchTransactionsBodyCustomer.from_dict(d.pop("customer"))

        _status = d.pop("status", UNSET)
        status: SearchTransactionsBodyStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SearchTransactionsBodyStatus(_status)

        _method = d.pop("method", UNSET)
        method: SearchTransactionsBodyMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = SearchTransactionsBodyMethod(_method)

        source = d.pop("source", UNSET)

        _daterangegte = d.pop("daterangegte", UNSET)
        daterangegte: datetime.datetime | Unset
        if isinstance(_daterangegte, Unset):
            daterangegte = UNSET
        else:
            daterangegte = datetime.datetime.fromisoformat(_daterangegte)

        _daterangelte = d.pop("daterangelte", UNSET)
        daterangelte: datetime.datetime | Unset
        if isinstance(_daterangelte, Unset):
            daterangelte = UNSET
        else:
            daterangelte = datetime.datetime.fromisoformat(_daterangelte)

        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        sort = d.pop("sort", UNSET)

        search_transactions_body = cls(
            customer=customer,
            status=status,
            method=method,
            source=source,
            daterangegte=daterangegte,
            daterangelte=daterangelte,
            limit=limit,
            offset=offset,
            sort=sort,
        )

        search_transactions_body.additional_properties = d
        return search_transactions_body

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
