from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lead_share import LeadShare


T = TypeVar("T", bound="LeadPersonYield")


@_attrs_define
class LeadPersonYield:
    """What the leads one person holds produced, among those first contacted in a period.

    Attributes:
        replied (LeadShare): A share of a number of leads, with its likely range. The share is empty while there is no
            lead.
        qualified (LeadShare): A share of a number of leads, with its likely range. The share is empty while there is no
            lead.
        opportunity (LeadShare): A share of a number of leads, with its likely range. The share is empty while there is
            no lead.
        contacted (int | Unset):  Default: 0.
        proposal (LeadShare | None | Unset):
        won (LeadShare | None | Unset):
    """

    replied: LeadShare
    qualified: LeadShare
    opportunity: LeadShare
    contacted: int | Unset = 0
    proposal: LeadShare | None | Unset = UNSET
    won: LeadShare | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_share import LeadShare

        replied = self.replied.to_dict()

        qualified = self.qualified.to_dict()

        opportunity = self.opportunity.to_dict()

        contacted = self.contacted

        proposal: dict[str, Any] | None | Unset
        if isinstance(self.proposal, Unset):
            proposal = UNSET
        elif isinstance(self.proposal, LeadShare):
            proposal = self.proposal.to_dict()
        else:
            proposal = self.proposal

        won: dict[str, Any] | None | Unset
        if isinstance(self.won, Unset):
            won = UNSET
        elif isinstance(self.won, LeadShare):
            won = self.won.to_dict()
        else:
            won = self.won

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "replied": replied,
                "qualified": qualified,
                "opportunity": opportunity,
            }
        )
        if contacted is not UNSET:
            field_dict["contacted"] = contacted
        if proposal is not UNSET:
            field_dict["proposal"] = proposal
        if won is not UNSET:
            field_dict["won"] = won

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_share import LeadShare

        d = dict(src_dict)
        replied = LeadShare.from_dict(d.pop("replied"))

        qualified = LeadShare.from_dict(d.pop("qualified"))

        opportunity = LeadShare.from_dict(d.pop("opportunity"))

        contacted = d.pop("contacted", UNSET)

        def _parse_proposal(data: object) -> LeadShare | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                proposal_type_0 = LeadShare.from_dict(data)

                return proposal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadShare | None | Unset, data)

        proposal = _parse_proposal(d.pop("proposal", UNSET))

        def _parse_won(data: object) -> LeadShare | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                won_type_0 = LeadShare.from_dict(data)

                return won_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LeadShare | None | Unset, data)

        won = _parse_won(d.pop("won", UNSET))

        lead_person_yield = cls(
            replied=replied,
            qualified=qualified,
            opportunity=opportunity,
            contacted=contacted,
            proposal=proposal,
            won=won,
        )

        lead_person_yield.additional_properties = d
        return lead_person_yield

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
