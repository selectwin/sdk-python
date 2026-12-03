from enum import Enum


class GetCustomerResponse200DocumentType0TypeType0(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"
    PASSPORT = "passport"

    def __str__(self) -> str:
        return str(self.value)
