from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_checkout_telemetry_token_response_200 import (
    CreateCheckoutTelemetryTokenResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: str,
    *,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/checkouts/sessions/{session_id}/telemetry-token".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateCheckoutTelemetryTokenResponse200 | None:
    if response.status_code == 200:
        response_200 = CreateCheckoutTelemetryTokenResponse200.from_dict(
            response.json()
        )

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateCheckoutTelemetryTokenResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateCheckoutTelemetryTokenResponse200]:
    """Mint the per-session telemetry capability for the checkout front-end

    Args:
        session_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCheckoutTelemetryTokenResponse200]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateCheckoutTelemetryTokenResponse200 | None:
    """Mint the per-session telemetry capability for the checkout front-end

    Args:
        session_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCheckoutTelemetryTokenResponse200
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateCheckoutTelemetryTokenResponse200]:
    """Mint the per-session telemetry capability for the checkout front-end

    Args:
        session_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCheckoutTelemetryTokenResponse200]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateCheckoutTelemetryTokenResponse200 | None:
    """Mint the per-session telemetry capability for the checkout front-end

    Args:
        session_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCheckoutTelemetryTokenResponse200
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
