from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.revoke_split_consent_response_200 import RevokeSplitConsentResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    consent_id: str,
    *,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/repart/consents/{consent_id}".format(
            consent_id=quote(str(consent_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RevokeSplitConsentResponse200 | None:
    if response.status_code == 200:
        response_200 = RevokeSplitConsentResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RevokeSplitConsentResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    consent_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[RevokeSplitConsentResponse200]:
    """Revoke a split consent

    Args:
        consent_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RevokeSplitConsentResponse200]
    """

    kwargs = _get_kwargs(
        consent_id=consent_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    consent_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> RevokeSplitConsentResponse200 | None:
    """Revoke a split consent

    Args:
        consent_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RevokeSplitConsentResponse200
    """

    return sync_detailed(
        consent_id=consent_id,
        client=client,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    consent_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[RevokeSplitConsentResponse200]:
    """Revoke a split consent

    Args:
        consent_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RevokeSplitConsentResponse200]
    """

    kwargs = _get_kwargs(
        consent_id=consent_id,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    consent_id: str,
    *,
    client: AuthenticatedClient | Client,
    x_selectwin_account: str | Unset = UNSET,
) -> RevokeSplitConsentResponse200 | None:
    """Revoke a split consent

    Args:
        consent_id (str):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RevokeSplitConsentResponse200
    """

    return (
        await asyncio_detailed(
            consent_id=consent_id,
            client=client,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
