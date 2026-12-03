from enum import Enum


class ListAllVariantsResponse200ItemFiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
