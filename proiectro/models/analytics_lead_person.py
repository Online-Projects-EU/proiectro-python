from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.compare_option import CompareOption
    from ..models.horizon_option import HorizonOption
    from ..models.kpi_term_used import KPITermUsed
    from ..models.lead_person_effort import LeadPersonEffort
    from ..models.lead_person_now import LeadPersonNow
    from ..models.lead_person_speed import LeadPersonSpeed
    from ..models.lead_person_yield import LeadPersonYield
    from ..models.lead_touch_kind import LeadTouchKind


T = TypeVar("T", bound="AnalyticsLeadPerson")


@_attrs_define
class AnalyticsLeadPerson:
    """One person's lead figures: what waits for attention now among the open leads they hold; the
    touches they logged in the period; how fast the leads they hold moved; and what those leads
    produced. Each figure of the period has the period before beside it.

    A touch counts for the person who logged it, wherever the lead is now. Speed and what was
    produced are those of the leads the person holds now. Nothing here is about anyone else: there
    is no workspace figure and no rank.

        Attributes:
            member_id (str):
            member_name (str):
            now (LeadPersonNow): The open leads one person holds, and how many of them wait for attention.
            effort (LeadPersonEffort): The touches one person logged on leads in the period, beside the period before.
            speed (LeadPersonSpeed): How fast the leads one person holds moved in the period.
            produced (LeadPersonYield): What the leads one person holds produced, among those first contacted in a period.
            produced_before (LeadPersonYield): What the leads one person holds produced, among those first contacted in a
                period.
            previous_start (datetime.date):
            previous_end (datetime.date):
            period (str | Unset):  Default: 'YTD'.
            temporal_type (str | Unset):  Default: 'snapshot'.
            generated_at (datetime.datetime | None | Unset):
            period_label (None | str | Unset):
            horizon (None | str | Unset):
            horizon_label (None | str | Unset):
            horizon_options (list[HorizonOption] | None | Unset):
            compare (None | str | Unset):
            compare_label (None | str | Unset):
            compare_options (list[CompareOption] | None | Unset):
            filter_severity (None | str | Unset):
            filter_severity_label (None | str | Unset):
            filter_category (None | str | Unset):
            filter_category_label (None | str | Unset):
            filter_type (None | str | Unset):
            filter_type_label (None | str | Unset):
            stale_days (int | Unset):  Default: 0.
            stale_days_source (str | Unset):  Default: 'starting'.
            leads_not_counted (int | Unset):  Default: 0.
            touches_not_counted (int | Unset):  Default: 0.
            terms (list[KPITermUsed] | Unset):
            touch_kinds (list[LeadTouchKind] | Unset):
    """

    member_id: str
    member_name: str
    now: LeadPersonNow
    effort: LeadPersonEffort
    speed: LeadPersonSpeed
    produced: LeadPersonYield
    produced_before: LeadPersonYield
    previous_start: datetime.date
    previous_end: datetime.date
    period: str | Unset = "YTD"
    temporal_type: str | Unset = "snapshot"
    generated_at: datetime.datetime | None | Unset = UNSET
    period_label: None | str | Unset = UNSET
    horizon: None | str | Unset = UNSET
    horizon_label: None | str | Unset = UNSET
    horizon_options: list[HorizonOption] | None | Unset = UNSET
    compare: None | str | Unset = UNSET
    compare_label: None | str | Unset = UNSET
    compare_options: list[CompareOption] | None | Unset = UNSET
    filter_severity: None | str | Unset = UNSET
    filter_severity_label: None | str | Unset = UNSET
    filter_category: None | str | Unset = UNSET
    filter_category_label: None | str | Unset = UNSET
    filter_type: None | str | Unset = UNSET
    filter_type_label: None | str | Unset = UNSET
    stale_days: int | Unset = 0
    stale_days_source: str | Unset = "starting"
    leads_not_counted: int | Unset = 0
    touches_not_counted: int | Unset = 0
    terms: list[KPITermUsed] | Unset = UNSET
    touch_kinds: list[LeadTouchKind] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        member_id = self.member_id

        member_name = self.member_name

        now = self.now.to_dict()

        effort = self.effort.to_dict()

        speed = self.speed.to_dict()

        produced = self.produced.to_dict()

        produced_before = self.produced_before.to_dict()

        previous_start = self.previous_start.isoformat()

        previous_end = self.previous_end.isoformat()

        period = self.period

        temporal_type = self.temporal_type

        generated_at: None | str | Unset
        if isinstance(self.generated_at, Unset):
            generated_at = UNSET
        elif isinstance(self.generated_at, datetime.datetime):
            generated_at = self.generated_at.isoformat()
        else:
            generated_at = self.generated_at

        period_label: None | str | Unset
        if isinstance(self.period_label, Unset):
            period_label = UNSET
        else:
            period_label = self.period_label

        horizon: None | str | Unset
        if isinstance(self.horizon, Unset):
            horizon = UNSET
        else:
            horizon = self.horizon

        horizon_label: None | str | Unset
        if isinstance(self.horizon_label, Unset):
            horizon_label = UNSET
        else:
            horizon_label = self.horizon_label

        horizon_options: list[dict[str, Any]] | None | Unset
        if isinstance(self.horizon_options, Unset):
            horizon_options = UNSET
        elif isinstance(self.horizon_options, list):
            horizon_options = []
            for horizon_options_type_0_item_data in self.horizon_options:
                horizon_options_type_0_item = horizon_options_type_0_item_data.to_dict()
                horizon_options.append(horizon_options_type_0_item)

        else:
            horizon_options = self.horizon_options

        compare: None | str | Unset
        if isinstance(self.compare, Unset):
            compare = UNSET
        else:
            compare = self.compare

        compare_label: None | str | Unset
        if isinstance(self.compare_label, Unset):
            compare_label = UNSET
        else:
            compare_label = self.compare_label

        compare_options: list[dict[str, Any]] | None | Unset
        if isinstance(self.compare_options, Unset):
            compare_options = UNSET
        elif isinstance(self.compare_options, list):
            compare_options = []
            for compare_options_type_0_item_data in self.compare_options:
                compare_options_type_0_item = compare_options_type_0_item_data.to_dict()
                compare_options.append(compare_options_type_0_item)

        else:
            compare_options = self.compare_options

        filter_severity: None | str | Unset
        if isinstance(self.filter_severity, Unset):
            filter_severity = UNSET
        else:
            filter_severity = self.filter_severity

        filter_severity_label: None | str | Unset
        if isinstance(self.filter_severity_label, Unset):
            filter_severity_label = UNSET
        else:
            filter_severity_label = self.filter_severity_label

        filter_category: None | str | Unset
        if isinstance(self.filter_category, Unset):
            filter_category = UNSET
        else:
            filter_category = self.filter_category

        filter_category_label: None | str | Unset
        if isinstance(self.filter_category_label, Unset):
            filter_category_label = UNSET
        else:
            filter_category_label = self.filter_category_label

        filter_type: None | str | Unset
        if isinstance(self.filter_type, Unset):
            filter_type = UNSET
        else:
            filter_type = self.filter_type

        filter_type_label: None | str | Unset
        if isinstance(self.filter_type_label, Unset):
            filter_type_label = UNSET
        else:
            filter_type_label = self.filter_type_label

        stale_days = self.stale_days

        stale_days_source = self.stale_days_source

        leads_not_counted = self.leads_not_counted

        touches_not_counted = self.touches_not_counted

        terms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.terms, Unset):
            terms = []
            for terms_item_data in self.terms:
                terms_item = terms_item_data.to_dict()
                terms.append(terms_item)

        touch_kinds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.touch_kinds, Unset):
            touch_kinds = []
            for touch_kinds_item_data in self.touch_kinds:
                touch_kinds_item = touch_kinds_item_data.to_dict()
                touch_kinds.append(touch_kinds_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "member_id": member_id,
                "member_name": member_name,
                "now": now,
                "effort": effort,
                "speed": speed,
                "produced": produced,
                "produced_before": produced_before,
                "previous_start": previous_start,
                "previous_end": previous_end,
            }
        )
        if period is not UNSET:
            field_dict["period"] = period
        if temporal_type is not UNSET:
            field_dict["temporal_type"] = temporal_type
        if generated_at is not UNSET:
            field_dict["generated_at"] = generated_at
        if period_label is not UNSET:
            field_dict["period_label"] = period_label
        if horizon is not UNSET:
            field_dict["horizon"] = horizon
        if horizon_label is not UNSET:
            field_dict["horizon_label"] = horizon_label
        if horizon_options is not UNSET:
            field_dict["horizon_options"] = horizon_options
        if compare is not UNSET:
            field_dict["compare"] = compare
        if compare_label is not UNSET:
            field_dict["compare_label"] = compare_label
        if compare_options is not UNSET:
            field_dict["compare_options"] = compare_options
        if filter_severity is not UNSET:
            field_dict["filter_severity"] = filter_severity
        if filter_severity_label is not UNSET:
            field_dict["filter_severity_label"] = filter_severity_label
        if filter_category is not UNSET:
            field_dict["filter_category"] = filter_category
        if filter_category_label is not UNSET:
            field_dict["filter_category_label"] = filter_category_label
        if filter_type is not UNSET:
            field_dict["filter_type"] = filter_type
        if filter_type_label is not UNSET:
            field_dict["filter_type_label"] = filter_type_label
        if stale_days is not UNSET:
            field_dict["stale_days"] = stale_days
        if stale_days_source is not UNSET:
            field_dict["stale_days_source"] = stale_days_source
        if leads_not_counted is not UNSET:
            field_dict["leads_not_counted"] = leads_not_counted
        if touches_not_counted is not UNSET:
            field_dict["touches_not_counted"] = touches_not_counted
        if terms is not UNSET:
            field_dict["terms"] = terms
        if touch_kinds is not UNSET:
            field_dict["touch_kinds"] = touch_kinds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compare_option import CompareOption
        from ..models.horizon_option import HorizonOption
        from ..models.kpi_term_used import KPITermUsed
        from ..models.lead_person_effort import LeadPersonEffort
        from ..models.lead_person_now import LeadPersonNow
        from ..models.lead_person_speed import LeadPersonSpeed
        from ..models.lead_person_yield import LeadPersonYield
        from ..models.lead_touch_kind import LeadTouchKind

        d = dict(src_dict)
        member_id = d.pop("member_id")

        member_name = d.pop("member_name")

        now = LeadPersonNow.from_dict(d.pop("now"))

        effort = LeadPersonEffort.from_dict(d.pop("effort"))

        speed = LeadPersonSpeed.from_dict(d.pop("speed"))

        produced = LeadPersonYield.from_dict(d.pop("produced"))

        produced_before = LeadPersonYield.from_dict(d.pop("produced_before"))

        previous_start = isoparse(d.pop("previous_start")).date()

        previous_end = isoparse(d.pop("previous_end")).date()

        period = d.pop("period", UNSET)

        temporal_type = d.pop("temporal_type", UNSET)

        def _parse_generated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                generated_at_type_0 = isoparse(data)

                return generated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        generated_at = _parse_generated_at(d.pop("generated_at", UNSET))

        def _parse_period_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        period_label = _parse_period_label(d.pop("period_label", UNSET))

        def _parse_horizon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        horizon = _parse_horizon(d.pop("horizon", UNSET))

        def _parse_horizon_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        horizon_label = _parse_horizon_label(d.pop("horizon_label", UNSET))

        def _parse_horizon_options(data: object) -> list[HorizonOption] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                horizon_options_type_0 = []
                _horizon_options_type_0 = data
                for horizon_options_type_0_item_data in _horizon_options_type_0:
                    horizon_options_type_0_item = HorizonOption.from_dict(
                        horizon_options_type_0_item_data
                    )

                    horizon_options_type_0.append(horizon_options_type_0_item)

                return horizon_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[HorizonOption] | None | Unset, data)

        horizon_options = _parse_horizon_options(d.pop("horizon_options", UNSET))

        def _parse_compare(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        compare = _parse_compare(d.pop("compare", UNSET))

        def _parse_compare_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        compare_label = _parse_compare_label(d.pop("compare_label", UNSET))

        def _parse_compare_options(data: object) -> list[CompareOption] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                compare_options_type_0 = []
                _compare_options_type_0 = data
                for compare_options_type_0_item_data in _compare_options_type_0:
                    compare_options_type_0_item = CompareOption.from_dict(
                        compare_options_type_0_item_data
                    )

                    compare_options_type_0.append(compare_options_type_0_item)

                return compare_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CompareOption] | None | Unset, data)

        compare_options = _parse_compare_options(d.pop("compare_options", UNSET))

        def _parse_filter_severity(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_severity = _parse_filter_severity(d.pop("filter_severity", UNSET))

        def _parse_filter_severity_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_severity_label = _parse_filter_severity_label(
            d.pop("filter_severity_label", UNSET)
        )

        def _parse_filter_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_category = _parse_filter_category(d.pop("filter_category", UNSET))

        def _parse_filter_category_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_category_label = _parse_filter_category_label(
            d.pop("filter_category_label", UNSET)
        )

        def _parse_filter_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_type = _parse_filter_type(d.pop("filter_type", UNSET))

        def _parse_filter_type_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_type_label = _parse_filter_type_label(d.pop("filter_type_label", UNSET))

        stale_days = d.pop("stale_days", UNSET)

        stale_days_source = d.pop("stale_days_source", UNSET)

        leads_not_counted = d.pop("leads_not_counted", UNSET)

        touches_not_counted = d.pop("touches_not_counted", UNSET)

        _terms = d.pop("terms", UNSET)
        terms: list[KPITermUsed] | Unset = UNSET
        if _terms is not UNSET:
            terms = []
            for terms_item_data in _terms:
                terms_item = KPITermUsed.from_dict(terms_item_data)

                terms.append(terms_item)

        _touch_kinds = d.pop("touch_kinds", UNSET)
        touch_kinds: list[LeadTouchKind] | Unset = UNSET
        if _touch_kinds is not UNSET:
            touch_kinds = []
            for touch_kinds_item_data in _touch_kinds:
                touch_kinds_item = LeadTouchKind.from_dict(touch_kinds_item_data)

                touch_kinds.append(touch_kinds_item)

        analytics_lead_person = cls(
            member_id=member_id,
            member_name=member_name,
            now=now,
            effort=effort,
            speed=speed,
            produced=produced,
            produced_before=produced_before,
            previous_start=previous_start,
            previous_end=previous_end,
            period=period,
            temporal_type=temporal_type,
            generated_at=generated_at,
            period_label=period_label,
            horizon=horizon,
            horizon_label=horizon_label,
            horizon_options=horizon_options,
            compare=compare,
            compare_label=compare_label,
            compare_options=compare_options,
            filter_severity=filter_severity,
            filter_severity_label=filter_severity_label,
            filter_category=filter_category,
            filter_category_label=filter_category_label,
            filter_type=filter_type,
            filter_type_label=filter_type_label,
            stale_days=stale_days,
            stale_days_source=stale_days_source,
            leads_not_counted=leads_not_counted,
            touches_not_counted=touches_not_counted,
            terms=terms,
            touch_kinds=touch_kinds,
        )

        analytics_lead_person.additional_properties = d
        return analytics_lead_person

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
