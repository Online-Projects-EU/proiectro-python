from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.output_lead_team_rollup_row import OutputLeadTeamRollupRow


T = TypeVar("T", bound="OutputLeadTeamRollup")


@_attrs_define
class OutputLeadTeamRollup:
    """
    Attributes:
        rows (list[OutputLeadTeamRollupRow]):
        stale_days (int):
        conversion_window_days (int | Unset):  Default: 30.
        nurtured_waiting (int | Unset):  Default: 0.
        newly_held (int | Unset):  Default: 0.
    """

    rows: list[OutputLeadTeamRollupRow]
    stale_days: int
    conversion_window_days: int | Unset = 30
    nurtured_waiting: int | Unset = 0
    newly_held: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rows = []
        for rows_item_data in self.rows:
            rows_item = rows_item_data.to_dict()
            rows.append(rows_item)

        stale_days = self.stale_days

        conversion_window_days = self.conversion_window_days

        nurtured_waiting = self.nurtured_waiting

        newly_held = self.newly_held

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rows": rows,
                "stale_days": stale_days,
            }
        )
        if conversion_window_days is not UNSET:
            field_dict["conversion_window_days"] = conversion_window_days
        if nurtured_waiting is not UNSET:
            field_dict["nurtured_waiting"] = nurtured_waiting
        if newly_held is not UNSET:
            field_dict["newly_held"] = newly_held

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.output_lead_team_rollup_row import OutputLeadTeamRollupRow

        d = dict(src_dict)
        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = OutputLeadTeamRollupRow.from_dict(rows_item_data)

            rows.append(rows_item)

        stale_days = d.pop("stale_days")

        conversion_window_days = d.pop("conversion_window_days", UNSET)

        nurtured_waiting = d.pop("nurtured_waiting", UNSET)

        newly_held = d.pop("newly_held", UNSET)

        output_lead_team_rollup = cls(
            rows=rows,
            stale_days=stale_days,
            conversion_window_days=conversion_window_days,
            nurtured_waiting=nurtured_waiting,
            newly_held=newly_held,
        )

        output_lead_team_rollup.additional_properties = d
        return output_lead_team_rollup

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
