from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_subscription_split_put_body import UpdateSubscriptionSplitPutBody
from ...models.update_subscription_split_put_response_200 import (
    UpdateSubscriptionSplitPutResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    subscription_id: str,
    split_id: str,
    *,
    body: UpdateSubscriptionSplitPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/subscriptions/{subscription_id}/splits/{split_id}".format(
            subscription_id=quote(str(subscription_id), safe=""),
            split_id=quote(str(split_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UpdateSubscriptionSplitPutResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateSubscriptionSplitPutResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UpdateSubscriptionSplitPutResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    subscription_id: str,
    split_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSubscriptionSplitPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateSubscriptionSplitPutResponse200]:
    """Update a revenue split

    Args:
        subscription_id (str):
        split_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateSubscriptionSplitPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateSubscriptionSplitPutResponse200]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        split_id=split_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    subscription_id: str,
    split_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSubscriptionSplitPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateSubscriptionSplitPutResponse200 | None:
    """Update a revenue split

    Args:
        subscription_id (str):
        split_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateSubscriptionSplitPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateSubscriptionSplitPutResponse200
    """

    return sync_detailed(
        subscription_id=subscription_id,
        split_id=split_id,
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    subscription_id: str,
    split_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSubscriptionSplitPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[UpdateSubscriptionSplitPutResponse200]:
    """Update a revenue split

    Args:
        subscription_id (str):
        split_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateSubscriptionSplitPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateSubscriptionSplitPutResponse200]
    """

    kwargs = _get_kwargs(
        subscription_id=subscription_id,
        split_id=split_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subscription_id: str,
    split_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSubscriptionSplitPutBody,
    x_selectwin_account: str | Unset = UNSET,
) -> UpdateSubscriptionSplitPutResponse200 | None:
    """Update a revenue split

    Args:
        subscription_id (str):
        split_id (str):
        x_selectwin_account (str | Unset):
        body (UpdateSubscriptionSplitPutBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateSubscriptionSplitPutResponse200
    """

    return (
        await asyncio_detailed(
            subscription_id=subscription_id,
            split_id=split_id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
