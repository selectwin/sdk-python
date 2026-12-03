from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.test_checkout_payment_link_response_201_resource import (
    TestCheckoutPaymentLinkResponse201Resource,
)

if TYPE_CHECKING:
    from ..models.test_checkout_payment_link_response_201_items_item import (
        TestCheckoutPaymentLinkResponse201ItemsItem,
    )
    from ..models.test_checkout_payment_link_response_201_link import (
        TestCheckoutPaymentLinkResponse201Link,
    )
    from ..models.test_checkout_payment_link_response_201_warnings_item import (
        TestCheckoutPaymentLinkResponse201WarningsItem,
    )


T = TypeVar("T", bound="TestCheckoutPaymentLinkResponse201")


@_attrs_define
class TestCheckoutPaymentLinkResponse201:
    """
    Attributes:
        resource (TestCheckoutPaymentLinkResponse201Resource): Always `checkout-paymentLinkTest`.
        live_link_id (str): The production link this test link mirrors.
        created (bool): `true` on the first test of this link; `false` when the test link already existed and was
            refreshed (same URL).
        link (TestCheckoutPaymentLinkResponse201Link): The sandbox test link.
        items (list[TestCheckoutPaymentLinkResponse201ItemsItem]): The lines of the test link.
        warnings (list[TestCheckoutPaymentLinkResponse201WarningsItem]): What did not carry over from production to the
            test link.
    """

    resource: TestCheckoutPaymentLinkResponse201Resource
    live_link_id: str
    created: bool
    link: TestCheckoutPaymentLinkResponse201Link
    items: list[TestCheckoutPaymentLinkResponse201ItemsItem]
    warnings: list[TestCheckoutPaymentLinkResponse201WarningsItem]

    def to_dict(self) -> dict[str, Any]:
        resource = self.resource.value

        live_link_id = self.live_link_id

        created = self.created

        link = self.link.to_dict()

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resource": resource,
                "liveLinkId": live_link_id,
                "created": created,
                "link": link,
                "items": items,
                "warnings": warnings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.test_checkout_payment_link_response_201_items_item import (
            TestCheckoutPaymentLinkResponse201ItemsItem,
        )
        from ..models.test_checkout_payment_link_response_201_link import (
            TestCheckoutPaymentLinkResponse201Link,
        )
        from ..models.test_checkout_payment_link_response_201_warnings_item import (
            TestCheckoutPaymentLinkResponse201WarningsItem,
        )

        d = dict(src_dict)
        resource = TestCheckoutPaymentLinkResponse201Resource(d.pop("resource"))

        live_link_id = d.pop("liveLinkId")

        created = d.pop("created")

        link = TestCheckoutPaymentLinkResponse201Link.from_dict(d.pop("link"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = TestCheckoutPaymentLinkResponse201ItemsItem.from_dict(
                items_item_data
            )

            items.append(items_item)

        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in _warnings:
            warnings_item = TestCheckoutPaymentLinkResponse201WarningsItem.from_dict(
                warnings_item_data
            )

            warnings.append(warnings_item)

        test_checkout_payment_link_response_201 = cls(
            resource=resource,
            live_link_id=live_link_id,
            created=created,
            link=link,
            items=items,
            warnings=warnings,
        )

        return test_checkout_payment_link_response_201
