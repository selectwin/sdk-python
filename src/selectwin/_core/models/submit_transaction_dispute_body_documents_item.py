from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.submit_transaction_dispute_body_documents_item_type import (
    SubmitTransactionDisputeBodyDocumentsItemType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.submit_transaction_dispute_body_documents_item_authentication import (
        SubmitTransactionDisputeBodyDocumentsItemAuthentication,
    )


T = TypeVar("T", bound="SubmitTransactionDisputeBodyDocumentsItem")


@_attrs_define
class SubmitTransactionDisputeBodyDocumentsItem:
    """
    Attributes:
        type_ (SubmitTransactionDisputeBodyDocumentsItemType): What the evidence is: `deliveryProof`, `shipmentProof`,
            `deliveryReceipt`, `fiscalDocument` or `communicationProof`.
        asset_url (str | Unset): Public URL of the document — or send `assetId` instead.
        asset_id (str | Unset): A file you uploaded (`POST /v1/assets/uploads`, then confirm) — or send `assetUrl`
            instead.
        description (str | Unset): What the document shows.
        shipping_date (str | Unset): Shipment date (shipment proof only).
        tracking_code (str | Unset): Tracking code (shipment proof only).
        carrier (str | Unset): Carrier (shipment proof only).
        authentication (SubmitTransactionDisputeBodyDocumentsItemAuthentication | Unset): Credentials needed to open the
            document URL, when it is protected.
    """

    type_: SubmitTransactionDisputeBodyDocumentsItemType
    asset_url: str | Unset = UNSET
    asset_id: str | Unset = UNSET
    description: str | Unset = UNSET
    shipping_date: str | Unset = UNSET
    tracking_code: str | Unset = UNSET
    carrier: str | Unset = UNSET
    authentication: SubmitTransactionDisputeBodyDocumentsItemAuthentication | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        asset_url = self.asset_url

        asset_id = self.asset_id

        description = self.description

        shipping_date = self.shipping_date

        tracking_code = self.tracking_code

        carrier = self.carrier

        authentication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.authentication, Unset):
            authentication = self.authentication.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if asset_url is not UNSET:
            field_dict["assetUrl"] = asset_url
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if description is not UNSET:
            field_dict["description"] = description
        if shipping_date is not UNSET:
            field_dict["shippingDate"] = shipping_date
        if tracking_code is not UNSET:
            field_dict["trackingCode"] = tracking_code
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if authentication is not UNSET:
            field_dict["authentication"] = authentication

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.submit_transaction_dispute_body_documents_item_authentication import (
            SubmitTransactionDisputeBodyDocumentsItemAuthentication,
        )

        d = dict(src_dict)
        type_ = SubmitTransactionDisputeBodyDocumentsItemType(d.pop("type"))

        asset_url = d.pop("assetUrl", UNSET)

        asset_id = d.pop("assetId", UNSET)

        description = d.pop("description", UNSET)

        shipping_date = d.pop("shippingDate", UNSET)

        tracking_code = d.pop("trackingCode", UNSET)

        carrier = d.pop("carrier", UNSET)

        _authentication = d.pop("authentication", UNSET)
        authentication: SubmitTransactionDisputeBodyDocumentsItemAuthentication | Unset
        if isinstance(_authentication, Unset):
            authentication = UNSET
        else:
            authentication = (
                SubmitTransactionDisputeBodyDocumentsItemAuthentication.from_dict(
                    _authentication
                )
            )

        submit_transaction_dispute_body_documents_item = cls(
            type_=type_,
            asset_url=asset_url,
            asset_id=asset_id,
            description=description,
            shipping_date=shipping_date,
            tracking_code=tracking_code,
            carrier=carrier,
            authentication=authentication,
        )

        submit_transaction_dispute_body_documents_item.additional_properties = d
        return submit_transaction_dispute_body_documents_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
