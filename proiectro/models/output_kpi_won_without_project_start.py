from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.kpi_term_used import KPITermUsed
    from ..models.kpi_won_without_project_start_summary import (
        KPIWonWithoutProjectStartSummary,
    )
    from ..models.output_kpi_won_without_project_start_items_item import (
        OutputKPIWonWithoutProjectStartItemsItem,
    )


T = TypeVar("T", bound="OutputKPIWonWithoutProjectStart")


@_attrs_define
class OutputKPIWonWithoutProjectStart:
    """
    Attributes:
        summary (KPIWonWithoutProjectStartSummary):
        items (list[OutputKPIWonWithoutProjectStartItemsItem] | Unset):
        terms (list[KPITermUsed] | Unset):
    """

    summary: KPIWonWithoutProjectStartSummary
    items: list[OutputKPIWonWithoutProjectStartItemsItem] | Unset = UNSET
    terms: list[KPITermUsed] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        summary = self.summary.to_dict()

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        terms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = []
            for terms_item_data in self.terms:
                terms_item = terms_item_data.to_dict()
                terms.append(terms_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "summary": summary,
            }
        )
        if items is not UNSET:
            field_dict["items"] = items
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kpi_term_used import KPITermUsed
        from ..models.kpi_won_without_project_start_summary import (
            KPIWonWithoutProjectStartSummary,
        )
        from ..models.output_kpi_won_without_project_start_items_item import (
            OutputKPIWonWithoutProjectStartItemsItem,
        )

        d = dict(src_dict)
        summary = KPIWonWithoutProjectStartSummary.from_dict(d.pop("summary"))

        _items = d.pop("items", UNSET)
        items: list[OutputKPIWonWithoutProjectStartItemsItem] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = OutputKPIWonWithoutProjectStartItemsItem.from_dict(
                    items_item_data
                )

                items.append(items_item)

        _terms = d.pop("terms", UNSET)
        terms: list[KPITermUsed] | Unset = UNSET
        if _terms is not UNSET:
            terms = []
            for terms_item_data in _terms:
                terms_item = KPITermUsed.from_dict(terms_item_data)

                terms.append(terms_item)

        output_kpi_won_without_project_start = cls(
            summary=summary,
            items=items,
            terms=terms,
        )

        output_kpi_won_without_project_start.additional_properties = d
        return output_kpi_won_without_project_start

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
