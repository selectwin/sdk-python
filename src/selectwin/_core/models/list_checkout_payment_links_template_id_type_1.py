from enum import Enum


class ListCheckoutPaymentLinksTemplateIdType1(str, Enum):
    DEFAULT = "default"

    def __str__(self) -> str:
        return str(self.value)
