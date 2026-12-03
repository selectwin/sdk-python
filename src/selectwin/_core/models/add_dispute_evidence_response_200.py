from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.add_dispute_evidence_response_200_outcome_type_0 import (
    AddDisputeEvidenceResponse200OutcomeType0,
)
from ..models.add_dispute_evidence_response_200_reason_category import (
    AddDisputeEvidenceResponse200ReasonCategory,
)
from ..models.add_dispute_evidence_response_200_status import (
    AddDisputeEvidenceResponse200Status,
)

if TYPE_CHECKING:
    from ..models.add_dispute_evidence_response_200_deadline import (
        AddDisputeEvidenceResponse200Deadline,
    )
    from ..models.add_dispute_evidence_response_200_evidence import (
        AddDisputeEvidenceResponse200Evidence,
    )


T = TypeVar("T", bound="AddDisputeEvidenceResponse200")


@_attrs_define
class AddDisputeEvidenceResponse200:
    """
    Attributes:
        id (str): The dispute id.
        transaction_id (None | str): The disputed transaction.
        customer_id (None | str): The customer of the disputed transaction; `null` when the sale has none.
        amount (float | None): The disputed amount, in cents.
        status (AddDisputeEvidenceResponse200Status): `open` while undecided; `closed` once decided.
        reason (None | str): The reason, as the acquirer sent it.
        reason_code (None | str): The card brand's reason code, as the acquirer sent it.
        reason_description (None | str): The reason code's description, as the acquirer sent it.
        reason_category (AddDisputeEvidenceResponse200ReasonCategory): The reason in our words: `fraud` (the cardholder
            did not make the purchase), `commercial` (the buyer is real and the sale went wrong: not received, not as
            described, canceled, duplicated) or `unknown`.
        outcome (AddDisputeEvidenceResponse200OutcomeType0 | None): How it ended: `won` (the charge stays approved) or
            `lost` (chargeback); `null` while open.
        opened_at (None | str): When the buyer opened the dispute.
        closed_at (None | str): When the dispute was closed.
        decided_at (None | str): When the outcome was recorded.
        deadline (AddDisputeEvidenceResponse200Deadline): The store's window to send documents.
        defensible (bool): Sending documents can still change the outcome.
        evidence (AddDisputeEvidenceResponse200Evidence): Which kinds of document were already attached (their presence,
            not their content).
        awaiting_documents (bool): Defensible and with no document attached yet.
        created_at (None | str):
        updated_at (None | str):
    """

    id: str
    transaction_id: None | str
    customer_id: None | str
    amount: float | None
    status: AddDisputeEvidenceResponse200Status
    reason: None | str
    reason_code: None | str
    reason_description: None | str
    reason_category: AddDisputeEvidenceResponse200ReasonCategory
    outcome: AddDisputeEvidenceResponse200OutcomeType0 | None
    opened_at: None | str
    closed_at: None | str
    decided_at: None | str
    deadline: AddDisputeEvidenceResponse200Deadline
    defensible: bool
    evidence: AddDisputeEvidenceResponse200Evidence
    awaiting_documents: bool
    created_at: None | str
    updated_at: None | str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        transaction_id: None | str
        transaction_id = self.transaction_id

        customer_id: None | str
        customer_id = self.customer_id

        amount: float | None
        amount = self.amount

        status = self.status.value

        reason: None | str
        reason = self.reason

        reason_code: None | str
        reason_code = self.reason_code

        reason_description: None | str
        reason_description = self.reason_description

        reason_category = self.reason_category.value

        outcome: None | str
        if isinstance(self.outcome, AddDisputeEvidenceResponse200OutcomeType0):
            outcome = self.outcome.value
        else:
            outcome = self.outcome

        opened_at: None | str
        opened_at = self.opened_at

        closed_at: None | str
        closed_at = self.closed_at

        decided_at: None | str
        decided_at = self.decided_at

        deadline = self.deadline.to_dict()

        defensible = self.defensible

        evidence = self.evidence.to_dict()

        awaiting_documents = self.awaiting_documents

        created_at: None | str
        created_at = self.created_at

        updated_at: None | str
        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "transactionId": transaction_id,
                "customerId": customer_id,
                "amount": amount,
                "status": status,
                "reason": reason,
                "reasonCode": reason_code,
                "reasonDescription": reason_description,
                "reasonCategory": reason_category,
                "outcome": outcome,
                "openedAt": opened_at,
                "closedAt": closed_at,
                "decidedAt": decided_at,
                "deadline": deadline,
                "defensible": defensible,
                "evidence": evidence,
                "awaitingDocuments": awaiting_documents,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.add_dispute_evidence_response_200_deadline import (
            AddDisputeEvidenceResponse200Deadline,
        )
        from ..models.add_dispute_evidence_response_200_evidence import (
            AddDisputeEvidenceResponse200Evidence,
        )

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_transaction_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        transaction_id = _parse_transaction_id(d.pop("transactionId"))

        def _parse_customer_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        customer_id = _parse_customer_id(d.pop("customerId"))

        def _parse_amount(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        amount = _parse_amount(d.pop("amount"))

        status = AddDisputeEvidenceResponse200Status(d.pop("status"))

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

        reason_category = AddDisputeEvidenceResponse200ReasonCategory(
            d.pop("reasonCategory")
        )

        def _parse_outcome(
            data: object,
        ) -> AddDisputeEvidenceResponse200OutcomeType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_0 = AddDisputeEvidenceResponse200OutcomeType0(data)

                return outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AddDisputeEvidenceResponse200OutcomeType0 | None, data)

        outcome = _parse_outcome(d.pop("outcome"))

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

        def _parse_decided_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        decided_at = _parse_decided_at(d.pop("decidedAt"))

        deadline = AddDisputeEvidenceResponse200Deadline.from_dict(d.pop("deadline"))

        defensible = d.pop("defensible")

        evidence = AddDisputeEvidenceResponse200Evidence.from_dict(d.pop("evidence"))

        awaiting_documents = d.pop("awaitingDocuments")

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        add_dispute_evidence_response_200 = cls(
            id=id,
            transaction_id=transaction_id,
            customer_id=customer_id,
            amount=amount,
            status=status,
            reason=reason,
            reason_code=reason_code,
            reason_description=reason_description,
            reason_category=reason_category,
            outcome=outcome,
            opened_at=opened_at,
            closed_at=closed_at,
            decided_at=decided_at,
            deadline=deadline,
            defensible=defensible,
            evidence=evidence,
            awaiting_documents=awaiting_documents,
            created_at=created_at,
            updated_at=updated_at,
        )

        return add_dispute_evidence_response_200
