from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_leads_effort import AnalyticsLeadsEffort
from ...models.analytics_leads_effort_period import AnalyticsLeadsEffortPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: AnalyticsLeadsEffortPeriod | Unset = AnalyticsLeadsEffortPeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/analytics/leads/effort".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalyticsLeadsEffort | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadsEffort.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalyticsLeadsEffort]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsEffortPeriod | Unset = AnalyticsLeadsEffortPeriod.YTD,
) -> Response[AnalyticsLeadsEffort]:
    """Analytics Leads Effort

     The touches logged on leads in the period, per person: by kind, on how many
    different leads, and week by week. Also how many touches the leads that replied
    in the period had been given before they replied.

    A touch is a phone call, email, video call, chat, meeting, social media message
    or presentation that a member logged on a lead. Notes, tasks, website inquiries
    and signups are not touches. A touch counts for whoever logged it. Covers the
    leads you can see; touches on other leads are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsEffortPeriod | Unset):  Default: AnalyticsLeadsEffortPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsEffort]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsEffortPeriod | Unset = AnalyticsLeadsEffortPeriod.YTD,
) -> AnalyticsLeadsEffort | None:
    """Analytics Leads Effort

     The touches logged on leads in the period, per person: by kind, on how many
    different leads, and week by week. Also how many touches the leads that replied
    in the period had been given before they replied.

    A touch is a phone call, email, video call, chat, meeting, social media message
    or presentation that a member logged on a lead. Notes, tasks, website inquiries
    and signups are not touches. A touch counts for whoever logged it. Covers the
    leads you can see; touches on other leads are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsEffortPeriod | Unset):  Default: AnalyticsLeadsEffortPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsEffort
    """

    return sync_detailed(
        tenant_path=tenant_path,
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsEffortPeriod | Unset = AnalyticsLeadsEffortPeriod.YTD,
) -> Response[AnalyticsLeadsEffort]:
    """Analytics Leads Effort

     The touches logged on leads in the period, per person: by kind, on how many
    different leads, and week by week. Also how many touches the leads that replied
    in the period had been given before they replied.

    A touch is a phone call, email, video call, chat, meeting, social media message
    or presentation that a member logged on a lead. Notes, tasks, website inquiries
    and signups are not touches. A touch counts for whoever logged it. Covers the
    leads you can see; touches on other leads are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsEffortPeriod | Unset):  Default: AnalyticsLeadsEffortPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsEffort]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsEffortPeriod | Unset = AnalyticsLeadsEffortPeriod.YTD,
) -> AnalyticsLeadsEffort | None:
    """Analytics Leads Effort

     The touches logged on leads in the period, per person: by kind, on how many
    different leads, and week by week. Also how many touches the leads that replied
    in the period had been given before they replied.

    A touch is a phone call, email, video call, chat, meeting, social media message
    or presentation that a member logged on a lead. Notes, tasks, website inquiries
    and signups are not touches. A touch counts for whoever logged it. Covers the
    leads you can see; touches on other leads are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsEffortPeriod | Unset):  Default: AnalyticsLeadsEffortPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsEffort
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
        )
    ).parsed
