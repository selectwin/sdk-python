from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_sub_accounts_plan_id_type_1 import ListSubAccountsPlanIdType1
from ...models.list_sub_accounts_response_200 import ListSubAccountsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    plan_id: ListSubAccountsPlanIdType1 | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["sort"] = sort

    params["status"] = status

    params["q"] = q

    json_plan_id: str | Unset
    if isinstance(plan_id, Unset):
        json_plan_id = UNSET
    elif isinstance(plan_id, ListSubAccountsPlanIdType1):
        json_plan_id = plan_id.value
    else:
        json_plan_id = plan_id
    params["planId"] = json_plan_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/marketplace/sub-accounts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListSubAccountsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSubAccountsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListSubAccountsResponse200]:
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
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    plan_id: ListSubAccountsPlanIdType1 | str | Unset = UNSET,
) -> Response[ListSubAccountsResponse200]:
    """List this seller’s sub-accounts

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (str | Unset):
        q (str | Unset):
        plan_id (ListSubAccountsPlanIdType1 | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSubAccountsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        q=q,
        plan_id=plan_id,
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
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    plan_id: ListSubAccountsPlanIdType1 | str | Unset = UNSET,
) -> ListSubAccountsResponse200 | None:
    """List this seller’s sub-accounts

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (str | Unset):
        q (str | Unset):
        plan_id (ListSubAccountsPlanIdType1 | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSubAccountsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        q=q,
        plan_id=plan_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    plan_id: ListSubAccountsPlanIdType1 | str | Unset = UNSET,
) -> Response[ListSubAccountsResponse200]:
    """List this seller’s sub-accounts

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (str | Unset):
        q (str | Unset):
        plan_id (ListSubAccountsPlanIdType1 | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSubAccountsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        status=status,
        q=q,
        plan_id=plan_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    status: str | Unset = UNSET,
    q: str | Unset = UNSET,
    plan_id: ListSubAccountsPlanIdType1 | str | Unset = UNSET,
) -> ListSubAccountsResponse200 | None:
    """List this seller’s sub-accounts

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        status (str | Unset):
        q (str | Unset):
        plan_id (ListSubAccountsPlanIdType1 | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSubAccountsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            sort=sort,
            status=status,
            q=q,
            plan_id=plan_id,
        )
    ).parsed
