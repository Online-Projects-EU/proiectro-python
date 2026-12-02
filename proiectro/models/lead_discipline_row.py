from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeadDisciplineRow")


@_attrs_define
class LeadDisciplineRow:
    """The open leads of one person, or of one list, and how many of them wait for attention.

    Attributes:
        key (str):
        name (str):
        open_ (int | Unset):  Default: 0.
        overdue (int | Unset):  Default: 0.
        no_next_step (int | Unset):  Default: 0.
        stale (int | Unset):  Default: 0.
        unclaimed (int | Unset):  Default: 0.
    """

    key: str
    name: str
    open_: int | Unset = 0
    overdue: int | Unset = 0
    no_next_step: int | Unset = 0
    stale: int | Unset = 0
    unclaimed: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        open_ = self.open_

        overdue = self.overdue

        no_next_step = self.no_next_step

        stale = self.stale

        unclaimed = self.unclaimed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
            }
        )
        if open_ is not UNSET:
            field_dict["open"] = open_
        if overdue is not UNSET:
            field_dict["overdue"] = overdue
        if no_next_step is not UNSET:
            field_dict["no_next_step"] = no_next_step
        if stale is not UNSET:
            field_dict["stale"] = stale
        if unclaimed is not UNSET:
            field_dict["unclaimed"] = unclaimed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        open_ = d.pop("open", UNSET)

        overdue = d.pop("overdue", UNSET)

        no_next_step = d.pop("no_next_step", UNSET)

        stale = d.pop("stale", UNSET)

        unclaimed = d.pop("unclaimed", UNSET)

        lead_discipline_row = cls(
            key=key,
            name=name,
            open_=open_,
            overdue=overdue,
            no_next_step=no_next_step,
            stale=stale,
            unclaimed=unclaimed,
        )

        lead_discipline_row.additional_properties = d
        return lead_discipline_row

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
