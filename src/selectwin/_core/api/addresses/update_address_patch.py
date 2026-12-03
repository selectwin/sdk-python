from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_address_patch_body import UpdateAddressPatchBody
from ...models.update_address_patch_response_200 import UpdateAddressPatchResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    address_id: str,
    *,
    body: UpdateAddressPatchBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/addresses/{address_id}".format(
            address_id=quote(str(address_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UpdateAddressPatchResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAddressPatchResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UpdateAddressPatchResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    address_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAddressPatchBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateAddressPatchResponse200]:
    """Update an address

    Args:
        address_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateAddressPatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateAddressPatchResponse200]
    """

    kwargs = _get_kwargs(
        address_id=address_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    address_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAddressPatchBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateAddressPatchResponse200 | None:
    """Update an address

    Args:
        address_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateAddressPatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateAddressPatchResponse200
    """

    return sync_detailed(
        address_id=address_id,
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    address_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAddressPatchBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateAddressPatchResponse200]:
    """Update an address

    Args:
        address_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateAddressPatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateAddressPatchResponse200]
    """

    kwargs = _get_kwargs(
        address_id=address_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    address_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAddressPatchBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateAddressPatchResponse200 | None:
    """Update an address

    Args:
        address_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateAddressPatchBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateAddressPatchResponse200
    """

    return (
        await asyncio_detailed(
            address_id=address_id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
