from enum import Enum


class ListCustomersResponse200DataItemDocumentType0TypeType0(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"
    PASSPORT = "passport"

    def __str__(self) -> str:
        return str(self.value)
