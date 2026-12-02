from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lead_person_time import LeadPersonTime


T = TypeVar("T", bound="LeadPersonSpeed")


@_attrs_define
class LeadPersonSpeed:
    """How fast the leads one person holds moved in the period.

    Attributes:
        first_touch (LeadPersonTime): How long something took for one person: the cases counted, the middle case and the
            one nine
            in ten did not exceed, with the period before beside. A time is empty while there is no case.
        claimed_not_touched (int | Unset):  Default: 0.
        in_status (list[LeadPersonTime] | Unset):
        without_claim_time (int | Unset):  Default: 0.
    """

    first_touch: LeadPersonTime
    claimed_not_touched: int | Unset = 0
    in_status: list[LeadPersonTime] | Unset = UNSET
    without_claim_time: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        first_touch = self.first_touch.to_dict()

        claimed_not_touched = self.claimed_not_touched

        in_status: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.in_status, Unset):
            in_status = []
            for in_status_item_data in self.in_status:
                in_status_item = in_status_item_data.to_dict()
                in_status.append(in_status_item)

        without_claim_time = self.without_claim_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "first_touch": first_touch,
            }
        )
        if claimed_not_touched is not UNSET:
            field_dict["claimed_not_touched"] = claimed_not_touched
        if in_status is not UNSET:
            field_dict["in_status"] = in_status
        if without_claim_time is not UNSET:
            field_dict["without_claim_time"] = without_claim_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_person_time import LeadPersonTime

        d = dict(src_dict)
        first_touch = LeadPersonTime.from_dict(d.pop("first_touch"))

        claimed_not_touched = d.pop("claimed_not_touched", UNSET)

        _in_status = d.pop("in_status", UNSET)
        in_status: list[LeadPersonTime] | Unset = UNSET
        if _in_status is not UNSET:
            in_status = []
            for in_status_item_data in _in_status:
                in_status_item = LeadPersonTime.from_dict(in_status_item_data)

                in_status.append(in_status_item)

        without_claim_time = d.pop("without_claim_time", UNSET)

        lead_person_speed = cls(
            first_touch=first_touch,
            claimed_not_touched=claimed_not_touched,
            in_status=in_status,
            without_claim_time=without_claim_time,
        )

        lead_person_speed.additional_properties = d
        return lead_person_speed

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
