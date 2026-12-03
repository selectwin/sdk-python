from enum import Enum


class GetKycDocumentTypesResponse200RedeemedInviteType0DocumentType(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
