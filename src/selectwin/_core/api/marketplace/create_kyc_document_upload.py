from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_kyc_document_upload_body import CreateKycDocumentUploadBody
from ...models.create_kyc_document_upload_response_201 import (
    CreateKycDocumentUploadResponse201,
)
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: CreateKycDocumentUploadBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/marketplace/kyc/{token}/assets/uploads".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateKycDocumentUploadResponse201 | None:
    if response.status_code == 201:
        response_201 = CreateKycDocumentUploadResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateKycDocumentUploadResponse201]:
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
    body: CreateKycDocumentUploadBody,
) -> Response[CreateKycDocumentUploadResponse201]:
    """Request a presigned KYC document upload via a KYC link

    Args:
        token (str):
        body (CreateKycDocumentUploadBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKycDocumentUploadResponse201]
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
    body: CreateKycDocumentUploadBody,
) -> CreateKycDocumentUploadResponse201 | None:
    """Request a presigned KYC document upload via a KYC link

    Args:
        token (str):
        body (CreateKycDocumentUploadBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKycDocumentUploadResponse201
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
    body: CreateKycDocumentUploadBody,
) -> Response[CreateKycDocumentUploadResponse201]:
    """Request a presigned KYC document upload via a KYC link

    Args:
        token (str):
        body (CreateKycDocumentUploadBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKycDocumentUploadResponse201]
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
    body: CreateKycDocumentUploadBody,
) -> CreateKycDocumentUploadResponse201 | None:
    """Request a presigned KYC document upload via a KYC link

    Args:
        token (str):
        body (CreateKycDocumentUploadBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKycDocumentUploadResponse201
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
