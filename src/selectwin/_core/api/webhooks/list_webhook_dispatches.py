import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_webhook_dispatches_response_200 import (
    ListWebhookDispatchesResponse200,
)
from ...models.list_webhook_dispatches_status import ListWebhookDispatchesStatus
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
    status: ListWebhookDispatchesStatus | Unset = UNSET,
    response_status: int | Unset = UNSET,
    only_errored: bool | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    endpoint_id: str | Unset = UNSET,
    responsestatus: int | Unset = UNSET,
    onlyerrored: bool | Unset = UNSET,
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

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["responseStatus"] = response_status

    params["onlyErrored"] = only_errored

    params["endpoint"] = endpoint

    params["endpointId"] = endpoint_id

    params["responsestatus"] = responsestatus

    params["onlyerrored"] = onlyerrored

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/webhooks/dispatches",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWebhookDispatchesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListWebhookDispatchesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWebhookDispatchesResponse200]:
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
    status: ListWebhookDispatchesStatus | Unset = UNSET,
    response_status: int | Unset = UNSET,
    only_errored: bool | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    endpoint_id: str | Unset = UNSET,
    responsestatus: int | Unset = UNSET,
    onlyerrored: bool | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListWebhookDispatchesResponse200]:
    """List webhook dispatches

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (ListWebhookDispatchesStatus | Unset):
        response_status (int | Unset):
        only_errored (bool | Unset):
        endpoint (str | Unset):
        endpoint_id (str | Unset):
        responsestatus (int | Unset):
        onlyerrored (bool | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookDispatchesResponse200]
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
        response_status=response_status,
        only_errored=only_errored,
        endpoint=endpoint,
        endpoint_id=endpoint_id,
        responsestatus=responsestatus,
        onlyerrored=onlyerrored,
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
    status: ListWebhookDispatchesStatus | Unset = UNSET,
    response_status: int | Unset = UNSET,
    only_errored: bool | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    endpoint_id: str | Unset = UNSET,
    responsestatus: int | Unset = UNSET,
    onlyerrored: bool | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListWebhookDispatchesResponse200 | None:
    """List webhook dispatches

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (ListWebhookDispatchesStatus | Unset):
        response_status (int | Unset):
        only_errored (bool | Unset):
        endpoint (str | Unset):
        endpoint_id (str | Unset):
        responsestatus (int | Unset):
        onlyerrored (bool | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookDispatchesResponse200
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
        response_status=response_status,
        only_errored=only_errored,
        endpoint=endpoint,
        endpoint_id=endpoint_id,
        responsestatus=responsestatus,
        onlyerrored=onlyerrored,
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
    status: ListWebhookDispatchesStatus | Unset = UNSET,
    response_status: int | Unset = UNSET,
    only_errored: bool | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    endpoint_id: str | Unset = UNSET,
    responsestatus: int | Unset = UNSET,
    onlyerrored: bool | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListWebhookDispatchesResponse200]:
    """List webhook dispatches

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (ListWebhookDispatchesStatus | Unset):
        response_status (int | Unset):
        only_errored (bool | Unset):
        endpoint (str | Unset):
        endpoint_id (str | Unset):
        responsestatus (int | Unset):
        onlyerrored (bool | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookDispatchesResponse200]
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
        response_status=response_status,
        only_errored=only_errored,
        endpoint=endpoint,
        endpoint_id=endpoint_id,
        responsestatus=responsestatus,
        onlyerrored=onlyerrored,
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
    status: ListWebhookDispatchesStatus | Unset = UNSET,
    response_status: int | Unset = UNSET,
    only_errored: bool | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    endpoint_id: str | Unset = UNSET,
    responsestatus: int | Unset = UNSET,
    onlyerrored: bool | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListWebhookDispatchesResponse200 | None:
    """List webhook dispatches

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        status (ListWebhookDispatchesStatus | Unset):
        response_status (int | Unset):
        only_errored (bool | Unset):
        endpoint (str | Unset):
        endpoint_id (str | Unset):
        responsestatus (int | Unset):
        onlyerrored (bool | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookDispatchesResponse200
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
            response_status=response_status,
            only_errored=only_errored,
            endpoint=endpoint,
            endpoint_id=endpoint_id,
            responsestatus=responsestatus,
            onlyerrored=onlyerrored,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
