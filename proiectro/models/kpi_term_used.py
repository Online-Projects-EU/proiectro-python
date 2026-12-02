from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="KPITermUsed")


@_attrs_define
class KPITermUsed:
    """One number a figure was computed with, and whose number it is.

    Attributes:
        key (str):
        value (int):
        unit (str):
        source (str):
        statement (str):
    """

    key: str
    value: int
    unit: str
    source: str
    statement: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value

        unit = self.unit

        source = self.source

        statement = self.statement

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "value": value,
                "unit": unit,
                "source": source,
                "statement": statement,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        value = d.pop("value")

        unit = d.pop("unit")

        source = d.pop("source")

        statement = d.pop("statement")

        kpi_term_used = cls(
            key=key,
            value=value,
            unit=unit,
            source=source,
            statement=statement,
        )

        kpi_term_used.additional_properties = d
        return kpi_term_used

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
