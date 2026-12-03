import datetime
from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_webhook_events_response_200 import ListWebhookEventsResponse200
from ...models.list_webhook_events_status import ListWebhookEventsStatus
from ...models.list_webhook_events_type import ListWebhookEventsType
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    type_: ListWebhookEventsType | Unset = UNSET,
    resource: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    status: ListWebhookEventsStatus | Unset = UNSET,
    event_id: str | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    resourceid: str | Unset = UNSET,
    eventid: str | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["sort"] = sort

    json_daterange: str | Unset
    if isinstance(daterange, Unset):
        json_daterange = UNSET
    elif isinstance(daterange, datetime.datetime):
        json_daterange = daterange.isoformat()
    else:
        json_daterange = daterange
    params["daterange"] = json_daterange

    json_daterangegt: str | Unset = UNSET
    if not isinstance(daterangegt, Unset):
        json_daterangegt = daterangegt.isoformat()
    params["daterangegt"] = json_daterangegt

    json_daterangegte: str | Unset = UNSET
    if not isinstance(daterangegte, Unset):
        json_daterangegte = daterangegte.isoformat()
    params["daterangegte"] = json_daterangegte

    json_daterangelt: str | Unset = UNSET
    if not isinstance(daterangelt, Unset):
        json_daterangelt = daterangelt.isoformat()
    params["daterangelt"] = json_daterangelt

    json_daterangelte: str | Unset = UNSET
    if not isinstance(daterangelte, Unset):
        json_daterangelte = daterangelte.isoformat()
    params["daterangelte"] = json_daterangelte

    json_type_: str | Unset = UNSET
    if not isinstance(type_, Unset):
        json_type_ = type_.value

    params["type"] = json_type_

    params["resource"] = resource

    params["resourceId"] = resource_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["eventId"] = event_id

    params["endpoint"] = endpoint

    params["resourceid"] = resourceid

    params["eventid"] = eventid

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/webhooks/events",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListWebhookEventsResponse200 | None:
    if response.status_code == 200:
        response_200 = ListWebhookEventsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListWebhookEventsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    type_: ListWebhookEventsType | Unset = UNSET,
    resource: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    status: ListWebhookEventsStatus | Unset = UNSET,
    event_id: str | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    resourceid: str | Unset = UNSET,
    eventid: str | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListWebhookEventsResponse200]:
    """List webhook events

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        type_ (ListWebhookEventsType | Unset):
        resource (str | Unset):
        resource_id (str | Unset):
        status (ListWebhookEventsStatus | Unset):
        event_id (str | Unset):
        endpoint (str | Unset):
        resourceid (str | Unset):
        eventid (str | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookEventsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        type_=type_,
        resource=resource,
        resource_id=resource_id,
        status=status,
        event_id=event_id,
        endpoint=endpoint,
        resourceid=resourceid,
        eventid=eventid,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    type_: ListWebhookEventsType | Unset = UNSET,
    resource: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    status: ListWebhookEventsStatus | Unset = UNSET,
    event_id: str | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    resourceid: str | Unset = UNSET,
    eventid: str | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListWebhookEventsResponse200 | None:
    """List webhook events

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        type_ (ListWebhookEventsType | Unset):
        resource (str | Unset):
        resource_id (str | Unset):
        status (ListWebhookEventsStatus | Unset):
        event_id (str | Unset):
        endpoint (str | Unset):
        resourceid (str | Unset):
        eventid (str | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookEventsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        type_=type_,
        resource=resource,
        resource_id=resource_id,
        status=status,
        event_id=event_id,
        endpoint=endpoint,
        resourceid=resourceid,
        eventid=eventid,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    type_: ListWebhookEventsType | Unset = UNSET,
    resource: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    status: ListWebhookEventsStatus | Unset = UNSET,
    event_id: str | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    resourceid: str | Unset = UNSET,
    eventid: str | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[ListWebhookEventsResponse200]:
    """List webhook events

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        type_ (ListWebhookEventsType | Unset):
        resource (str | Unset):
        resource_id (str | Unset):
        status (ListWebhookEventsStatus | Unset):
        event_id (str | Unset):
        endpoint (str | Unset):
        resourceid (str | Unset):
        eventid (str | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListWebhookEventsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        sort=sort,
        daterange=daterange,
        daterangegt=daterangegt,
        daterangegte=daterangegte,
        daterangelt=daterangelt,
        daterangelte=daterangelte,
        type_=type_,
        resource=resource,
        resource_id=resource_id,
        status=status,
        event_id=event_id,
        endpoint=endpoint,
        resourceid=resourceid,
        eventid=eventid,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    sort: str | Unset = UNSET,
    daterange: datetime.datetime | str | Unset = UNSET,
    daterangegt: datetime.datetime | Unset = UNSET,
    daterangegte: datetime.datetime | Unset = UNSET,
    daterangelt: datetime.datetime | Unset = UNSET,
    daterangelte: datetime.datetime | Unset = UNSET,
    type_: ListWebhookEventsType | Unset = UNSET,
    resource: str | Unset = UNSET,
    resource_id: str | Unset = UNSET,
    status: ListWebhookEventsStatus | Unset = UNSET,
    event_id: str | Unset = UNSET,
    endpoint: str | Unset = UNSET,
    resourceid: str | Unset = UNSET,
    eventid: str | Unset = UNSET,
    x_selectwin_account: str | Unset = UNSET,
) -> ListWebhookEventsResponse200 | None:
    """List webhook events

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        sort (str | Unset):
        daterange (datetime.datetime | str | Unset):
        daterangegt (datetime.datetime | Unset):
        daterangegte (datetime.datetime | Unset):
        daterangelt (datetime.datetime | Unset):
        daterangelte (datetime.datetime | Unset):
        type_ (ListWebhookEventsType | Unset):
        resource (str | Unset):
        resource_id (str | Unset):
        status (ListWebhookEventsStatus | Unset):
        event_id (str | Unset):
        endpoint (str | Unset):
        resourceid (str | Unset):
        eventid (str | Unset):
        x_selectwin_account (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListWebhookEventsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            sort=sort,
            daterange=daterange,
            daterangegt=daterangegt,
            daterangegte=daterangegte,
            daterangelt=daterangelt,
            daterangelte=daterangelte,
            type_=type_,
            resource=resource,
            resource_id=resource_id,
            status=status,
            event_id=event_id,
            endpoint=endpoint,
            resourceid=resourceid,
            eventid=eventid,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
