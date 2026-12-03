from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_coupon_body import CreateCouponBody
from ...models.create_coupon_response_201 import CreateCouponResponse201
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateCouponBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/coupons",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateCouponResponse201 | None:
    if response.status_code == 201:
        response_201 = CreateCouponResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateCouponResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCouponBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateCouponResponse201]:
    """Create a coupon

    Args:
        x_selectwin_account (str | Unset):
        body (CreateCouponBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCouponResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCouponBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateCouponResponse201 | None:
    """Create a coupon

    Args:
        x_selectwin_account (str | Unset):
        body (CreateCouponBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCouponResponse201
    """

    return sync_detailed(
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCouponBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateCouponResponse201]:
    """Create a coupon

    Args:
        x_selectwin_account (str | Unset):
        body (CreateCouponBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCouponResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCouponBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateCouponResponse201 | None:
    """Create a coupon

    Args:
        x_selectwin_account (str | Unset):
        body (CreateCouponBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCouponResponse201
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
