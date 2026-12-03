from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_checkout_session_body_redirect_urls_additional_property_type_1 import (
    UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
)

T = TypeVar("T", bound="UpdateCheckoutSessionBodyRedirectUrls")


@_attrs_define
class UpdateCheckoutSessionBodyRedirectUrls:
    """Where the buyer is sent after the payment, by outcome (`paid`, `refused`, `pending`): `https://` URLs; empty or
    `null` = not set.

    """

    additional_properties: dict[
        str, None | str | UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(
                prop, UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
            ):
                field_dict[prop_name] = prop.value
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        update_checkout_session_body_redirect_urls = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> (
                None
                | str
                | UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
            ):
                if data is None:
                    return data
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    additional_property_type_1 = (
                        UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1(
                            data
                        )
                    )

                    return additional_property_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(
                    None
                    | str
                    | UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
                    data,
                )

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        update_checkout_session_body_redirect_urls.additional_properties = (
            additional_properties
        )
        return update_checkout_session_body_redirect_urls

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> None | str | UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: None
        | str
        | UpdateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
