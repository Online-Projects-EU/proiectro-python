from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EditProcess")


@_attrs_define
class EditProcess:
    """
    Attributes:
        name (str):
        description (None | str | Unset):
        is_active (bool | None | Unset):
        allow_backward_move (bool | None | Unset):
        allow_skip_move (bool | None | Unset):
        allow_take_over (bool | None | Unset):
    """

    name: str
    description: None | str | Unset = UNSET
    is_active: bool | None | Unset = UNSET
    allow_backward_move: bool | None | Unset = UNSET
    allow_skip_move: bool | None | Unset = UNSET
    allow_take_over: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        allow_backward_move: bool | None | Unset
        if isinstance(self.allow_backward_move, Unset):
            allow_backward_move = UNSET
        else:
            allow_backward_move = self.allow_backward_move

        allow_skip_move: bool | None | Unset
        if isinstance(self.allow_skip_move, Unset):
            allow_skip_move = UNSET
        else:
            allow_skip_move = self.allow_skip_move

        allow_take_over: bool | None | Unset
        if isinstance(self.allow_take_over, Unset):
            allow_take_over = UNSET
        else:
            allow_take_over = self.allow_take_over

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if allow_backward_move is not UNSET:
            field_dict["allow_backward_move"] = allow_backward_move
        if allow_skip_move is not UNSET:
            field_dict["allow_skip_move"] = allow_skip_move
        if allow_take_over is not UNSET:
            field_dict["allow_take_over"] = allow_take_over

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("is_active", UNSET))

        def _parse_allow_backward_move(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_backward_move = _parse_allow_backward_move(
            d.pop("allow_backward_move", UNSET)
        )

        def _parse_allow_skip_move(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_skip_move = _parse_allow_skip_move(d.pop("allow_skip_move", UNSET))

        def _parse_allow_take_over(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_take_over = _parse_allow_take_over(d.pop("allow_take_over", UNSET))

        edit_process = cls(
            name=name,
            description=description,
            is_active=is_active,
            allow_backward_move=allow_backward_move,
            allow_skip_move=allow_skip_move,
            allow_take_over=allow_take_over,
        )

        edit_process.additional_properties = d
        return edit_process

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
