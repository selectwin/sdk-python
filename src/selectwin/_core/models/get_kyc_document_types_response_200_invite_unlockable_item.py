from enum import Enum


class GetKycDocumentTypesResponse200InviteUnlockableItem(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
