from enum import Enum


class GetSubAccountOnboardingResponse200DocumentsDocumentTypeType0(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
