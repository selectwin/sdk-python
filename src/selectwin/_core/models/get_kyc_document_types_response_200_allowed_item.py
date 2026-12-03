from enum import Enum


class GetKycDocumentTypesResponse200AllowedItem(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
