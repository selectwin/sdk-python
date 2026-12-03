from enum import Enum


class SubmitTransactionDisputeResponse200PaymentGroupType0Method(str, Enum):
    CREDITPIX = "creditpix"
    DUALCREDIT = "dualcredit"

    def __str__(self) -> str:
        return str(self.value)
