from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.submit_transaction_dispute_response_200_links_additional_property import (
        SubmitTransactionDisputeResponse200LinksAdditionalProperty,
    )


T = TypeVar("T", bound="SubmitTransactionDisputeResponse200Links")


@_attrs_define
class SubmitTransactionDisputeResponse200Links:
    """Links to related operations, keyed by action (`self`, `create`, `update`, `delete`, `list`…)."""

    additional_properties: dict[
        str, SubmitTransactionDisputeResponse200LinksAdditionalProperty
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_transaction_dispute_response_200_links_additional_property import (
            SubmitTransactionDisputeResponse200LinksAdditionalProperty,
        )

        d = dict(src_dict)
        submit_transaction_dispute_response_200_links = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = (
                SubmitTransactionDisputeResponse200LinksAdditionalProperty.from_dict(
                    prop_dict
                )
            )

            additional_properties[prop_name] = additional_property

        submit_transaction_dispute_response_200_links.additional_properties = (
            additional_properties
        )
        return submit_transaction_dispute_response_200_links

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> SubmitTransactionDisputeResponse200LinksAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: SubmitTransactionDisputeResponse200LinksAdditionalProperty,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
