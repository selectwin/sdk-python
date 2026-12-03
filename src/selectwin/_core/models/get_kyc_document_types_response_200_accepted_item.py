from enum import Enum


class GetKycDocumentTypesResponse200AcceptedItem(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
