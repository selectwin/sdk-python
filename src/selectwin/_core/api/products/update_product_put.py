from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_product_put_body import UpdateProductPutBody
from ...models.update_product_put_response_200 import UpdateProductPutResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    product_id: str,
    *,
    body: UpdateProductPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/products/{product_id}".format(
            product_id=quote(str(product_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UpdateProductPutResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateProductPutResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UpdateProductPutResponse200]:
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
    body: UpdateProductPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateProductPutResponse200]:
    """Update a product

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateProductPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateProductPutResponse200]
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
    body: UpdateProductPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateProductPutResponse200 | None:
    """Update a product

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateProductPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateProductPutResponse200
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
    body: UpdateProductPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateProductPutResponse200]:
    """Update a product

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateProductPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateProductPutResponse200]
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
    body: UpdateProductPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateProductPutResponse200 | None:
    """Update a product

    Args:
        product_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateProductPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateProductPutResponse200
    """

    return (
        await asyncio_detailed(
            product_id=product_id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
