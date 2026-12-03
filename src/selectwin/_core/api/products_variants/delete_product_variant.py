from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.delete_product_variant_response_200 import (
    DeleteProductVariantResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    product_id: str,
    variant_id: str,
    *,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/products/{product_id}/variants/{variant_id}".format(
            product_id=quote(str(product_id), safe=""),
            variant_id=quote(str(variant_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeleteProductVariantResponse200 | None:
    if response.status_code == 200:
        response_200 = DeleteProductVariantResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeleteProductVariantResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_id: str,
    variant_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[DeleteProductVariantResponse200]:
    """Delete a product variant

    Args:
        product_id (str):
        variant_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteProductVariantResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        variant_id=variant_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_id: str,
    variant_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> DeleteProductVariantResponse200 | None:
    """Delete a product variant

    Args:
        product_id (str):
        variant_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteProductVariantResponse200
    """

    return sync_detailed(
        product_id=product_id,
        variant_id=variant_id,
        client=client,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    product_id: str,
    variant_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[DeleteProductVariantResponse200]:
    """Delete a product variant

    Args:
        product_id (str):
        variant_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteProductVariantResponse200]
    """

    kwargs = _get_kwargs(
        product_id=product_id,
        variant_id=variant_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_id: str,
    variant_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> DeleteProductVariantResponse200 | None:
    """Delete a product variant

    Args:
        product_id (str):
        variant_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteProductVariantResponse200
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            variant_id=variant_id,
            client=client,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
