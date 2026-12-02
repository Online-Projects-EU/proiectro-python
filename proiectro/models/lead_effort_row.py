from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeadEffortRow")


@_attrs_define
class LeadEffortRow:
    """The touches one person logged on leads in the period.

    Attributes:
        key (str):
        name (str):
        touches (int | Unset):  Default: 0.
        by_kind (list[int] | Unset):
        leads_touched (int | Unset):  Default: 0.
    """

    key: str
    name: str
    touches: int | Unset = 0
    by_kind: list[int] | Unset = UNSET
    leads_touched: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        touches = self.touches

        by_kind: list[int] | Unset = UNSET
        if not isinstance(self.by_kind, Unset):
            by_kind = self.by_kind

        leads_touched = self.leads_touched

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
            }
        )
        if touches is not UNSET:
            field_dict["touches"] = touches
        if by_kind is not UNSET:
            field_dict["by_kind"] = by_kind
        if leads_touched is not UNSET:
            field_dict["leads_touched"] = leads_touched

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        touches = d.pop("touches", UNSET)

        by_kind = cast(list[int], d.pop("by_kind", UNSET))

        leads_touched = d.pop("leads_touched", UNSET)

        lead_effort_row = cls(
            key=key,
            name=name,
            touches=touches,
            by_kind=by_kind,
            leads_touched=leads_touched,
        )

        lead_effort_row.additional_properties = d
        return lead_effort_row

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
