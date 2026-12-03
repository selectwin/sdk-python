from enum import Enum


class UpdateProductPutResponse200FiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
