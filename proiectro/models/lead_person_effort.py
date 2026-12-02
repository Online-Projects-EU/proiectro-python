from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lead_effort_week import LeadEffortWeek
    from ..models.lead_touch_kind_count import LeadTouchKindCount


T = TypeVar("T", bound="LeadPersonEffort")


@_attrs_define
class LeadPersonEffort:
    """The touches one person logged on leads in the period, beside the period before.

    Attributes:
        touches (int | Unset):  Default: 0.
        leads_touched (int | Unset):  Default: 0.
        previous_touches (int | Unset):  Default: 0.
        previous_leads_touched (int | Unset):  Default: 0.
        kinds (list[LeadTouchKindCount] | Unset):
        weeks (list[LeadEffortWeek] | Unset):
        per_week (list[int] | Unset):
        leads_held_by_others (int | Unset):  Default: 0.
    """

    touches: int | Unset = 0
    leads_touched: int | Unset = 0
    previous_touches: int | Unset = 0
    previous_leads_touched: int | Unset = 0
    kinds: list[LeadTouchKindCount] | Unset = UNSET
    weeks: list[LeadEffortWeek] | Unset = UNSET
    per_week: list[int] | Unset = UNSET
    leads_held_by_others: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        touches = self.touches

        leads_touched = self.leads_touched

        previous_touches = self.previous_touches

        previous_leads_touched = self.previous_leads_touched

        kinds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.kinds, Unset):
            kinds = []
            for kinds_item_data in self.kinds:
                kinds_item = kinds_item_data.to_dict()
                kinds.append(kinds_item)

        weeks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.weeks, Unset):
            weeks = []
            for weeks_item_data in self.weeks:
                weeks_item = weeks_item_data.to_dict()
                weeks.append(weeks_item)

        per_week: list[int] | Unset = UNSET
        if not isinstance(self.per_week, Unset):
            per_week = self.per_week

        leads_held_by_others = self.leads_held_by_others

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if touches is not UNSET:
            field_dict["touches"] = touches
        if leads_touched is not UNSET:
            field_dict["leads_touched"] = leads_touched
        if previous_touches is not UNSET:
            field_dict["previous_touches"] = previous_touches
        if previous_leads_touched is not UNSET:
            field_dict["previous_leads_touched"] = previous_leads_touched
        if kinds is not UNSET:
            field_dict["kinds"] = kinds
        if weeks is not UNSET:
            field_dict["weeks"] = weeks
        if per_week is not UNSET:
            field_dict["per_week"] = per_week
        if leads_held_by_others is not UNSET:
            field_dict["leads_held_by_others"] = leads_held_by_others

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_effort_week import LeadEffortWeek
        from ..models.lead_touch_kind_count import LeadTouchKindCount

        d = dict(src_dict)
        touches = d.pop("touches", UNSET)

        leads_touched = d.pop("leads_touched", UNSET)

        previous_touches = d.pop("previous_touches", UNSET)

        previous_leads_touched = d.pop("previous_leads_touched", UNSET)

        _kinds = d.pop("kinds", UNSET)
        kinds: list[LeadTouchKindCount] | Unset = UNSET
        if _kinds is not UNSET:
            kinds = []
            for kinds_item_data in _kinds:
                kinds_item = LeadTouchKindCount.from_dict(kinds_item_data)

                kinds.append(kinds_item)

        _weeks = d.pop("weeks", UNSET)
        weeks: list[LeadEffortWeek] | Unset = UNSET
        if _weeks is not UNSET:
            weeks = []
            for weeks_item_data in _weeks:
                weeks_item = LeadEffortWeek.from_dict(weeks_item_data)

                weeks.append(weeks_item)

        per_week = cast(list[int], d.pop("per_week", UNSET))

        leads_held_by_others = d.pop("leads_held_by_others", UNSET)

        lead_person_effort = cls(
            touches=touches,
            leads_touched=leads_touched,
            previous_touches=previous_touches,
            previous_leads_touched=previous_leads_touched,
            kinds=kinds,
            weeks=weeks,
            per_week=per_week,
            leads_held_by_others=leads_held_by_others,
        )

        lead_person_effort.additional_properties = d
        return lead_person_effort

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
