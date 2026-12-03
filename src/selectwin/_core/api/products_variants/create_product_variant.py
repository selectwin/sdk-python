from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_product_variant_body import CreateProductVariantBody
from ...models.create_product_variant_response_201 import (
    CreateProductVariantResponse201,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    product_id: str,
    *,
    body: CreateProductVariantBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/products/{product_id}/variants".format(
            product_id=quote(str(product_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateProductVariantResponse201 | None:
    if response.status_code == 201:
        response_201 = CreateProductVariantResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateProductVariantResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductVariantBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateProductVariantResponse201]:
    """Create a product variant

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (CreateProductVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateProductVariantResponse201]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductVariantBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateProductVariantResponse201 | None:
    """Create a product variant

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (CreateProductVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateProductVariantResponse201
    """

    return sync_detailed(
        product_id=product_id,
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductVariantBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateProductVariantResponse201]:
    """Create a product variant

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (CreateProductVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateProductVariantResponse201]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateProductVariantBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateProductVariantResponse201 | None:
    """Create a product variant

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (CreateProductVariantBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateProductVariantResponse201
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
