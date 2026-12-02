from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_leads_discipline import AnalyticsLeadsDiscipline
from ...models.analytics_leads_discipline_period import AnalyticsLeadsDisciplinePeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: AnalyticsLeadsDisciplinePeriod | Unset = AnalyticsLeadsDisciplinePeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/analytics/leads/discipline".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalyticsLeadsDiscipline | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadsDiscipline.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalyticsLeadsDiscipline]:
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
    period: AnalyticsLeadsDisciplinePeriod | Unset = AnalyticsLeadsDisciplinePeriod.YTD,
) -> Response[AnalyticsLeadsDiscipline]:
    """Analytics Leads Discipline

     What waits for attention now among open leads, per person and per list: how many
    are overdue, how many have no next step planned, and how many have gone stale.

    Overdue means the next step was due before today. A lead is stale when its owner
    has held it for your workspace's own number of days, which the answer states, with
    no activity logged on it in that time: a note or a task counts as much as a call.
    A nurtured lead whose next step is ahead is not stale, nor is a lead that came to
    its owner more recently: both are counted separately.
    Covers the leads you can see; the open leads you may not see are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsDisciplinePeriod | Unset):  Default:
            AnalyticsLeadsDisciplinePeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsDiscipline]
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
    period: AnalyticsLeadsDisciplinePeriod | Unset = AnalyticsLeadsDisciplinePeriod.YTD,
) -> AnalyticsLeadsDiscipline | None:
    """Analytics Leads Discipline

     What waits for attention now among open leads, per person and per list: how many
    are overdue, how many have no next step planned, and how many have gone stale.

    Overdue means the next step was due before today. A lead is stale when its owner
    has held it for your workspace's own number of days, which the answer states, with
    no activity logged on it in that time: a note or a task counts as much as a call.
    A nurtured lead whose next step is ahead is not stale, nor is a lead that came to
    its owner more recently: both are counted separately.
    Covers the leads you can see; the open leads you may not see are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsDisciplinePeriod | Unset):  Default:
            AnalyticsLeadsDisciplinePeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsDiscipline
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
    period: AnalyticsLeadsDisciplinePeriod | Unset = AnalyticsLeadsDisciplinePeriod.YTD,
) -> Response[AnalyticsLeadsDiscipline]:
    """Analytics Leads Discipline

     What waits for attention now among open leads, per person and per list: how many
    are overdue, how many have no next step planned, and how many have gone stale.

    Overdue means the next step was due before today. A lead is stale when its owner
    has held it for your workspace's own number of days, which the answer states, with
    no activity logged on it in that time: a note or a task counts as much as a call.
    A nurtured lead whose next step is ahead is not stale, nor is a lead that came to
    its owner more recently: both are counted separately.
    Covers the leads you can see; the open leads you may not see are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsDisciplinePeriod | Unset):  Default:
            AnalyticsLeadsDisciplinePeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsDiscipline]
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
    period: AnalyticsLeadsDisciplinePeriod | Unset = AnalyticsLeadsDisciplinePeriod.YTD,
) -> AnalyticsLeadsDiscipline | None:
    """Analytics Leads Discipline

     What waits for attention now among open leads, per person and per list: how many
    are overdue, how many have no next step planned, and how many have gone stale.

    Overdue means the next step was due before today. A lead is stale when its owner
    has held it for your workspace's own number of days, which the answer states, with
    no activity logged on it in that time: a note or a task counts as much as a call.
    A nurtured lead whose next step is ahead is not stale, nor is a lead that came to
    its owner more recently: both are counted separately.
    Covers the leads you can see; the open leads you may not see are counted separately.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsDisciplinePeriod | Unset):  Default:
            AnalyticsLeadsDisciplinePeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsDiscipline
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
        )
    ).parsed
