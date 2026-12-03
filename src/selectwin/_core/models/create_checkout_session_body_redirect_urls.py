from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_checkout_session_body_redirect_urls_additional_property_type_1 import (
    CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1,
)

T = TypeVar("T", bound="CreateCheckoutSessionBodyRedirectUrls")


@_attrs_define
class CreateCheckoutSessionBodyRedirectUrls:
    """Where the buyer is sent after the payment, by outcome (`paid`, `refused`, `pending`): `https://` URLs; empty or
    `null` = not set.

    """

    additional_properties: dict[
        str, CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1 | None | str
    ] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            if isinstance(
                prop, CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
            ):
                field_dict[prop_name] = prop.value
            else:
                field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        create_checkout_session_body_redirect_urls = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(
                data: object,
            ) -> (
                CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
                | None
                | str
            ):
                if data is None:
                    return data
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    additional_property_type_1 = (
                        CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1(
                            data
                        )
                    )

                    return additional_property_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                return cast(
                    CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
                    | None
                    | str,
                    data,
                )

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        create_checkout_session_body_redirect_urls.additional_properties = (
            additional_properties
        )
        return create_checkout_session_body_redirect_urls

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(
        self, key: str
    ) -> CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1 | None | str:
        return self.additional_properties[key]

    def __setitem__(
        self,
        key: str,
        value: CreateCheckoutSessionBodyRedirectUrlsAdditionalPropertyType1
        | None
        | str,
    ) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
