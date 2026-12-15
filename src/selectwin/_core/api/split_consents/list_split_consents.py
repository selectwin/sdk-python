from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_split_consents_response_200 import ListSplitConsentsResponse200
from ...models.list_split_consents_side import ListSplitConsentsSide
from ...models.list_split_consents_status import ListSplitConsentsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    side: ListSplitConsentsSide | Unset = ListSplitConsentsSide.RECIPIENT,
    status: ListSplitConsentsStatus | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["sort"] = sort

    json_side: str | Unset = UNSET
    if not isinstance(side, Unset):
        json_side = side.value

    params["side"] = json_side

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/splits/consents",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListSplitConsentsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListSplitConsentsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListSplitConsentsResponse200]:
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
    side: ListSplitConsentsSide | Unset = ListSplitConsentsSide.RECIPIENT,
    status: ListSplitConsentsStatus | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListSplitConsentsResponse200]:
    """List split consents (as recipient or as payer)

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        side (ListSplitConsentsSide | Unset):  Default: ListSplitConsentsSide.RECIPIENT.
        status (ListSplitConsentsStatus | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSplitConsentsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        side=side,
        status=status,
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
    side: ListSplitConsentsSide | Unset = ListSplitConsentsSide.RECIPIENT,
    status: ListSplitConsentsStatus | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListSplitConsentsResponse200 | None:
    """List split consents (as recipient or as payer)

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        side (ListSplitConsentsSide | Unset):  Default: ListSplitConsentsSide.RECIPIENT.
        status (ListSplitConsentsStatus | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSplitConsentsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        sort=sort,
        side=side,
        status=status,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    side: ListSplitConsentsSide | Unset = ListSplitConsentsSide.RECIPIENT,
    status: ListSplitConsentsStatus | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListSplitConsentsResponse200]:
    """List split consents (as recipient or as payer)

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        side (ListSplitConsentsSide | Unset):  Default: ListSplitConsentsSide.RECIPIENT.
        status (ListSplitConsentsStatus | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListSplitConsentsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        side=side,
        status=status,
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
    side: ListSplitConsentsSide | Unset = ListSplitConsentsSide.RECIPIENT,
    status: ListSplitConsentsStatus | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListSplitConsentsResponse200 | None:
    """List split consents (as recipient or as payer)

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        side (ListSplitConsentsSide | Unset):  Default: ListSplitConsentsSide.RECIPIENT.
        status (ListSplitConsentsStatus | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListSplitConsentsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            sort=sort,
            side=side,
            status=status,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
