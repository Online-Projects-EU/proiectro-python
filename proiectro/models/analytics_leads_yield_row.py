from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lead_milestone_rate import LeadMilestoneRate


T = TypeVar("T", bound="AnalyticsLeadsYieldRow")


@_attrs_define
class AnalyticsLeadsYieldRow:
    """What the leads of one list, of one first list, or from one source, produced.

    Attributes:
        key (str):
        name (str):
        contacted (int):
        replied (LeadMilestoneRate): How many of the contacted leads reached a milestone, as a count and as a share with
            its likely range.
        qualified (LeadMilestoneRate): How many of the contacted leads reached a milestone, as a count and as a share
            with its likely range.
        opportunity (LeadMilestoneRate): How many of the contacted leads reached a milestone, as a count and as a share
            with its likely range.
        proposal (LeadMilestoneRate | None | Unset):
        won (LeadMilestoneRate | None | Unset):
    """

    key: str
    name: str
    contacted: int
    replied: LeadMilestoneRate
    qualified: LeadMilestoneRate
    opportunity: LeadMilestoneRate
    proposal: LeadMilestoneRate | None | Unset = UNSET
    won: LeadMilestoneRate | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_milestone_rate import LeadMilestoneRate

        key = self.key

        name = self.name

        contacted = self.contacted

        replied = self.replied.to_dict()

        qualified = self.qualified.to_dict()

        opportunity = self.opportunity.to_dict()

        proposal: dict[str, Any] | None | Unset
        if isinstance(self.proposal, Unset):
            proposal = UNSET
        elif isinstance(self.proposal, LeadMilestoneRate):
            proposal = self.proposal.to_dict()
        else:
            proposal = self.proposal

        won: dict[str, Any] | None | Unset
        if isinstance(self.won, Unset):
            won = UNSET
        elif isinstance(self.won, LeadMilestoneRate):
            won = self.won.to_dict()
        else:
            won = self.won

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "name": name,
                "contacted": contacted,
                "replied": replied,
                "qualified": qualified,
                "opportunity": opportunity,
            }
        )
        if proposal is not UNSET:
            field_dict["proposal"] = proposal
        if won is not UNSET:
            field_dict["won"] = won

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_milestone_rate import LeadMilestoneRate

        d = dict(src_dict)
        key = d.pop("key")

        name = d.pop("name")

        contacted = d.pop("contacted")

        replied = LeadMilestoneRate.from_dict(d.pop("replied"))

        qualified = LeadMilestoneRate.from_dict(d.pop("qualified"))

        opportunity = LeadMilestoneRate.from_dict(d.pop("opportunity"))

        def _parse_proposal(data: object) -> LeadMilestoneRate | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                proposal_type_0 = LeadMilestoneRate.from_dict(data)

                return proposal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadMilestoneRate | None | Unset, data)

        proposal = _parse_proposal(d.pop("proposal", UNSET))

        def _parse_won(data: object) -> LeadMilestoneRate | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                won_type_0 = LeadMilestoneRate.from_dict(data)

                return won_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadMilestoneRate | None | Unset, data)

        won = _parse_won(d.pop("won", UNSET))

        analytics_leads_yield_row = cls(
            key=key,
            name=name,
            contacted=contacted,
            replied=replied,
            qualified=qualified,
            opportunity=opportunity,
            proposal=proposal,
            won=won,
        )

        analytics_leads_yield_row.additional_properties = d
        return analytics_leads_yield_row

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
