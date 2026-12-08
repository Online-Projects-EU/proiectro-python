from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.edit_notification_preferences_scope import (
    EditNotificationPreferencesScope,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.edit_notification_preferences_preferences_type_0 import (
        EditNotificationPreferencesPreferencesType0,
    )


T = TypeVar("T", bound="EditNotificationPreferences")


@_attrs_define
class EditNotificationPreferences:
    """A **sparse** notification-preference edit.

    `preferences` maps a notification type or group key to the channels the user expressed an
    opinion about: `{"support": {"web": false}, "support_assigned": {"mobile": true}}`.

    Only the keys sent are written. An absent key keeps whatever was stored, and a stored key
    that is absent here is not cleared, matching how every other edit in this codebase
    behaves. To go back to following the product default, send the key with an empty object
    and it is removed.

        Attributes:
            scope (EditNotificationPreferencesScope | Unset):  Default: EditNotificationPreferencesScope.USER.
            preferences (EditNotificationPreferencesPreferencesType0 | None | Unset):
    """

    scope: EditNotificationPreferencesScope | Unset = (
        EditNotificationPreferencesScope.USER
    )
    preferences: EditNotificationPreferencesPreferencesType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.edit_notification_preferences_preferences_type_0 import (
            EditNotificationPreferencesPreferencesType0,
        )

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        preferences: dict[str, Any] | None | Unset
        if isinstance(self.preferences, Unset):
            preferences = UNSET
        elif isinstance(self.preferences, EditNotificationPreferencesPreferencesType0):
            preferences = self.preferences.to_dict()
        else:
            preferences = self.preferences

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if scope is not UNSET:
            field_dict["scope"] = scope
        if preferences is not UNSET:
            field_dict["preferences"] = preferences

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.edit_notification_preferences_preferences_type_0 import (
            EditNotificationPreferencesPreferencesType0,
        )

        d = dict(src_dict)
        _scope = d.pop("scope", UNSET)
        scope: EditNotificationPreferencesScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = EditNotificationPreferencesScope(_scope)

        def _parse_preferences(
            data: object,
        ) -> EditNotificationPreferencesPreferencesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                preferences_type_0 = (
                    EditNotificationPreferencesPreferencesType0.from_dict(data)
                )

                return preferences_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                EditNotificationPreferencesPreferencesType0 | None | Unset, data
            )

        preferences = _parse_preferences(d.pop("preferences", UNSET))

        edit_notification_preferences = cls(
            scope=scope,
            preferences=preferences,
        )

        edit_notification_preferences.additional_properties = d
        return edit_notification_preferences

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
