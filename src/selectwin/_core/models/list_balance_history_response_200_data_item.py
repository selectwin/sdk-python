from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.list_balance_history_response_200_data_item_direction_type_0 import (
    ListBalanceHistoryResponse200DataItemDirectionType0,
)

if TYPE_CHECKING:
    from ..models.list_balance_history_response_200_data_item_new_balance import (
        ListBalanceHistoryResponse200DataItemNewBalance,
    )
    from ..models.list_balance_history_response_200_data_item_old_balance import (
        ListBalanceHistoryResponse200DataItemOldBalance,
    )
    from ..models.list_balance_history_response_200_data_item_source_type_0 import (
        ListBalanceHistoryResponse200DataItemSourceType0,
    )


T = TypeVar("T", bound="ListBalanceHistoryResponse200DataItem")


@_attrs_define
class ListBalanceHistoryResponse200DataItem:
    """
    Attributes:
        id (int): Sequential id of the movement.
        from_type (None | str): The bucket the money left (`available`, `pending`, `blocked`…); `null` when it came from
            outside.
        to_type (None | str): The bucket the money entered; `null` when it left the balance.
        processed_amount (int): Amount moved, in cents.
        old_balance (ListBalanceHistoryResponse200DataItemOldBalance): The balance before the movement.
        new_balance (ListBalanceHistoryResponse200DataItemNewBalance): The balance after the movement.
        handled_by (None | str): Internal name of what moved the money — prefer `type`.
        type_ (str): What the movement was, as a stable slug (`receivableReleased`, `withdrawal`, `chargebackFee`…) —
            the field to switch on.
        description (str): The same, in Portuguese, ready for the statement line.
        amount (int | None): Effect on the AVAILABLE balance, in cents, signed: positive came in, negative went out, 0
            did not touch it; `null` on old movements.
        direction (ListBalanceHistoryResponse200DataItemDirectionType0 | None): `credit` came into the available
            balance, `debit` went out; `null` when `amount` is 0 or `null`.
        available_after (int | None): The available balance after this movement, in cents.
        category (None | str): Category of a manual adjustment by Selectwin; `null` on automatic movements.
        note (None | str): Note written for you on a manual adjustment, or the description of the invoice paid with the
            balance; `null` otherwise.
        source (ListBalanceHistoryResponse200DataItemSourceType0 | None): The object behind the movement, to open its
            detail; `null` on movements without a recorded source.
        created_at (str): When the resource was created (ISO 8601, UTC).
    """

    id: int
    from_type: None | str
    to_type: None | str
    processed_amount: int
    old_balance: ListBalanceHistoryResponse200DataItemOldBalance
    new_balance: ListBalanceHistoryResponse200DataItemNewBalance
    handled_by: None | str
    type_: str
    description: str
    amount: int | None
    direction: ListBalanceHistoryResponse200DataItemDirectionType0 | None
    available_after: int | None
    category: None | str
    note: None | str
    source: ListBalanceHistoryResponse200DataItemSourceType0 | None
    created_at: str

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_balance_history_response_200_data_item_source_type_0 import (
            ListBalanceHistoryResponse200DataItemSourceType0,
        )

        id = self.id

        from_type: None | str
        from_type = self.from_type

        to_type: None | str
        to_type = self.to_type

        processed_amount = self.processed_amount

        old_balance = self.old_balance.to_dict()

        new_balance = self.new_balance.to_dict()

        handled_by: None | str
        handled_by = self.handled_by

        type_ = self.type_

        description = self.description

        amount: int | None
        amount = self.amount

        direction: None | str
        if isinstance(
            self.direction, ListBalanceHistoryResponse200DataItemDirectionType0
        ):
            direction = self.direction.value
        else:
            direction = self.direction

        available_after: int | None
        available_after = self.available_after

        category: None | str
        category = self.category

        note: None | str
        note = self.note

        source: dict[str, Any] | None
        if isinstance(self.source, ListBalanceHistoryResponse200DataItemSourceType0):
            source = self.source.to_dict()
        else:
            source = self.source

        created_at = self.created_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "fromType": from_type,
                "toType": to_type,
                "processedAmount": processed_amount,
                "oldBalance": old_balance,
                "newBalance": new_balance,
                "handledBy": handled_by,
                "type": type_,
                "description": description,
                "amount": amount,
                "direction": direction,
                "availableAfter": available_after,
                "category": category,
                "note": note,
                "source": source,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_balance_history_response_200_data_item_new_balance import (
            ListBalanceHistoryResponse200DataItemNewBalance,
        )
        from ..models.list_balance_history_response_200_data_item_old_balance import (
            ListBalanceHistoryResponse200DataItemOldBalance,
        )
        from ..models.list_balance_history_response_200_data_item_source_type_0 import (
            ListBalanceHistoryResponse200DataItemSourceType0,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_from_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_type = _parse_from_type(d.pop("fromType"))

        def _parse_to_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        to_type = _parse_to_type(d.pop("toType"))

        processed_amount = d.pop("processedAmount")

        old_balance = ListBalanceHistoryResponse200DataItemOldBalance.from_dict(
            d.pop("oldBalance")
        )

        new_balance = ListBalanceHistoryResponse200DataItemNewBalance.from_dict(
            d.pop("newBalance")
        )

        def _parse_handled_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        handled_by = _parse_handled_by(d.pop("handledBy"))

        type_ = d.pop("type")

        description = d.pop("description")

        def _parse_amount(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_direction(
            data: object,
        ) -> ListBalanceHistoryResponse200DataItemDirectionType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                direction_type_0 = ListBalanceHistoryResponse200DataItemDirectionType0(
                    data
                )

                return direction_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                ListBalanceHistoryResponse200DataItemDirectionType0 | None, data
            )

        direction = _parse_direction(d.pop("direction"))

        def _parse_available_after(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        available_after = _parse_available_after(d.pop("availableAfter"))

        def _parse_category(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category = _parse_category(d.pop("category"))

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        def _parse_source(
            data: object,
        ) -> ListBalanceHistoryResponse200DataItemSourceType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = (
                    ListBalanceHistoryResponse200DataItemSourceType0.from_dict(data)
                )

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListBalanceHistoryResponse200DataItemSourceType0 | None, data)

        source = _parse_source(d.pop("source"))

        created_at = d.pop("createdAt")

        list_balance_history_response_200_data_item = cls(
            id=id,
            from_type=from_type,
            to_type=to_type,
            processed_amount=processed_amount,
            old_balance=old_balance,
            new_balance=new_balance,
            handled_by=handled_by,
            type_=type_,
            description=description,
            amount=amount,
            direction=direction,
            available_after=available_after,
            category=category,
            note=note,
            source=source,
            created_at=created_at,
        )

        return list_balance_history_response_200_data_item
