from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_leads_kpis import AnalyticsLeadsKpis
from ...models.analytics_leads_kpis_period import AnalyticsLeadsKpisPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: AnalyticsLeadsKpisPeriod | Unset = AnalyticsLeadsKpisPeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/analytics/leads/kpis".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalyticsLeadsKpis | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadsKpis.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalyticsLeadsKpis]:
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
    period: AnalyticsLeadsKpisPeriod | Unset = AnalyticsLeadsKpisPeriod.YTD,
) -> Response[AnalyticsLeadsKpis]:
    """Analytics Leads Kpis

     The key figures on leads. For the period: the leads first contacted and the share
    of them that replied, the touches logged, and how the leads closed in the period
    ended: as an opportunity, disqualified or do not contact, with the share that
    became an opportunity. Each share comes with its count and likely range.

    For now: open leads by status, how many people hold them and the most one person
    holds, the unclaimed leads and how long they have waited, and the leads that are
    overdue, have no next step or are stale by your workspace's own number of days.
    Covers the leads you can see; the others are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsKpisPeriod | Unset):  Default: AnalyticsLeadsKpisPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsKpis]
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
    period: AnalyticsLeadsKpisPeriod | Unset = AnalyticsLeadsKpisPeriod.YTD,
) -> AnalyticsLeadsKpis | None:
    """Analytics Leads Kpis

     The key figures on leads. For the period: the leads first contacted and the share
    of them that replied, the touches logged, and how the leads closed in the period
    ended: as an opportunity, disqualified or do not contact, with the share that
    became an opportunity. Each share comes with its count and likely range.

    For now: open leads by status, how many people hold them and the most one person
    holds, the unclaimed leads and how long they have waited, and the leads that are
    overdue, have no next step or are stale by your workspace's own number of days.
    Covers the leads you can see; the others are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsKpisPeriod | Unset):  Default: AnalyticsLeadsKpisPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsKpis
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
    period: AnalyticsLeadsKpisPeriod | Unset = AnalyticsLeadsKpisPeriod.YTD,
) -> Response[AnalyticsLeadsKpis]:
    """Analytics Leads Kpis

     The key figures on leads. For the period: the leads first contacted and the share
    of them that replied, the touches logged, and how the leads closed in the period
    ended: as an opportunity, disqualified or do not contact, with the share that
    became an opportunity. Each share comes with its count and likely range.

    For now: open leads by status, how many people hold them and the most one person
    holds, the unclaimed leads and how long they have waited, and the leads that are
    overdue, have no next step or are stale by your workspace's own number of days.
    Covers the leads you can see; the others are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsKpisPeriod | Unset):  Default: AnalyticsLeadsKpisPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsKpis]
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
    period: AnalyticsLeadsKpisPeriod | Unset = AnalyticsLeadsKpisPeriod.YTD,
) -> AnalyticsLeadsKpis | None:
    """Analytics Leads Kpis

     The key figures on leads. For the period: the leads first contacted and the share
    of them that replied, the touches logged, and how the leads closed in the period
    ended: as an opportunity, disqualified or do not contact, with the share that
    became an opportunity. Each share comes with its count and likely range.

    For now: open leads by status, how many people hold them and the most one person
    holds, the unclaimed leads and how long they have waited, and the leads that are
    overdue, have no next step or are stale by your workspace's own number of days.
    Covers the leads you can see; the others are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsKpisPeriod | Unset):  Default: AnalyticsLeadsKpisPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsKpis
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
        )
    ).parsed
