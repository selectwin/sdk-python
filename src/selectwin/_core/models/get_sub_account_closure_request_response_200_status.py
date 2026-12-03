from enum import Enum


class GetSubAccountClosureRequestResponse200Status(str, Enum):
    BLOCKED = "blocked"
    CANCELED = "canceled"
    COMPLETED = "completed"
    FAILED = "failed"
    REJECTED = "rejected"
    REQUESTED = "requested"
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)
