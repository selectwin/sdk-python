from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.test_checkout_payment_link_response_200 import (
    TestCheckoutPaymentLinkResponse200,
)
from ...models.test_checkout_payment_link_response_201 import (
    TestCheckoutPaymentLinkResponse201,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    payment_link_id: str,
    *,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/checkouts/payment-links/{payment_link_id}/test".format(
            payment_link_id=quote(str(payment_link_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201 | None:
    if response.status_code == 200:
        response_200 = TestCheckoutPaymentLinkResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = TestCheckoutPaymentLinkResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    payment_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201]:
    """Create (or refresh) the sandbox test link of a live payment link

    Args:
        payment_link_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201]
    """

    kwargs = _get_kwargs(
        payment_link_id=payment_link_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    payment_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201 | None:
    """Create (or refresh) the sandbox test link of a live payment link

    Args:
        payment_link_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201
    """

    return sync_detailed(
        payment_link_id=payment_link_id,
        client=client,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    payment_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201]:
    """Create (or refresh) the sandbox test link of a live payment link

    Args:
        payment_link_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201]
    """

    kwargs = _get_kwargs(
        payment_link_id=payment_link_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    payment_link_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201 | None:
    """Create (or refresh) the sandbox test link of a live payment link

    Args:
        payment_link_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        TestCheckoutPaymentLinkResponse200 | TestCheckoutPaymentLinkResponse201
    """

    return (
        await asyncio_detailed(
            payment_link_id=payment_link_id,
            client=client,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
