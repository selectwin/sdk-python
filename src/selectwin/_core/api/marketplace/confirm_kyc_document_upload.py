from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.confirm_kyc_document_upload_response_200 import (
    ConfirmKycDocumentUploadResponse200,
)
from ...types import Response


def _get_kwargs(
    token: str,
    asset_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/marketplace/kyc/{token}/assets/uploads/{asset_id}/confirm".format(
            token=quote(str(token), safe=""),
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ConfirmKycDocumentUploadResponse200 | None:
    if response.status_code == 200:
        response_200 = ConfirmKycDocumentUploadResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ConfirmKycDocumentUploadResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ConfirmKycDocumentUploadResponse200]:
    """Confirm a KYC document upload via a KYC link

    Args:
        token (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmKycDocumentUploadResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        asset_id=asset_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ConfirmKycDocumentUploadResponse200 | None:
    """Confirm a KYC document upload via a KYC link

    Args:
        token (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmKycDocumentUploadResponse200
    """

    return sync_detailed(
        token=token,
        asset_id=asset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    token: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ConfirmKycDocumentUploadResponse200]:
    """Confirm a KYC document upload via a KYC link

    Args:
        token (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmKycDocumentUploadResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        asset_id=asset_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    asset_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ConfirmKycDocumentUploadResponse200 | None:
    """Confirm a KYC document upload via a KYC link

    Args:
        token (str):
        asset_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmKycDocumentUploadResponse200
    """

    return (
        await asyncio_detailed(
            token=token,
            asset_id=asset_id,
            client=client,
        )
    ).parsed
