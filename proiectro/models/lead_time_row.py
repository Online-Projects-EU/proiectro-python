from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LeadTimeRow")


@_attrs_define
class LeadTimeRow:
    """How long something took, read off the cases counted: the middle case, and the one that nine
    in ten did not exceed. Both are empty while there is no case.

        Attributes:
            key (str):
            name (str):
            cases (int | Unset):  Default: 0.
            middle (int | None | Unset):
            usual (int | None | Unset):
    """

    key: str
    name: str
    cases: int | Unset = 0
    middle: int | None | Unset = UNSET
    usual: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        cases = self.cases

        middle: int | None | Unset
        if isinstance(self.middle, Unset):
            middle = UNSET
        else:
            middle = self.middle

        usual: int | None | Unset
        if isinstance(self.usual, Unset):
            usual = UNSET
        else:
            usual = self.usual

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
            }
        )
        if cases is not UNSET:
            field_dict["cases"] = cases
        if middle is not UNSET:
            field_dict["middle"] = middle
        if usual is not UNSET:
            field_dict["usual"] = usual

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        cases = d.pop("cases", UNSET)

        def _parse_middle(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        middle = _parse_middle(d.pop("middle", UNSET))

        def _parse_usual(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        usual = _parse_usual(d.pop("usual", UNSET))

        lead_time_row = cls(
            key=key,
            name=name,
            cases=cases,
            middle=middle,
            usual=usual,
        )

        lead_time_row.additional_properties = d
        return lead_time_row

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
