from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_transaction_body import CreateTransactionBody
from ...models.create_transaction_response_201 import CreateTransactionResponse201
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(x_selectwin_account, Unset):
        headers["X-Selectwin-Account"] = x_selectwin_account

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/transactions",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateTransactionResponse201 | None:
    if response.status_code == 201:
        response_201 = CreateTransactionResponse201.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateTransactionResponse201]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateTransactionResponse201]:
    r"""Create a transaction (charge)

     Creates a transaction (charge) on credit card, Pix or boleto (and NuPay, on enabled accounts).

    **Creation is asynchronous.** The `201` comes back `pending` (or `fraud-review`) and the outcome
    arrives by webhook (`transaction.approved`, `transaction.failed`…). The Pix copy-and-paste code and
    QR link (`payment.pixQrCodeEmv`, `payment.pixQrCodeUrl`) and the boleto line and link
    (`payment.billetBarcode`, `payment.billetUrl`) are not in the `201`: they arrive on the
    `transaction.pending` webhook and stay on the transaction read.

    **Conditional rules (the API checks them; they are not in the JSON Schema):**
    - `customer` takes the `id` of a saved customer **or** the inline data (`firstName`, `lastName` and
    `email`).
    - `payment.method=credit` requires `payment.card.id` (saved card), `payment.card.token` (card
    tokenized in the browser) or the full card (`holderName`, `expirationMonth`, `expirationYear`,
    `numbering`, `securityCode`).
    - `payment.method=billet` requires `billing.address.id` (saved address) or the inline address
    (`postcode`, `street`, `number`).
    - `payment.method=nupay` requires `payment.nupay.returnUrl` and `payment.nupay.cancelUrl`, in a
    single installment and without a card; on an account that is not enabled, `422
    paymentMethodNotAvailable`.
    - If `items[]` is sent, the sum of `unitPrice × quantity` must equal `amount`.
    - Discounts only by a catalog coupon code: `discounts: [{ \"code\": \"BEMVINDO10\" }]`.

    See the examples per method (credit / pix / billet / creditWithCart).

    Args:
        x_selectwin_account (str | Unset):
        body (CreateTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTransactionResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateTransactionResponse201 | None:
    r"""Create a transaction (charge)

     Creates a transaction (charge) on credit card, Pix or boleto (and NuPay, on enabled accounts).

    **Creation is asynchronous.** The `201` comes back `pending` (or `fraud-review`) and the outcome
    arrives by webhook (`transaction.approved`, `transaction.failed`…). The Pix copy-and-paste code and
    QR link (`payment.pixQrCodeEmv`, `payment.pixQrCodeUrl`) and the boleto line and link
    (`payment.billetBarcode`, `payment.billetUrl`) are not in the `201`: they arrive on the
    `transaction.pending` webhook and stay on the transaction read.

    **Conditional rules (the API checks them; they are not in the JSON Schema):**
    - `customer` takes the `id` of a saved customer **or** the inline data (`firstName`, `lastName` and
    `email`).
    - `payment.method=credit` requires `payment.card.id` (saved card), `payment.card.token` (card
    tokenized in the browser) or the full card (`holderName`, `expirationMonth`, `expirationYear`,
    `numbering`, `securityCode`).
    - `payment.method=billet` requires `billing.address.id` (saved address) or the inline address
    (`postcode`, `street`, `number`).
    - `payment.method=nupay` requires `payment.nupay.returnUrl` and `payment.nupay.cancelUrl`, in a
    single installment and without a card; on an account that is not enabled, `422
    paymentMethodNotAvailable`.
    - If `items[]` is sent, the sum of `unitPrice × quantity` must equal `amount`.
    - Discounts only by a catalog coupon code: `discounts: [{ \"code\": \"BEMVINDO10\" }]`.

    See the examples per method (credit / pix / billet / creditWithCart).

    Args:
        x_selectwin_account (str | Unset):
        body (CreateTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTransactionResponse201
    """

    return sync_detailed(
        client=client,
        body=body,
        x_selectwin_account=x_selectwin_account,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> Response[CreateTransactionResponse201]:
    r"""Create a transaction (charge)

     Creates a transaction (charge) on credit card, Pix or boleto (and NuPay, on enabled accounts).

    **Creation is asynchronous.** The `201` comes back `pending` (or `fraud-review`) and the outcome
    arrives by webhook (`transaction.approved`, `transaction.failed`…). The Pix copy-and-paste code and
    QR link (`payment.pixQrCodeEmv`, `payment.pixQrCodeUrl`) and the boleto line and link
    (`payment.billetBarcode`, `payment.billetUrl`) are not in the `201`: they arrive on the
    `transaction.pending` webhook and stay on the transaction read.

    **Conditional rules (the API checks them; they are not in the JSON Schema):**
    - `customer` takes the `id` of a saved customer **or** the inline data (`firstName`, `lastName` and
    `email`).
    - `payment.method=credit` requires `payment.card.id` (saved card), `payment.card.token` (card
    tokenized in the browser) or the full card (`holderName`, `expirationMonth`, `expirationYear`,
    `numbering`, `securityCode`).
    - `payment.method=billet` requires `billing.address.id` (saved address) or the inline address
    (`postcode`, `street`, `number`).
    - `payment.method=nupay` requires `payment.nupay.returnUrl` and `payment.nupay.cancelUrl`, in a
    single installment and without a card; on an account that is not enabled, `422
    paymentMethodNotAvailable`.
    - If `items[]` is sent, the sum of `unitPrice × quantity` must equal `amount`.
    - Discounts only by a catalog coupon code: `discounts: [{ \"code\": \"BEMVINDO10\" }]`.

    See the examples per method (credit / pix / billet / creditWithCart).

    Args:
        x_selectwin_account (str | Unset):
        body (CreateTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateTransactionResponse201]
    """

    kwargs = _get_kwargs(
        body=body,
        x_selectwin_account=x_selectwin_account,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateTransactionBody,
    x_selectwin_account: str | Unset = UNSET,
) -> CreateTransactionResponse201 | None:
    r"""Create a transaction (charge)

     Creates a transaction (charge) on credit card, Pix or boleto (and NuPay, on enabled accounts).

    **Creation is asynchronous.** The `201` comes back `pending` (or `fraud-review`) and the outcome
    arrives by webhook (`transaction.approved`, `transaction.failed`…). The Pix copy-and-paste code and
    QR link (`payment.pixQrCodeEmv`, `payment.pixQrCodeUrl`) and the boleto line and link
    (`payment.billetBarcode`, `payment.billetUrl`) are not in the `201`: they arrive on the
    `transaction.pending` webhook and stay on the transaction read.

    **Conditional rules (the API checks them; they are not in the JSON Schema):**
    - `customer` takes the `id` of a saved customer **or** the inline data (`firstName`, `lastName` and
    `email`).
    - `payment.method=credit` requires `payment.card.id` (saved card), `payment.card.token` (card
    tokenized in the browser) or the full card (`holderName`, `expirationMonth`, `expirationYear`,
    `numbering`, `securityCode`).
    - `payment.method=billet` requires `billing.address.id` (saved address) or the inline address
    (`postcode`, `street`, `number`).
    - `payment.method=nupay` requires `payment.nupay.returnUrl` and `payment.nupay.cancelUrl`, in a
    single installment and without a card; on an account that is not enabled, `422
    paymentMethodNotAvailable`.
    - If `items[]` is sent, the sum of `unitPrice × quantity` must equal `amount`.
    - Discounts only by a catalog coupon code: `discounts: [{ \"code\": \"BEMVINDO10\" }]`.

    See the examples per method (credit / pix / billet / creditWithCart).

    Args:
        x_selectwin_account (str | Unset):
        body (CreateTransactionBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateTransactionResponse201
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_selectwin_account=x_selectwin_account,
        )
    ).parsed
