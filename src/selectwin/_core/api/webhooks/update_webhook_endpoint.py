from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_webhook_endpoint_body import UpdateWebhookEndpointBody
from ...models.update_webhook_endpoint_response_200 import (
    UpdateWebhookEndpointResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: UpdateWebhookEndpointBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/webhooks/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UpdateWebhookEndpointResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateWebhookEndpointResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UpdateWebhookEndpointResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWebhookEndpointBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateWebhookEndpointResponse200]:
    """Update a webhook endpoint

    Args:
        id (str):
        x_selectwin_account (str | Unset):
        body (UpdateWebhookEndpointBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateWebhookEndpointResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWebhookEndpointBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateWebhookEndpointResponse200 | None:
    """Update a webhook endpoint

    Args:
        id (str):
        x_selectwin_account (str | Unset):
        body (UpdateWebhookEndpointBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateWebhookEndpointResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWebhookEndpointBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateWebhookEndpointResponse200]:
    """Update a webhook endpoint

    Args:
        id (str):
        x_selectwin_account (str | Unset):
        body (UpdateWebhookEndpointBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateWebhookEndpointResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateWebhookEndpointBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateWebhookEndpointResponse200 | None:
    """Update a webhook endpoint

    Args:
        id (str):
        x_selectwin_account (str | Unset):
        body (UpdateWebhookEndpointBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateWebhookEndpointResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
