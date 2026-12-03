from enum import Enum


class CreateTransactionResponse201PaymentRefusedType0Category(str, Enum):
    BUSINESSRULE = "businessRule"
    PAYMENT = "payment"
    PROCESSING = "processing"
    VALIDATION = "validation"

    def __str__(self) -> str:
        return str(self.value)
