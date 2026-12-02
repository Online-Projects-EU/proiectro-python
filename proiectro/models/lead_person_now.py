from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeadPersonNow")


@_attrs_define
class LeadPersonNow:
    """The open leads one person holds, and how many of them wait for attention.

    Attributes:
        open_ (int | Unset):  Default: 0.
        overdue (int | Unset):  Default: 0.
        no_next_step (int | Unset):  Default: 0.
        stale (int | Unset):  Default: 0.
        nurtured_waiting (int | Unset):  Default: 0.
        newly_held (int | Unset):  Default: 0.
    """

    open_: int | Unset = 0
    overdue: int | Unset = 0
    no_next_step: int | Unset = 0
    stale: int | Unset = 0
    nurtured_waiting: int | Unset = 0
    newly_held: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        open_ = self.open_

        overdue = self.overdue

        no_next_step = self.no_next_step

        stale = self.stale

        nurtured_waiting = self.nurtured_waiting

        newly_held = self.newly_held

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if open_ is not UNSET:
            field_dict["open"] = open_
        if overdue is not UNSET:
            field_dict["overdue"] = overdue
        if no_next_step is not UNSET:
            field_dict["no_next_step"] = no_next_step
        if stale is not UNSET:
            field_dict["stale"] = stale
        if nurtured_waiting is not UNSET:
            field_dict["nurtured_waiting"] = nurtured_waiting
        if newly_held is not UNSET:
            field_dict["newly_held"] = newly_held

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        open_ = d.pop("open", UNSET)

        overdue = d.pop("overdue", UNSET)

        no_next_step = d.pop("no_next_step", UNSET)

        stale = d.pop("stale", UNSET)

        nurtured_waiting = d.pop("nurtured_waiting", UNSET)

        newly_held = d.pop("newly_held", UNSET)

        lead_person_now = cls(
            open_=open_,
            overdue=overdue,
            no_next_step=no_next_step,
            stale=stale,
            nurtured_waiting=nurtured_waiting,
            newly_held=newly_held,
        )

        lead_person_now.additional_properties = d
        return lead_person_now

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
