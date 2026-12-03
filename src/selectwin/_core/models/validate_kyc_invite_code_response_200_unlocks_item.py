from enum import Enum


class ValidateKycInviteCodeResponse200UnlocksItem(str, Enum):
    CNPJ = "cnpj"
    CPF = "cpf"

    def __str__(self) -> str:
        return str(self.value)
