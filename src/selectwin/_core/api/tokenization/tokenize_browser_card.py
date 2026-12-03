from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.tokenize_browser_card_body import TokenizeBrowserCardBody
from ...models.tokenize_browser_card_response_201 import TokenizeBrowserCardResponse201
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: TokenizeBrowserCardBody,
    pk: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["pk"] = pk

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/tokenization/tokens",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TokenizeBrowserCardResponse201 | None:
    if response.status_code == 201:
        response_201 = TokenizeBrowserCardResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TokenizeBrowserCardResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenizeBrowserCardBody,
    pk: str,
) -> Response[TokenizeBrowserCardResponse201]:
    """Tokenize a card typed in the buyer browser (returns a single-use token)

    Args:
        pk (str):
        body (TokenizeBrowserCardBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenizeBrowserCardResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        pk=pk,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: TokenizeBrowserCardBody,
    pk: str,
) -> TokenizeBrowserCardResponse201 | None:
    """Tokenize a card typed in the buyer browser (returns a single-use token)

    Args:
        pk (str):
        body (TokenizeBrowserCardBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenizeBrowserCardResponse201
    """

    return sync_detailed(
        client=client,
        body=body,
        pk=pk,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: TokenizeBrowserCardBody,
    pk: str,
) -> Response[TokenizeBrowserCardResponse201]:
    """Tokenize a card typed in the buyer browser (returns a single-use token)

    Args:
        pk (str):
        body (TokenizeBrowserCardBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TokenizeBrowserCardResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        pk=pk,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: TokenizeBrowserCardBody,
    pk: str,
) -> TokenizeBrowserCardResponse201 | None:
    """Tokenize a card typed in the buyer browser (returns a single-use token)

    Args:
        pk (str):
        body (TokenizeBrowserCardBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TokenizeBrowserCardResponse201
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            pk=pk,
        )
    ).parsed
