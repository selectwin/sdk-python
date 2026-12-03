from enum import Enum


class ListProductsResponse200DataItemVariantsItemFiscalType0Kind(str, Enum):
    GOODS = "goods"
    SERVICE = "service"

    def __str__(self) -> str:
        return str(self.value)
