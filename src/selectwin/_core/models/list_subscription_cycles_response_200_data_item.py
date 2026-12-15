from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_subscription_cycles_response_200_data_item_failure_type_0 import (
        ListSubscriptionCyclesResponse200DataItemFailureType0,
    )
    from ..models.list_subscription_cycles_response_200_data_item_links import (
        ListSubscriptionCyclesResponse200DataItemLinks,
    )
    from ..models.list_subscription_cycles_response_200_data_item_merchant import (
        ListSubscriptionCyclesResponse200DataItemMerchant,
    )


T = TypeVar("T", bound="ListSubscriptionCyclesResponse200DataItem")


@_attrs_define
class ListSubscriptionCyclesResponse200DataItem:
    """
    Attributes:
        id (str): Public identifier (scy_/cycle_…)
        cycle (int): Cycle number (1 = the first).
        status (str): Cycle status: `scheduled`, `processing`, `paid`, `failed` or `canceled`.
        start_date (str): When the cycle starts.
        end_date (None | str): The end of the period this cycle's charge pays for, exclusive (the instant the next
            period starts): on a `prepaid` subscription the next cycle's due date, on a `postpaid` one this cycle's own due
            date. `null` until the cycle is paid.
        due_date (str): When the cycle is charged (or due).
        billed_at (None | str): When the cycle was charged; `null` until then.
        updated_at (str): When the resource was last updated (ISO 8601, UTC).
        created_at (str): When the resource was created (ISO 8601, UTC).
        amount (int | None): Amount of the latest charge linked to the cycle, in cents; `null` when none.
        transaction_id (None | str): The latest charge linked to the cycle; `null` when none.
        method (None | str): Payment method of that charge; `null` when none.
        expected_amount (int | None): On the open cycle: what it would charge now, in cents; `null` elsewhere or when it
            cannot be known yet.
        attempts (int): Charge attempts so far (the retry budget is 5).
        next_attempt_at (None | str): When a failed cycle is retried; `null` when it will not be.
        failure (ListSubscriptionCyclesResponse200DataItemFailureType0 | None): Why the cycle failed; `null` when it did
            not, or when the reason was not recorded.
        merchant (ListSubscriptionCyclesResponse200DataItemMerchant | Unset): The account that owns the resource (the
            merchant of record).
        field_links (ListSubscriptionCyclesResponse200DataItemLinks | Unset): Links to related operations, keyed by
            action (`self`, `create`, `update`, `delete`, `list`…).
    """

    id: str
    cycle: int
    status: str
    start_date: str
    end_date: None | str
    due_date: str
    billed_at: None | str
    updated_at: str
    created_at: str
    amount: int | None
    transaction_id: None | str
    method: None | str
    expected_amount: int | None
    attempts: int
    next_attempt_at: None | str
    failure: ListSubscriptionCyclesResponse200DataItemFailureType0 | None
    merchant: ListSubscriptionCyclesResponse200DataItemMerchant | Unset = UNSET
    field_links: ListSubscriptionCyclesResponse200DataItemLinks | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_subscription_cycles_response_200_data_item_failure_type_0 import (
            ListSubscriptionCyclesResponse200DataItemFailureType0,
        )

        id = self.id

        cycle = self.cycle

        status = self.status

        start_date = self.start_date

        end_date: None | str
        end_date = self.end_date

        due_date = self.due_date

        billed_at: None | str
        billed_at = self.billed_at

        updated_at = self.updated_at

        created_at = self.created_at

        amount: int | None
        amount = self.amount

        transaction_id: None | str
        transaction_id = self.transaction_id

        method: None | str
        method = self.method

        expected_amount: int | None
        expected_amount = self.expected_amount

        attempts = self.attempts

        next_attempt_at: None | str
        next_attempt_at = self.next_attempt_at

        failure: dict[str, Any] | None
        if isinstance(
            self.failure, ListSubscriptionCyclesResponse200DataItemFailureType0
        ):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        merchant: dict[str, Any] | Unset = UNSET
        if not isinstance(self.merchant, Unset):
            merchant = self.merchant.to_dict()

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "cycle": cycle,
                "status": status,
                "startDate": start_date,
                "endDate": end_date,
                "dueDate": due_date,
                "billedAt": billed_at,
                "updatedAt": updated_at,
                "createdAt": created_at,
                "amount": amount,
                "transactionId": transaction_id,
                "method": method,
                "expectedAmount": expected_amount,
                "attempts": attempts,
                "nextAttemptAt": next_attempt_at,
                "failure": failure,
            }
        )
        if merchant is not UNSET:
            field_dict["merchant"] = merchant
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_subscription_cycles_response_200_data_item_failure_type_0 import (
            ListSubscriptionCyclesResponse200DataItemFailureType0,
        )
        from ..models.list_subscription_cycles_response_200_data_item_links import (
            ListSubscriptionCyclesResponse200DataItemLinks,
        )
        from ..models.list_subscription_cycles_response_200_data_item_merchant import (
            ListSubscriptionCyclesResponse200DataItemMerchant,
        )

        d = dict(src_dict)
        id = d.pop("id")

        cycle = d.pop("cycle")

        status = d.pop("status")

        start_date = d.pop("startDate")

        def _parse_end_date(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        end_date = _parse_end_date(d.pop("endDate"))

        due_date = d.pop("dueDate")

        def _parse_billed_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billed_at = _parse_billed_at(d.pop("billedAt"))

        updated_at = d.pop("updatedAt")

        created_at = d.pop("createdAt")

        def _parse_amount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_transaction_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        transaction_id = _parse_transaction_id(d.pop("transactionId"))

        def _parse_method(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        method = _parse_method(d.pop("method"))

        def _parse_expected_amount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expected_amount = _parse_expected_amount(d.pop("expectedAmount"))

        attempts = d.pop("attempts")

        def _parse_next_attempt_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt"))

        def _parse_failure(
            data: object,
        ) -> ListSubscriptionCyclesResponse200DataItemFailureType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = (
                    ListSubscriptionCyclesResponse200DataItemFailureType0.from_dict(
                        data
                    )
                )

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListSubscriptionCyclesResponse200DataItemFailureType0 | None, data
            )

        failure = _parse_failure(d.pop("failure"))

        _merchant = d.pop("merchant", UNSET)
        merchant: ListSubscriptionCyclesResponse200DataItemMerchant | Unset
        if isinstance(_merchant, Unset):
            merchant = UNSET
        else:
            merchant = ListSubscriptionCyclesResponse200DataItemMerchant.from_dict(
                _merchant
            )

        _field_links = d.pop("_links", UNSET)
        field_links: ListSubscriptionCyclesResponse200DataItemLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = ListSubscriptionCyclesResponse200DataItemLinks.from_dict(
                _field_links
            )

        list_subscription_cycles_response_200_data_item = cls(
            id=id,
            cycle=cycle,
            status=status,
            start_date=start_date,
            end_date=end_date,
            due_date=due_date,
            billed_at=billed_at,
            updated_at=updated_at,
            created_at=created_at,
            amount=amount,
            transaction_id=transaction_id,
            method=method,
            expected_amount=expected_amount,
            attempts=attempts,
            next_attempt_at=next_attempt_at,
            failure=failure,
            merchant=merchant,
            field_links=field_links,
        )

        return list_subscription_cycles_response_200_data_item
