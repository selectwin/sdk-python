from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cancel_transaction_body import CancelTransactionBody
from ...models.cancel_transaction_response_202 import CancelTransactionResponse202
from ...types import UNSET, Response, Unset


def _get_kwargs(
    transaction_id: str,
    *,
    body: CancelTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/transactions/{transaction_id}/cancel".format(
            transaction_id=quote(str(transaction_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CancelTransactionResponse202 | None:
    if response.status_code == 202:
        response_202 = CancelTransactionResponse202.from_dict(response.json())

        return response_202

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CancelTransactionResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CancelTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CancelTransactionResponse202]:
    """Cancel a pending Pix or boleto

    Args:
        transaction_id (str):
        x_selectwin_account (str | Unset):
        body (CancelTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelTransactionResponse202]
    """

    kwargs = _get_kwargs(
        transaction_id=transaction_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CancelTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CancelTransactionResponse202 | None:
    """Cancel a pending Pix or boleto

    Args:
        transaction_id (str):
        x_selectwin_account (str | Unset):
        body (CancelTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelTransactionResponse202
    """

    return sync_detailed(
        transaction_id=transaction_id,
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CancelTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CancelTransactionResponse202]:
    """Cancel a pending Pix or boleto

    Args:
        transaction_id (str):
        x_selectwin_account (str | Unset):
        body (CancelTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CancelTransactionResponse202]
    """

    kwargs = _get_kwargs(
        transaction_id=transaction_id,
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    transaction_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CancelTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CancelTransactionResponse202 | None:
    """Cancel a pending Pix or boleto

    Args:
        transaction_id (str):
        x_selectwin_account (str | Unset):
        body (CancelTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CancelTransactionResponse202
    """

    return (
        await asyncio_detailed(
            transaction_id=transaction_id,
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
