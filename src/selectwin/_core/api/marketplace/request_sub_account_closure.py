from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.request_sub_account_closure_body import RequestSubAccountClosureBody
from ...models.request_sub_account_closure_response_200 import (
    RequestSubAccountClosureResponse200,
)
from ...types import Response


def _get_kwargs(
    company_id: str,
    *,
    body: RequestSubAccountClosureBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/marketplace/sub-accounts/{company_id}/closure-request".format(
            company_id=quote(str(company_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RequestSubAccountClosureResponse200 | None:
    if response.status_code == 200:
        response_200 = RequestSubAccountClosureResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RequestSubAccountClosureResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    company_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestSubAccountClosureBody,
) -> Response[RequestSubAccountClosureResponse200]:
    """Request the closure of a sub-account (Selectwin reviews and executes)

    Args:
        company_id (str):
        body (RequestSubAccountClosureBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestSubAccountClosureResponse200]
    """

    kwargs = _get_kwargs(
        company_id=company_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    company_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestSubAccountClosureBody,
) -> RequestSubAccountClosureResponse200 | None:
    """Request the closure of a sub-account (Selectwin reviews and executes)

    Args:
        company_id (str):
        body (RequestSubAccountClosureBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestSubAccountClosureResponse200
    """

    return sync_detailed(
        company_id=company_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    company_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestSubAccountClosureBody,
) -> Response[RequestSubAccountClosureResponse200]:
    """Request the closure of a sub-account (Selectwin reviews and executes)

    Args:
        company_id (str):
        body (RequestSubAccountClosureBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RequestSubAccountClosureResponse200]
    """

    kwargs = _get_kwargs(
        company_id=company_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    company_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestSubAccountClosureBody,
) -> RequestSubAccountClosureResponse200 | None:
    """Request the closure of a sub-account (Selectwin reviews and executes)

    Args:
        company_id (str):
        body (RequestSubAccountClosureBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RequestSubAccountClosureResponse200
    """

    return (
        await asyncio_detailed(
            company_id=company_id,
            client=client,
            body=body,
        )
    ).parsed
