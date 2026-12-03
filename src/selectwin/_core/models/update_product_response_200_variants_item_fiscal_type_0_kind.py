from enum import Enum


class UpdateProductResponse200VariantsItemFiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
