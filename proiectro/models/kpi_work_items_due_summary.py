from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KPIWorkItemsDueSummary")


@_attrs_define
class KPIWorkItemsDueSummary:
    """
    Attributes:
        description (str | Unset):  Default: ''.
        count (str | Unset):  Default: '0'.
        overdue_count (str | Unset):  Default: '0'.
        due_days (str | Unset):  Default: '0'.
    """

    description: str | Unset = ""
    count: str | Unset = "0"
    overdue_count: str | Unset = "0"
    due_days: str | Unset = "0"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        count = self.count

        overdue_count = self.overdue_count

        due_days = self.due_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if count is not UNSET:
            field_dict["count"] = count
        if overdue_count is not UNSET:
            field_dict["overdueCount"] = overdue_count
        if due_days is not UNSET:
            field_dict["dueDays"] = due_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        count = d.pop("count", UNSET)

        overdue_count = d.pop("overdueCount", UNSET)

        due_days = d.pop("dueDays", UNSET)

        kpi_work_items_due_summary = cls(
            description=description,
            count=count,
            overdue_count=overdue_count,
            due_days=due_days,
        )

        kpi_work_items_due_summary.additional_properties = d
        return kpi_work_items_due_summary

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
