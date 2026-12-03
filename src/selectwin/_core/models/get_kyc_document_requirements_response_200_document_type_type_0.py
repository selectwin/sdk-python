from enum import Enum


class GetKycDocumentRequirementsResponse200DocumentTypeType0(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
