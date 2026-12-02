from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="KPIStaleProposalsSummary")


@_attrs_define
class KPIStaleProposalsSummary:
    """
    Attributes:
        description (str | Unset):  Default: ''.
        count (str | Unset):  Default: '0'.
        oldest_days_without_activity (str | Unset):  Default: '0'.
        stale_days (str | Unset):  Default: '0'.
        status (str | Unset):  Default: 'clear'.
    """

    description: str | Unset = ""
    count: str | Unset = "0"
    oldest_days_without_activity: str | Unset = "0"
    stale_days: str | Unset = "0"
    status: str | Unset = "clear"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        count = self.count

        oldest_days_without_activity = self.oldest_days_without_activity

        stale_days = self.stale_days

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if count is not UNSET:
            field_dict["count"] = count
        if oldest_days_without_activity is not UNSET:
            field_dict["oldestDaysWithoutActivity"] = oldest_days_without_activity
        if stale_days is not UNSET:
            field_dict["staleDays"] = stale_days
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        count = d.pop("count", UNSET)

        oldest_days_without_activity = d.pop("oldestDaysWithoutActivity", UNSET)

        stale_days = d.pop("staleDays", UNSET)

        status = d.pop("status", UNSET)

        kpi_stale_proposals_summary = cls(
            description=description,
            count=count,
            oldest_days_without_activity=oldest_days_without_activity,
            stale_days=stale_days,
            status=status,
        )

        kpi_stale_proposals_summary.additional_properties = d
        return kpi_stale_proposals_summary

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
