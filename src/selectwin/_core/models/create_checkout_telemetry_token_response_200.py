from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_checkout_telemetry_token_response_200_object import (
    CreateCheckoutTelemetryTokenResponse200Object,
)

T = TypeVar("T", bound="CreateCheckoutTelemetryTokenResponse200")


@_attrs_define
class CreateCheckoutTelemetryTokenResponse200:
    """
    Attributes:
        object_ (CreateCheckoutTelemetryTokenResponse200Object): Always `checkout.session.telemetryToken`.
        id (str): Public identifier (sess_/ckts_/ses_…)
        token (str): The capability token that binds the signals to this session.
        expires_at (str): When the token expires (ISO 8601): stop sending signals after it.
        endpoint (str): Where to `POST` the signals.
        interval_ms (int): Suggested interval between signals, in milliseconds.
        company_id (int): The `companyId` the signal envelope requires (the same the token carries).
    """

    object_: CreateCheckoutTelemetryTokenResponse200Object
    id: str
    token: str
    expires_at: str
    endpoint: str
    interval_ms: int
    company_id: int

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        token = self.token

        expires_at = self.expires_at

        endpoint = self.endpoint

        interval_ms = self.interval_ms

        company_id = self.company_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "token": token,
                "expiresAt": expires_at,
                "endpoint": endpoint,
                "intervalMs": interval_ms,
                "companyId": company_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = CreateCheckoutTelemetryTokenResponse200Object(d.pop("object"))

        id = d.pop("id")

        token = d.pop("token")

        expires_at = d.pop("expiresAt")

        endpoint = d.pop("endpoint")

        interval_ms = d.pop("intervalMs")

        company_id = d.pop("companyId")

        create_checkout_telemetry_token_response_200 = cls(
            object_=object_,
            id=id,
            token=token,
            expires_at=expires_at,
            endpoint=endpoint,
            interval_ms=interval_ms,
            company_id=company_id,
        )

        return create_checkout_telemetry_token_response_200
