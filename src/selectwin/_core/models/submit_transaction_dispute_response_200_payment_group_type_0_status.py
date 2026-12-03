from enum import Enum


class SubmitTransactionDisputeResponse200PaymentGroupType0Status(str, Enum):
    AUTHORIZING = "authorizing"
    AWAITING_PIX = "awaiting_pix"
    AWAITING_RETRY = "awaiting_retry"
    CANCELED = "canceled"
    CAPTURING = "capturing"
    COMPENSATING = "compensating"
    FAILED = "failed"
    NEEDS_REVIEW = "needs_review"
    PAID = "paid"

    def __str__(self) -> str:
        return str(self.value)
