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
    from ..models.lead_share import LeadShare
    from ..models.lead_status_count import LeadStatusCount


T = TypeVar("T", bound="AnalyticsLeadsKpis")


@_attrs_define
class AnalyticsLeadsKpis:
    """The key figures of the Leads dashboard, among the leads the caller can see. Each is counted as
    the card that details it counts it.

    For the period: the leads first contacted and how many of them replied, the touches logged, and
    how the leads closed in the period ended. A lead closed in the period is one whose current
    status is a closed one, entered in the period. For now: open leads by status and how they are
    spread over people, the unclaimed and how long they have waited, and what waits for attention.

        Attributes:
            reply (LeadShare): A share of a number of leads, with its likely range. The share is empty while there is no
                lead.
            conversion (LeadShare): A share of a number of leads, with its likely range. The share is empty while there is
                no lead.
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
            first_contacted (int | Unset):  Default: 0.
            touches (int | Unset):  Default: 0.
            leads_touched (int | Unset):  Default: 0.
            people_touching (int | Unset):  Default: 0.
            closed (int | Unset):  Default: 0.
            closed_opportunity (int | Unset):  Default: 0.
            closed_disqualified (int | Unset):  Default: 0.
            closed_do_not_contact (int | Unset):  Default: 0.
            open_ (int | Unset):  Default: 0.
            by_status (list[LeadStatusCount] | Unset):
            owners (int | Unset):  Default: 0.
            max_load (int | Unset):  Default: 0.
            unclaimed (int | Unset):  Default: 0.
            unclaimed_wait_middle (int | None | Unset):
            unclaimed_wait_usual (int | None | Unset):
            overdue (int | Unset):  Default: 0.
            overdue_status (str | Unset):  Default: 'clear'.
            overdue_alarm (int | Unset):  Default: 0.
            overdue_alarm_source (str | Unset):  Default: 'starting'.
            no_next_step (int | Unset):  Default: 0.
            stale (int | Unset):  Default: 0.
            stale_days (int | Unset):  Default: 0.
            stale_days_source (str | Unset):  Default: 'starting'.
            nurtured_waiting (int | Unset):  Default: 0.
            newly_held (int | Unset):  Default: 0.
            leads_not_counted (int | Unset):  Default: 0.
    """

    reply: LeadShare
    conversion: LeadShare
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
    first_contacted: int | Unset = 0
    touches: int | Unset = 0
    leads_touched: int | Unset = 0
    people_touching: int | Unset = 0
    closed: int | Unset = 0
    closed_opportunity: int | Unset = 0
    closed_disqualified: int | Unset = 0
    closed_do_not_contact: int | Unset = 0
    open_: int | Unset = 0
    by_status: list[LeadStatusCount] | Unset = UNSET
    owners: int | Unset = 0
    max_load: int | Unset = 0
    unclaimed: int | Unset = 0
    unclaimed_wait_middle: int | None | Unset = UNSET
    unclaimed_wait_usual: int | None | Unset = UNSET
    overdue: int | Unset = 0
    overdue_status: str | Unset = "clear"
    overdue_alarm: int | Unset = 0
    overdue_alarm_source: str | Unset = "starting"
    no_next_step: int | Unset = 0
    stale: int | Unset = 0
    stale_days: int | Unset = 0
    stale_days_source: str | Unset = "starting"
    nurtured_waiting: int | Unset = 0
    newly_held: int | Unset = 0
    leads_not_counted: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reply = self.reply.to_dict()

        conversion = self.conversion.to_dict()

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

        first_contacted = self.first_contacted

        touches = self.touches

        leads_touched = self.leads_touched

        people_touching = self.people_touching

        closed = self.closed

        closed_opportunity = self.closed_opportunity

        closed_disqualified = self.closed_disqualified

        closed_do_not_contact = self.closed_do_not_contact

        open_ = self.open_

        by_status: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.by_status, Unset):
            by_status = []
            for by_status_item_data in self.by_status:
                by_status_item = by_status_item_data.to_dict()
                by_status.append(by_status_item)

        owners = self.owners

        max_load = self.max_load

        unclaimed = self.unclaimed

        unclaimed_wait_middle: int | None | Unset
        if isinstance(self.unclaimed_wait_middle, Unset):
            unclaimed_wait_middle = UNSET
        else:
            unclaimed_wait_middle = self.unclaimed_wait_middle

        unclaimed_wait_usual: int | None | Unset
        if isinstance(self.unclaimed_wait_usual, Unset):
            unclaimed_wait_usual = UNSET
        else:
            unclaimed_wait_usual = self.unclaimed_wait_usual

        overdue = self.overdue

        overdue_status = self.overdue_status

        overdue_alarm = self.overdue_alarm

        overdue_alarm_source = self.overdue_alarm_source

        no_next_step = self.no_next_step

        stale = self.stale

        stale_days = self.stale_days

        stale_days_source = self.stale_days_source

        nurtured_waiting = self.nurtured_waiting

        newly_held = self.newly_held

        leads_not_counted = self.leads_not_counted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reply": reply,
                "conversion": conversion,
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
        if first_contacted is not UNSET:
            field_dict["first_contacted"] = first_contacted
        if touches is not UNSET:
            field_dict["touches"] = touches
        if leads_touched is not UNSET:
            field_dict["leads_touched"] = leads_touched
        if people_touching is not UNSET:
            field_dict["people_touching"] = people_touching
        if closed is not UNSET:
            field_dict["closed"] = closed
        if closed_opportunity is not UNSET:
            field_dict["closed_opportunity"] = closed_opportunity
        if closed_disqualified is not UNSET:
            field_dict["closed_disqualified"] = closed_disqualified
        if closed_do_not_contact is not UNSET:
            field_dict["closed_do_not_contact"] = closed_do_not_contact
        if open_ is not UNSET:
            field_dict["open"] = open_
        if by_status is not UNSET:
            field_dict["by_status"] = by_status
        if owners is not UNSET:
            field_dict["owners"] = owners
        if max_load is not UNSET:
            field_dict["max_load"] = max_load
        if unclaimed is not UNSET:
            field_dict["unclaimed"] = unclaimed
        if unclaimed_wait_middle is not UNSET:
            field_dict["unclaimed_wait_middle"] = unclaimed_wait_middle
        if unclaimed_wait_usual is not UNSET:
            field_dict["unclaimed_wait_usual"] = unclaimed_wait_usual
        if overdue is not UNSET:
            field_dict["overdue"] = overdue
        if overdue_status is not UNSET:
            field_dict["overdue_status"] = overdue_status
        if overdue_alarm is not UNSET:
            field_dict["overdue_alarm"] = overdue_alarm
        if overdue_alarm_source is not UNSET:
            field_dict["overdue_alarm_source"] = overdue_alarm_source
        if no_next_step is not UNSET:
            field_dict["no_next_step"] = no_next_step
        if stale is not UNSET:
            field_dict["stale"] = stale
        if stale_days is not UNSET:
            field_dict["stale_days"] = stale_days
        if stale_days_source is not UNSET:
            field_dict["stale_days_source"] = stale_days_source
        if nurtured_waiting is not UNSET:
            field_dict["nurtured_waiting"] = nurtured_waiting
        if newly_held is not UNSET:
            field_dict["newly_held"] = newly_held
        if leads_not_counted is not UNSET:
            field_dict["leads_not_counted"] = leads_not_counted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compare_option import CompareOption
        from ..models.horizon_option import HorizonOption
        from ..models.lead_share import LeadShare
        from ..models.lead_status_count import LeadStatusCount

        d = dict(src_dict)
        reply = LeadShare.from_dict(d.pop("reply"))

        conversion = LeadShare.from_dict(d.pop("conversion"))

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

        first_contacted = d.pop("first_contacted", UNSET)

        touches = d.pop("touches", UNSET)

        leads_touched = d.pop("leads_touched", UNSET)

        people_touching = d.pop("people_touching", UNSET)

        closed = d.pop("closed", UNSET)

        closed_opportunity = d.pop("closed_opportunity", UNSET)

        closed_disqualified = d.pop("closed_disqualified", UNSET)

        closed_do_not_contact = d.pop("closed_do_not_contact", UNSET)

        open_ = d.pop("open", UNSET)

        _by_status = d.pop("by_status", UNSET)
        by_status: list[LeadStatusCount] | Unset = UNSET
        if _by_status is not UNSET:
            by_status = []
            for by_status_item_data in _by_status:
                by_status_item = LeadStatusCount.from_dict(by_status_item_data)

                by_status.append(by_status_item)

        owners = d.pop("owners", UNSET)

        max_load = d.pop("max_load", UNSET)

        unclaimed = d.pop("unclaimed", UNSET)

        def _parse_unclaimed_wait_middle(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unclaimed_wait_middle = _parse_unclaimed_wait_middle(
            d.pop("unclaimed_wait_middle", UNSET)
        )

        def _parse_unclaimed_wait_usual(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unclaimed_wait_usual = _parse_unclaimed_wait_usual(
            d.pop("unclaimed_wait_usual", UNSET)
        )

        overdue = d.pop("overdue", UNSET)

        overdue_status = d.pop("overdue_status", UNSET)

        overdue_alarm = d.pop("overdue_alarm", UNSET)

        overdue_alarm_source = d.pop("overdue_alarm_source", UNSET)

        no_next_step = d.pop("no_next_step", UNSET)

        stale = d.pop("stale", UNSET)

        stale_days = d.pop("stale_days", UNSET)

        stale_days_source = d.pop("stale_days_source", UNSET)

        nurtured_waiting = d.pop("nurtured_waiting", UNSET)

        newly_held = d.pop("newly_held", UNSET)

        leads_not_counted = d.pop("leads_not_counted", UNSET)

        analytics_leads_kpis = cls(
            reply=reply,
            conversion=conversion,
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
            first_contacted=first_contacted,
            touches=touches,
            leads_touched=leads_touched,
            people_touching=people_touching,
            closed=closed,
            closed_opportunity=closed_opportunity,
            closed_disqualified=closed_disqualified,
            closed_do_not_contact=closed_do_not_contact,
            open_=open_,
            by_status=by_status,
            owners=owners,
            max_load=max_load,
            unclaimed=unclaimed,
            unclaimed_wait_middle=unclaimed_wait_middle,
            unclaimed_wait_usual=unclaimed_wait_usual,
            overdue=overdue,
            overdue_status=overdue_status,
            overdue_alarm=overdue_alarm,
            overdue_alarm_source=overdue_alarm_source,
            no_next_step=no_next_step,
            stale=stale,
            stale_days=stale_days,
            stale_days_source=stale_days_source,
            nurtured_waiting=nurtured_waiting,
            newly_held=newly_held,
            leads_not_counted=leads_not_counted,
        )

        analytics_leads_kpis.additional_properties = d
        return analytics_leads_kpis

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
