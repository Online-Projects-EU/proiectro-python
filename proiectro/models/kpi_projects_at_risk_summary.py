from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KPIProjectsAtRiskSummary")


@_attrs_define
class KPIProjectsAtRiskSummary:
    """
    Attributes:
        description (str | Unset):  Default: ''.
        count (str | Unset):  Default: '0'.
        deadline_days (str | Unset):  Default: '0'.
        completion_pct (str | Unset):  Default: '0'.
    """

    description: str | Unset = ""
    count: str | Unset = "0"
    deadline_days: str | Unset = "0"
    completion_pct: str | Unset = "0"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        count = self.count

        deadline_days = self.deadline_days

        completion_pct = self.completion_pct

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if count is not UNSET:
            field_dict["count"] = count
        if deadline_days is not UNSET:
            field_dict["deadlineDays"] = deadline_days
        if completion_pct is not UNSET:
            field_dict["completionPct"] = completion_pct

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        count = d.pop("count", UNSET)

        deadline_days = d.pop("deadlineDays", UNSET)

        completion_pct = d.pop("completionPct", UNSET)

        kpi_projects_at_risk_summary = cls(
            description=description,
            count=count,
            deadline_days=deadline_days,
            completion_pct=completion_pct,
        )

        kpi_projects_at_risk_summary.additional_properties = d
        return kpi_projects_at_risk_summary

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
