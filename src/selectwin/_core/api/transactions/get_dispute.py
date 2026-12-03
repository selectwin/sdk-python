from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_dispute_response_200 import GetDisputeResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dispute_id: str,
    *,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/disputes/{dispute_id}".format(
            dispute_id=quote(str(dispute_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetDisputeResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDisputeResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetDisputeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[GetDisputeResponse200]:
    """Retrieve a dispute

    Args:
        dispute_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetDisputeResponse200]
    """

    kwargs = _get_kwargs(
        dispute_id=dispute_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dispute_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> GetDisputeResponse200 | None:
    """Retrieve a dispute

    Args:
        dispute_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetDisputeResponse200
    """

    return sync_detailed(
        dispute_id=dispute_id,
        client=client,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    dispute_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[GetDisputeResponse200]:
    """Retrieve a dispute

    Args:
        dispute_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetDisputeResponse200]
    """

    kwargs = _get_kwargs(
        dispute_id=dispute_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dispute_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> GetDisputeResponse200 | None:
    """Retrieve a dispute

    Args:
        dispute_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetDisputeResponse200
    """

    return (
        await asyncio_detailed(
            dispute_id=dispute_id,
            client=client,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
