from enum import Enum


class SubmitTransactionDisputeResponse200PaymentRefusedType0Type(str, Enum):
    CARDERROR = "cardError"
    INVALIDREQUESTERROR = "invalidRequestError"
    PROCESSINGERROR = "processingError"

    def __str__(self) -> str:
        return str(self.value)
