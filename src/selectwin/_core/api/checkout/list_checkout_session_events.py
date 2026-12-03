from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_checkout_session_events_response_200 import (
    ListCheckoutSessionEventsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    session_id: str,
    *,
    limit: int | Unset = 200,
    after_seq: int | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["afterSeq"] = after_seq

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/checkouts/sessions/{session_id}/events".format(
            session_id=quote(str(session_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListCheckoutSessionEventsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListCheckoutSessionEventsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListCheckoutSessionEventsResponse200]:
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
    limit: int | Unset = 200,
    after_seq: int | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListCheckoutSessionEventsResponse200]:
    """Read the raw interactivity trace of a session (event by event)

    Args:
        session_id (str):
        limit (int | Unset):  Default: 200.
        after_seq (int | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListCheckoutSessionEventsResponse200]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        limit=limit,
        after_seq=after_seq,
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
    limit: int | Unset = 200,
    after_seq: int | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListCheckoutSessionEventsResponse200 | None:
    """Read the raw interactivity trace of a session (event by event)

    Args:
        session_id (str):
        limit (int | Unset):  Default: 200.
        after_seq (int | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListCheckoutSessionEventsResponse200
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        limit=limit,
        after_seq=after_seq,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    after_seq: int | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListCheckoutSessionEventsResponse200]:
    """Read the raw interactivity trace of a session (event by event)

    Args:
        session_id (str):
        limit (int | Unset):  Default: 200.
        after_seq (int | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListCheckoutSessionEventsResponse200]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        limit=limit,
        after_seq=after_seq,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 200,
    after_seq: int | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListCheckoutSessionEventsResponse200 | None:
    """Read the raw interactivity trace of a session (event by event)

    Args:
        session_id (str):
        limit (int | Unset):  Default: 200.
        after_seq (int | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListCheckoutSessionEventsResponse200
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            limit=limit,
            after_seq=after_seq,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
