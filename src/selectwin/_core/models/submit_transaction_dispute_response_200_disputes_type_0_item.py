from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.submit_transaction_dispute_response_200_disputes_type_0_item_outcome_type_0 import (
    SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0 import (
        SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
    )


T = TypeVar("T", bound="SubmitTransactionDisputeResponse200DisputesType0Item")


@_attrs_define
class SubmitTransactionDisputeResponse200DisputesType0Item:
    """
    Attributes:
        id (None | str): Dispute id.
        return_email (None | str): E-mail that receives the outcome.
        description (None | str): Your defense text.
        status (None | str): Status of the dispute.
        reason (None | str): Why the buyer contested.
        reason_code (None | str): Reason code of the card network.
        reason_description (None | str): Description of the reason.
        opened_at (None | str): When the dispute was opened.
        closed_at (None | str): When it was closed; `null` while open.
        outcome (None | SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0): How it ended: `won` (the
            charge is approved again) or `lost` (chargeback); `null` while open.
        decided_at (None | str): When it was decided; `null` while open.
        deadline (None | SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0): The evidence deadline,
            derived from `openedAt`; `null` when the opening date is unknown.
        updated_at (None | str):
        created_at (None | str):
        delivery_proof (Any | None | Unset): Delivery proof you attached; `null` when none.
        shipment_proof (Any | None | Unset): Shipment proof you attached; `null` when none.
        delivery_receipts (Any | None | Unset): Delivery receipts you attached; `null` when none.
        fiscal_documents (Any | None | Unset): Fiscal documents you attached; `null` when none.
        communication_proof (Any | None | Unset): Communication proof you attached; `null` when none.
    """

    id: None | str
    return_email: None | str
    description: None | str
    status: None | str
    reason: None | str
    reason_code: None | str
    reason_description: None | str
    opened_at: None | str
    closed_at: None | str
    outcome: None | SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0
    decided_at: None | str
    deadline: None | SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0
    updated_at: None | str
    created_at: None | str
    delivery_proof: Any | None | Unset = UNSET
    shipment_proof: Any | None | Unset = UNSET
    delivery_receipts: Any | None | Unset = UNSET
    fiscal_documents: Any | None | Unset = UNSET
    communication_proof: Any | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0 import (
            SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
        )

        id: None | str
        id = self.id

        return_email: None | str
        return_email = self.return_email

        description: None | str
        description = self.description

        status: None | str
        status = self.status

        reason: None | str
        reason = self.reason

        reason_code: None | str
        reason_code = self.reason_code

        reason_description: None | str
        reason_description = self.reason_description

        opened_at: None | str
        opened_at = self.opened_at

        closed_at: None | str
        closed_at = self.closed_at

        outcome: None | str
        if isinstance(
            self.outcome,
            SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0,
        ):
            outcome = self.outcome.value
        else:
            outcome = self.outcome

        decided_at: None | str
        decided_at = self.decided_at

        deadline: dict[str, Any] | None
        if isinstance(
            self.deadline,
            SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
        ):
            deadline = self.deadline.to_dict()
        else:
            deadline = self.deadline

        updated_at: None | str
        updated_at = self.updated_at

        created_at: None | str
        created_at = self.created_at

        delivery_proof: Any | None | Unset
        if isinstance(self.delivery_proof, Unset):
            delivery_proof = UNSET
        else:
            delivery_proof = self.delivery_proof

        shipment_proof: Any | None | Unset
        if isinstance(self.shipment_proof, Unset):
            shipment_proof = UNSET
        else:
            shipment_proof = self.shipment_proof

        delivery_receipts: Any | None | Unset
        if isinstance(self.delivery_receipts, Unset):
            delivery_receipts = UNSET
        else:
            delivery_receipts = self.delivery_receipts

        fiscal_documents: Any | None | Unset
        if isinstance(self.fiscal_documents, Unset):
            fiscal_documents = UNSET
        else:
            fiscal_documents = self.fiscal_documents

        communication_proof: Any | None | Unset
        if isinstance(self.communication_proof, Unset):
            communication_proof = UNSET
        else:
            communication_proof = self.communication_proof

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "returnEmail": return_email,
                "description": description,
                "status": status,
                "reason": reason,
                "reasonCode": reason_code,
                "reasonDescription": reason_description,
                "openedAt": opened_at,
                "closedAt": closed_at,
                "outcome": outcome,
                "decidedAt": decided_at,
                "deadline": deadline,
                "updatedAt": updated_at,
                "createdAt": created_at,
            }
        )
        if delivery_proof is not UNSET:
            field_dict["deliveryProof"] = delivery_proof
        if shipment_proof is not UNSET:
            field_dict["shipmentProof"] = shipment_proof
        if delivery_receipts is not UNSET:
            field_dict["deliveryReceipts"] = delivery_receipts
        if fiscal_documents is not UNSET:
            field_dict["fiscalDocuments"] = fiscal_documents
        if communication_proof is not UNSET:
            field_dict["communicationProof"] = communication_proof

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_transaction_dispute_response_200_disputes_type_0_item_deadline_type_0 import (
            SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
        )

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_return_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        return_email = _parse_return_email(d.pop("returnEmail"))

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_reason_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason_code = _parse_reason_code(d.pop("reasonCode"))

        def _parse_reason_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason_description = _parse_reason_description(d.pop("reasonDescription"))

        def _parse_opened_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        opened_at = _parse_opened_at(d.pop("openedAt"))

        def _parse_closed_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        closed_at = _parse_closed_at(d.pop("closedAt"))

        def _parse_outcome(
            data: object,
        ) -> None | SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_0 = (
                    SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0(
                        data
                    )
                )

                return outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | SubmitTransactionDisputeResponse200DisputesType0ItemOutcomeType0,
                data,
            )

        outcome = _parse_outcome(d.pop("outcome"))

        def _parse_decided_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))

        def _parse_deadline(
            data: object,
        ) -> None | SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deadline_type_0 = SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0.from_dict(
                    data
                )

                return deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None
                | SubmitTransactionDisputeResponse200DisputesType0ItemDeadlineType0,
                data,
            )

        deadline = _parse_deadline(d.pop("deadline"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        def _parse_delivery_proof(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        delivery_proof = _parse_delivery_proof(d.pop("deliveryProof", UNSET))

        def _parse_shipment_proof(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        shipment_proof = _parse_shipment_proof(d.pop("shipmentProof", UNSET))

        def _parse_delivery_receipts(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        delivery_receipts = _parse_delivery_receipts(d.pop("deliveryReceipts", UNSET))

        def _parse_fiscal_documents(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        fiscal_documents = _parse_fiscal_documents(d.pop("fiscalDocuments", UNSET))

        def _parse_communication_proof(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        communication_proof = _parse_communication_proof(
            d.pop("communicationProof", UNSET)
        )

        submit_transaction_dispute_response_200_disputes_type_0_item = cls(
            id=id,
            return_email=return_email,
            description=description,
            status=status,
            reason=reason,
            reason_code=reason_code,
            reason_description=reason_description,
            opened_at=opened_at,
            closed_at=closed_at,
            outcome=outcome,
            decided_at=decided_at,
            deadline=deadline,
            updated_at=updated_at,
            created_at=created_at,
            delivery_proof=delivery_proof,
            shipment_proof=shipment_proof,
            delivery_receipts=delivery_receipts,
            fiscal_documents=fiscal_documents,
            communication_proof=communication_proof,
        )

        return submit_transaction_dispute_response_200_disputes_type_0_item
