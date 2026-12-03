from enum import Enum


class CreateProductBodyFiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
