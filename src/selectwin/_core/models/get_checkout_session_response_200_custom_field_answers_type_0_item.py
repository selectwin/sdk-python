from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetCheckoutSessionResponse200CustomFieldAnswersType0Item")


@_attrs_define
class GetCheckoutSessionResponse200CustomFieldAnswersType0Item:
    """An answer of the buyer to an extra field, next to its question.

    Attributes:
        id (str): Id of the extra field the answer belongs to.
        label (None | str): The current label of that field; `null` when the field no longer exists.
        value (Any): The answer of the buyer, as stored.
    """

    id: str
    label: None | str
    value: Any

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label: None | str
        label = self.label

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "label": label,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        value = d.pop("value")

        get_checkout_session_response_200_custom_field_answers_type_0_item = cls(
            id=id,
            label=label,
            value=value,
        )

        return get_checkout_session_response_200_custom_field_answers_type_0_item
