from enum import Enum


class GetTokenizationConfigResponse200TokenizationMethod(str, Enum):
    POST = "POST"

    def __str__(self) -> str:
        return str(self.value)
