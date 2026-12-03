import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_receivables_order_by import ListReceivablesOrderBy
from ...models.list_receivables_released import ListReceivablesReleased
from ...models.list_receivables_response_200 import ListReceivablesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    released: ListReceivablesReleased | Unset = UNSET,
    id: str | Unset = UNSET,
    expected_onrangegte: datetime.datetime | Unset = UNSET,
    expected_onrangelte: datetime.datetime | Unset = UNSET,
    order_by: ListReceivablesOrderBy | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["sort"] = sort

    json_daterange: str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    elif isinstance(daterange, datetime.datetime):
        json_daterange = daterange.isoformat()
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    json_daterangegt: str | Unset = UNSET
    if not isinstance(daterangegt, Unset):
        json_daterangegt = daterangegt.isoformat()
    params["daterangegt"] = json_daterangegt

    json_daterangegte: str | Unset = UNSET
    if not isinstance(daterangegte, Unset):
        json_daterangegte = daterangegte.isoformat()
    params["daterangegte"] = json_daterangegte

    json_daterangelt: str | Unset = UNSET
    if not isinstance(daterangelt, Unset):
        json_daterangelt = daterangelt.isoformat()
    params["daterangelt"] = json_daterangelt

    json_daterangelte: str | Unset = UNSET
    if not isinstance(daterangelte, Unset):
        json_daterangelte = daterangelte.isoformat()
    params["daterangelte"] = json_daterangelte

    params["status"] = status

    params["transactionId"] = transaction_id

    json_released: str | Unset = UNSET
    if not isinstance(released, Unset):
        json_released = released.value

    params["released"] = json_released

    params["id"] = id

    json_expected_onrangegte: str | Unset = UNSET
    if not isinstance(expected_onrangegte, Unset):
        json_expected_onrangegte = expected_onrangegte.isoformat()
    params["expectedOnrangegte"] = json_expected_onrangegte

    json_expected_onrangelte: str | Unset = UNSET
    if not isinstance(expected_onrangelte, Unset):
        json_expected_onrangelte = expected_onrangelte.isoformat()
    params["expectedOnrangelte"] = json_expected_onrangelte

    json_order_by: str | Unset = UNSET
    if not isinstance(order_by, Unset):
        json_order_by = order_by.value

    params["orderBy"] = json_order_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/receivables",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListReceivablesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListReceivablesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListReceivablesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    released: ListReceivablesReleased | Unset = UNSET,
    id: str | Unset = UNSET,
    expected_onrangegte: datetime.datetime | Unset = UNSET,
    expected_onrangelte: datetime.datetime | Unset = UNSET,
    order_by: ListReceivablesOrderBy | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListReceivablesResponse200]:
    """List receivables

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (str | Unset):
        transaction_id (str | Unset):
        released (ListReceivablesReleased | Unset):
        id (str | Unset):
        expected_onrangegte (datetime.datetime | Unset):
        expected_onrangelte (datetime.datetime | Unset):
        order_by (ListReceivablesOrderBy | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListReceivablesResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        status=status,
        transaction_id=transaction_id,
        released=released,
        id=id,
        expected_onrangegte=expected_onrangegte,
        expected_onrangelte=expected_onrangelte,
        order_by=order_by,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    released: ListReceivablesReleased | Unset = UNSET,
    id: str | Unset = UNSET,
    expected_onrangegte: datetime.datetime | Unset = UNSET,
    expected_onrangelte: datetime.datetime | Unset = UNSET,
    order_by: ListReceivablesOrderBy | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListReceivablesResponse200 | None:
    """List receivables

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (str | Unset):
        transaction_id (str | Unset):
        released (ListReceivablesReleased | Unset):
        id (str | Unset):
        expected_onrangegte (datetime.datetime | Unset):
        expected_onrangelte (datetime.datetime | Unset):
        order_by (ListReceivablesOrderBy | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListReceivablesResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        status=status,
        transaction_id=transaction_id,
        released=released,
        id=id,
        expected_onrangegte=expected_onrangegte,
        expected_onrangelte=expected_onrangelte,
        order_by=order_by,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    released: ListReceivablesReleased | Unset = UNSET,
    id: str | Unset = UNSET,
    expected_onrangegte: datetime.datetime | Unset = UNSET,
    expected_onrangelte: datetime.datetime | Unset = UNSET,
    order_by: ListReceivablesOrderBy | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListReceivablesResponse200]:
    """List receivables

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (str | Unset):
        transaction_id (str | Unset):
        released (ListReceivablesReleased | Unset):
        id (str | Unset):
        expected_onrangegte (datetime.datetime | Unset):
        expected_onrangelte (datetime.datetime | Unset):
        order_by (ListReceivablesOrderBy | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListReceivablesResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        status=status,
        transaction_id=transaction_id,
        released=released,
        id=id,
        expected_onrangegte=expected_onrangegte,
        expected_onrangelte=expected_onrangelte,
        order_by=order_by,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    status: str | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    released: ListReceivablesReleased | Unset = UNSET,
    id: str | Unset = UNSET,
    expected_onrangegte: datetime.datetime | Unset = UNSET,
    expected_onrangelte: datetime.datetime | Unset = UNSET,
    order_by: ListReceivablesOrderBy | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListReceivablesResponse200 | None:
    """List receivables

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (str | Unset):
        transaction_id (str | Unset):
        released (ListReceivablesReleased | Unset):
        id (str | Unset):
        expected_onrangegte (datetime.datetime | Unset):
        expected_onrangelte (datetime.datetime | Unset):
        order_by (ListReceivablesOrderBy | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListReceivablesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            sort=sort,
            daterange=daterange,
            daterangegt=daterangegt,
            daterangegte=daterangegte,
            daterangelt=daterangelt,
            daterangelte=daterangelte,
            status=status,
            transaction_id=transaction_id,
            released=released,
            id=id,
            expected_onrangegte=expected_onrangegte,
            expected_onrangelte=expected_onrangelte,
            order_by=order_by,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
