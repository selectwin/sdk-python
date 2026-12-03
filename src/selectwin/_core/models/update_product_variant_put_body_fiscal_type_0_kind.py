from enum import Enum


class UpdateProductVariantPutBodyFiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
