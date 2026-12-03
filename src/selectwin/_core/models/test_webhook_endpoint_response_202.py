from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TestWebhookEndpointResponse202")


@_attrs_define
class TestWebhookEndpointResponse202:
    """
    Attributes:
        accepted (bool): Always `true`: the request was accepted; the delivery happens in the background.
        id (str): Public id of the event or delivery that will be sent.
    """

    accepted: bool
    id: str

    def to_dict(self) -> dict[str, Any]:
        accepted = self.accepted

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accepted": accepted,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepted = d.pop("accepted")

        id = d.pop("id")

        test_webhook_endpoint_response_202 = cls(
            accepted=accepted,
            id=id,
        )

        return test_webhook_endpoint_response_202
