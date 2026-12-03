from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubmitTransactionDisputeResponse200UtmType0")


@_attrs_define
class SubmitTransactionDisputeResponse200UtmType0:
    """
    Attributes:
        source (str | Unset): `utm_source`.
        medium (str | Unset): `utm_medium`.
        campaign (str | Unset): `utm_campaign`.
        content (str | Unset): `utm_content`.
        term (str | Unset): `utm_term`.
    """

    source: str | Unset = UNSET
    medium: str | Unset = UNSET
    campaign: str | Unset = UNSET
    content: str | Unset = UNSET
    term: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        medium = self.medium

        campaign = self.campaign

        content = self.content

        term = self.term

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if medium is not UNSET:
            field_dict["medium"] = medium
        if campaign is not UNSET:
            field_dict["campaign"] = campaign
        if content is not UNSET:
            field_dict["content"] = content
        if term is not UNSET:
            field_dict["term"] = term

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source", UNSET)

        medium = d.pop("medium", UNSET)

        campaign = d.pop("campaign", UNSET)

        content = d.pop("content", UNSET)

        term = d.pop("term", UNSET)

        submit_transaction_dispute_response_200_utm_type_0 = cls(
            source=source,
            medium=medium,
            campaign=campaign,
            content=content,
            term=term,
        )

        return submit_transaction_dispute_response_200_utm_type_0
