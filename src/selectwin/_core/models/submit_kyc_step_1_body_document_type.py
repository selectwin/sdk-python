from enum import Enum


class SubmitKycStep1BodyDocumentType(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
