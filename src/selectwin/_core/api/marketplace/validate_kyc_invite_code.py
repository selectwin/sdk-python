from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.validate_kyc_invite_code_body import ValidateKycInviteCodeBody
from ...models.validate_kyc_invite_code_response_200 import (
    ValidateKycInviteCodeResponse200,
)
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: ValidateKycInviteCodeBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/marketplace/kyc/{token}/onboarding/invite-code/validate".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ValidateKycInviteCodeResponse200 | None:
    if response.status_code == 200:
        response_200 = ValidateKycInviteCodeResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ValidateKycInviteCodeResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ValidateKycInviteCodeBody,
) -> Response[ValidateKycInviteCodeResponse200]:
    """Check an invite code via a KYC link — does not consume

    Args:
        token (str):
        body (ValidateKycInviteCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ValidateKycInviteCodeResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ValidateKycInviteCodeBody,
) -> ValidateKycInviteCodeResponse200 | None:
    """Check an invite code via a KYC link — does not consume

    Args:
        token (str):
        body (ValidateKycInviteCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ValidateKycInviteCodeResponse200
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ValidateKycInviteCodeBody,
) -> Response[ValidateKycInviteCodeResponse200]:
    """Check an invite code via a KYC link — does not consume

    Args:
        token (str):
        body (ValidateKycInviteCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ValidateKycInviteCodeResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: ValidateKycInviteCodeBody,
) -> ValidateKycInviteCodeResponse200 | None:
    """Check an invite code via a KYC link — does not consume

    Args:
        token (str):
        body (ValidateKycInviteCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ValidateKycInviteCodeResponse200
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
