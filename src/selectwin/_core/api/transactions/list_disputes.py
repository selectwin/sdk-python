import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_disputes_outcome import ListDisputesOutcome
from ...models.list_disputes_response_200 import ListDisputesResponse200
from ...models.list_disputes_status import ListDisputesStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    status: ListDisputesStatus | Unset = UNSET,
    outcome: ListDisputesOutcome | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    customer_id: str | Unset = UNSET,
    openedrangegte: datetime.datetime | Unset = UNSET,
    openedrangelte: datetime.datetime | Unset = UNSET,
    updatedrangegte: datetime.datetime | Unset = UNSET,
    updatedrangelte: datetime.datetime | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["sort"] = sort

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    json_outcome: str | Unset = UNSET
    if not isinstance(outcome, Unset):
        json_outcome = outcome.value

    params["outcome"] = json_outcome

    params["transactionId"] = transaction_id

    params["customerId"] = customer_id

    json_openedrangegte: str | Unset = UNSET
    if not isinstance(openedrangegte, Unset):
        json_openedrangegte = openedrangegte.isoformat()
    params["openedrangegte"] = json_openedrangegte

    json_openedrangelte: str | Unset = UNSET
    if not isinstance(openedrangelte, Unset):
        json_openedrangelte = openedrangelte.isoformat()
    params["openedrangelte"] = json_openedrangelte

    json_updatedrangegte: str | Unset = UNSET
    if not isinstance(updatedrangegte, Unset):
        json_updatedrangegte = updatedrangegte.isoformat()
    params["updatedrangegte"] = json_updatedrangegte

    json_updatedrangelte: str | Unset = UNSET
    if not isinstance(updatedrangelte, Unset):
        json_updatedrangelte = updatedrangelte.isoformat()
    params["updatedrangelte"] = json_updatedrangelte

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/disputes",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListDisputesResponse200 | None:
    if response.status_code == 200:
        response_200 = ListDisputesResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListDisputesResponse200]:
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
    status: ListDisputesStatus | Unset = UNSET,
    outcome: ListDisputesOutcome | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    customer_id: str | Unset = UNSET,
    openedrangegte: datetime.datetime | Unset = UNSET,
    openedrangelte: datetime.datetime | Unset = UNSET,
    updatedrangegte: datetime.datetime | Unset = UNSET,
    updatedrangelte: datetime.datetime | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListDisputesResponse200]:
    """List disputes

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (ListDisputesStatus | Unset):
        outcome (ListDisputesOutcome | Unset):
        transaction_id (str | Unset):
        customer_id (str | Unset):
        openedrangegte (datetime.datetime | Unset):
        openedrangelte (datetime.datetime | Unset):
        updatedrangegte (datetime.datetime | Unset):
        updatedrangelte (datetime.datetime | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListDisputesResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        outcome=outcome,
        transaction_id=transaction_id,
        customer_id=customer_id,
        openedrangegte=openedrangegte,
        openedrangelte=openedrangelte,
        updatedrangegte=updatedrangegte,
        updatedrangelte=updatedrangelte,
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
    status: ListDisputesStatus | Unset = UNSET,
    outcome: ListDisputesOutcome | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    customer_id: str | Unset = UNSET,
    openedrangegte: datetime.datetime | Unset = UNSET,
    openedrangelte: datetime.datetime | Unset = UNSET,
    updatedrangegte: datetime.datetime | Unset = UNSET,
    updatedrangelte: datetime.datetime | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListDisputesResponse200 | None:
    """List disputes

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (ListDisputesStatus | Unset):
        outcome (ListDisputesOutcome | Unset):
        transaction_id (str | Unset):
        customer_id (str | Unset):
        openedrangegte (datetime.datetime | Unset):
        openedrangelte (datetime.datetime | Unset):
        updatedrangegte (datetime.datetime | Unset):
        updatedrangelte (datetime.datetime | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListDisputesResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        outcome=outcome,
        transaction_id=transaction_id,
        customer_id=customer_id,
        openedrangegte=openedrangegte,
        openedrangelte=openedrangelte,
        updatedrangegte=updatedrangegte,
        updatedrangelte=updatedrangelte,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    status: ListDisputesStatus | Unset = UNSET,
    outcome: ListDisputesOutcome | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    customer_id: str | Unset = UNSET,
    openedrangegte: datetime.datetime | Unset = UNSET,
    openedrangelte: datetime.datetime | Unset = UNSET,
    updatedrangegte: datetime.datetime | Unset = UNSET,
    updatedrangelte: datetime.datetime | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListDisputesResponse200]:
    """List disputes

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (ListDisputesStatus | Unset):
        outcome (ListDisputesOutcome | Unset):
        transaction_id (str | Unset):
        customer_id (str | Unset):
        openedrangegte (datetime.datetime | Unset):
        openedrangelte (datetime.datetime | Unset):
        updatedrangegte (datetime.datetime | Unset):
        updatedrangelte (datetime.datetime | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListDisputesResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        outcome=outcome,
        transaction_id=transaction_id,
        customer_id=customer_id,
        openedrangegte=openedrangegte,
        openedrangelte=openedrangelte,
        updatedrangegte=updatedrangegte,
        updatedrangelte=updatedrangelte,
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
    status: ListDisputesStatus | Unset = UNSET,
    outcome: ListDisputesOutcome | Unset = UNSET,
    transaction_id: str | Unset = UNSET,
    customer_id: str | Unset = UNSET,
    openedrangegte: datetime.datetime | Unset = UNSET,
    openedrangelte: datetime.datetime | Unset = UNSET,
    updatedrangegte: datetime.datetime | Unset = UNSET,
    updatedrangelte: datetime.datetime | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListDisputesResponse200 | None:
    """List disputes

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (ListDisputesStatus | Unset):
        outcome (ListDisputesOutcome | Unset):
        transaction_id (str | Unset):
        customer_id (str | Unset):
        openedrangegte (datetime.datetime | Unset):
        openedrangelte (datetime.datetime | Unset):
        updatedrangegte (datetime.datetime | Unset):
        updatedrangelte (datetime.datetime | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListDisputesResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            sort=sort,
            status=status,
            outcome=outcome,
            transaction_id=transaction_id,
            customer_id=customer_id,
            openedrangegte=openedrangegte,
            openedrangelte=openedrangelte,
            updatedrangegte=updatedrangegte,
            updatedrangelte=updatedrangelte,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
