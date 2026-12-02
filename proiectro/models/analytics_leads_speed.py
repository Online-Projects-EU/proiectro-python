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
    from ..models.lead_time_row import LeadTimeRow


T = TypeVar("T", bound="AnalyticsLeadsSpeed")


@_attrs_define
class AnalyticsLeadsSpeed:
    """How fast leads move, among the leads the caller can see: from being claimed to the first touch
    (in hours, per person), waiting to be claimed (in days, per first list), in each status (in
    days), and from the first contact to an opportunity (in days).

    A lead belongs to the period by when the step ended: when it was claimed, when it left the
    status, when it became an opportunity. Times are whole hours or whole days, rounded down.
    The claim is the current owner's. The wait to be claimed runs from the day the lead was last
    left with nobody, on arriving or on release; a lead that came to its owner from another owner,
    or had one from the start, never waited and is counted beside.

        Attributes:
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
            first_touch (list[LeadTimeRow] | Unset):
            first_touch_workspace (LeadTimeRow | None | Unset):
            claimed_not_touched (int | Unset):  Default: 0.
            pool_wait (list[LeadTimeRow] | Unset):
            pool_wait_workspace (LeadTimeRow | None | Unset):
            claimed_never_waited (int | Unset):  Default: 0.
            in_status (list[LeadTimeRow] | Unset):
            to_opportunity (LeadTimeRow | None | Unset):
            without_claim_time (int | Unset):  Default: 0.
            leads_not_counted (int | Unset):  Default: 0.
    """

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
    first_touch: list[LeadTimeRow] | Unset = UNSET
    first_touch_workspace: LeadTimeRow | None | Unset = UNSET
    claimed_not_touched: int | Unset = 0
    pool_wait: list[LeadTimeRow] | Unset = UNSET
    pool_wait_workspace: LeadTimeRow | None | Unset = UNSET
    claimed_never_waited: int | Unset = 0
    in_status: list[LeadTimeRow] | Unset = UNSET
    to_opportunity: LeadTimeRow | None | Unset = UNSET
    without_claim_time: int | Unset = 0
    leads_not_counted: int | Unset = 0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_time_row import LeadTimeRow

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

        first_touch: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.first_touch, Unset):
            first_touch = []
            for first_touch_item_data in self.first_touch:
                first_touch_item = first_touch_item_data.to_dict()
                first_touch.append(first_touch_item)

        first_touch_workspace: dict[str, Any] | None | Unset
        if isinstance(self.first_touch_workspace, Unset):
            first_touch_workspace = UNSET
        elif isinstance(self.first_touch_workspace, LeadTimeRow):
            first_touch_workspace = self.first_touch_workspace.to_dict()
        else:
            first_touch_workspace = self.first_touch_workspace

        claimed_not_touched = self.claimed_not_touched

        pool_wait: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pool_wait, Unset):
            pool_wait = []
            for pool_wait_item_data in self.pool_wait:
                pool_wait_item = pool_wait_item_data.to_dict()
                pool_wait.append(pool_wait_item)

        pool_wait_workspace: dict[str, Any] | None | Unset
        if isinstance(self.pool_wait_workspace, Unset):
            pool_wait_workspace = UNSET
        elif isinstance(self.pool_wait_workspace, LeadTimeRow):
            pool_wait_workspace = self.pool_wait_workspace.to_dict()
        else:
            pool_wait_workspace = self.pool_wait_workspace

        claimed_never_waited = self.claimed_never_waited

        in_status: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.in_status, Unset):
            in_status = []
            for in_status_item_data in self.in_status:
                in_status_item = in_status_item_data.to_dict()
                in_status.append(in_status_item)

        to_opportunity: dict[str, Any] | None | Unset
        if isinstance(self.to_opportunity, Unset):
            to_opportunity = UNSET
        elif isinstance(self.to_opportunity, LeadTimeRow):
            to_opportunity = self.to_opportunity.to_dict()
        else:
            to_opportunity = self.to_opportunity

        without_claim_time = self.without_claim_time

        leads_not_counted = self.leads_not_counted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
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
        if first_touch is not UNSET:
            field_dict["first_touch"] = first_touch
        if first_touch_workspace is not UNSET:
            field_dict["first_touch_workspace"] = first_touch_workspace
        if claimed_not_touched is not UNSET:
            field_dict["claimed_not_touched"] = claimed_not_touched
        if pool_wait is not UNSET:
            field_dict["pool_wait"] = pool_wait
        if pool_wait_workspace is not UNSET:
            field_dict["pool_wait_workspace"] = pool_wait_workspace
        if claimed_never_waited is not UNSET:
            field_dict["claimed_never_waited"] = claimed_never_waited
        if in_status is not UNSET:
            field_dict["in_status"] = in_status
        if to_opportunity is not UNSET:
            field_dict["to_opportunity"] = to_opportunity
        if without_claim_time is not UNSET:
            field_dict["without_claim_time"] = without_claim_time
        if leads_not_counted is not UNSET:
            field_dict["leads_not_counted"] = leads_not_counted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compare_option import CompareOption
        from ..models.horizon_option import HorizonOption
        from ..models.lead_time_row import LeadTimeRow

        d = dict(src_dict)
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

        _first_touch = d.pop("first_touch", UNSET)
        first_touch: list[LeadTimeRow] | Unset = UNSET
        if _first_touch is not UNSET:
            first_touch = []
            for first_touch_item_data in _first_touch:
                first_touch_item = LeadTimeRow.from_dict(first_touch_item_data)

                first_touch.append(first_touch_item)

        def _parse_first_touch_workspace(data: object) -> LeadTimeRow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                first_touch_workspace_type_0 = LeadTimeRow.from_dict(data)

                return first_touch_workspace_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadTimeRow | None | Unset, data)

        first_touch_workspace = _parse_first_touch_workspace(
            d.pop("first_touch_workspace", UNSET)
        )

        claimed_not_touched = d.pop("claimed_not_touched", UNSET)

        _pool_wait = d.pop("pool_wait", UNSET)
        pool_wait: list[LeadTimeRow] | Unset = UNSET
        if _pool_wait is not UNSET:
            pool_wait = []
            for pool_wait_item_data in _pool_wait:
                pool_wait_item = LeadTimeRow.from_dict(pool_wait_item_data)

                pool_wait.append(pool_wait_item)

        def _parse_pool_wait_workspace(data: object) -> LeadTimeRow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pool_wait_workspace_type_0 = LeadTimeRow.from_dict(data)

                return pool_wait_workspace_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadTimeRow | None | Unset, data)

        pool_wait_workspace = _parse_pool_wait_workspace(
            d.pop("pool_wait_workspace", UNSET)
        )

        claimed_never_waited = d.pop("claimed_never_waited", UNSET)

        _in_status = d.pop("in_status", UNSET)
        in_status: list[LeadTimeRow] | Unset = UNSET
        if _in_status is not UNSET:
            in_status = []
            for in_status_item_data in _in_status:
                in_status_item = LeadTimeRow.from_dict(in_status_item_data)

                in_status.append(in_status_item)

        def _parse_to_opportunity(data: object) -> LeadTimeRow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                to_opportunity_type_0 = LeadTimeRow.from_dict(data)

                return to_opportunity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadTimeRow | None | Unset, data)

        to_opportunity = _parse_to_opportunity(d.pop("to_opportunity", UNSET))

        without_claim_time = d.pop("without_claim_time", UNSET)

        leads_not_counted = d.pop("leads_not_counted", UNSET)

        analytics_leads_speed = cls(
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
            first_touch=first_touch,
            first_touch_workspace=first_touch_workspace,
            claimed_not_touched=claimed_not_touched,
            pool_wait=pool_wait,
            pool_wait_workspace=pool_wait_workspace,
            claimed_never_waited=claimed_never_waited,
            in_status=in_status,
            to_opportunity=to_opportunity,
            without_claim_time=without_claim_time,
            leads_not_counted=leads_not_counted,
        )

        analytics_leads_speed.additional_properties = d
        return analytics_leads_speed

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
