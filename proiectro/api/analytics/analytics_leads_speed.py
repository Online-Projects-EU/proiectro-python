from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_leads_speed import AnalyticsLeadsSpeed
from ...models.analytics_leads_speed_period import AnalyticsLeadsSpeedPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: AnalyticsLeadsSpeedPeriod | Unset = AnalyticsLeadsSpeedPeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/analytics/leads/speed".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalyticsLeadsSpeed | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadsSpeed.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalyticsLeadsSpeed]:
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
    period: AnalyticsLeadsSpeedPeriod | Unset = AnalyticsLeadsSpeedPeriod.YTD,
) -> Response[AnalyticsLeadsSpeed]:
    """Analytics Leads Speed

     How fast leads move: the hours from a claim to its owner's first touch, per person;
    the days a lead waited with no owner before its current owner claimed it, per the
    first list it was in; the days leads spent in each status; and the days from first
    contact to opportunity.

    Each figure gives the middle case and the time nine in ten did not exceed, with
    the number of cases behind it. A lead belongs to the period by when the step
    ended. A lead waits from the day it is left with no owner, on arriving or on
    release. One that had its owner from the start, or came from another owner, never
    waited: it is in no wait and is counted separately, as are leads claimed with no
    touch since, owned leads with no recorded claim time, and leads you may not see.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsSpeedPeriod | Unset):  Default: AnalyticsLeadsSpeedPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsSpeed]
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
    period: AnalyticsLeadsSpeedPeriod | Unset = AnalyticsLeadsSpeedPeriod.YTD,
) -> AnalyticsLeadsSpeed | None:
    """Analytics Leads Speed

     How fast leads move: the hours from a claim to its owner's first touch, per person;
    the days a lead waited with no owner before its current owner claimed it, per the
    first list it was in; the days leads spent in each status; and the days from first
    contact to opportunity.

    Each figure gives the middle case and the time nine in ten did not exceed, with
    the number of cases behind it. A lead belongs to the period by when the step
    ended. A lead waits from the day it is left with no owner, on arriving or on
    release. One that had its owner from the start, or came from another owner, never
    waited: it is in no wait and is counted separately, as are leads claimed with no
    touch since, owned leads with no recorded claim time, and leads you may not see.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsSpeedPeriod | Unset):  Default: AnalyticsLeadsSpeedPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsSpeed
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
    period: AnalyticsLeadsSpeedPeriod | Unset = AnalyticsLeadsSpeedPeriod.YTD,
) -> Response[AnalyticsLeadsSpeed]:
    """Analytics Leads Speed

     How fast leads move: the hours from a claim to its owner's first touch, per person;
    the days a lead waited with no owner before its current owner claimed it, per the
    first list it was in; the days leads spent in each status; and the days from first
    contact to opportunity.

    Each figure gives the middle case and the time nine in ten did not exceed, with
    the number of cases behind it. A lead belongs to the period by when the step
    ended. A lead waits from the day it is left with no owner, on arriving or on
    release. One that had its owner from the start, or came from another owner, never
    waited: it is in no wait and is counted separately, as are leads claimed with no
    touch since, owned leads with no recorded claim time, and leads you may not see.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsSpeedPeriod | Unset):  Default: AnalyticsLeadsSpeedPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsSpeed]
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
    period: AnalyticsLeadsSpeedPeriod | Unset = AnalyticsLeadsSpeedPeriod.YTD,
) -> AnalyticsLeadsSpeed | None:
    """Analytics Leads Speed

     How fast leads move: the hours from a claim to its owner's first touch, per person;
    the days a lead waited with no owner before its current owner claimed it, per the
    first list it was in; the days leads spent in each status; and the days from first
    contact to opportunity.

    Each figure gives the middle case and the time nine in ten did not exceed, with
    the number of cases behind it. A lead belongs to the period by when the step
    ended. A lead waits from the day it is left with no owner, on arriving or on
    release. One that had its owner from the start, or came from another owner, never
    waited: it is in no wait and is counted separately, as are leads claimed with no
    touch since, owned leads with no recorded claim time, and leads you may not see.

    Args:
        tenant_path (str):
        period (AnalyticsLeadsSpeedPeriod | Unset):  Default: AnalyticsLeadsSpeedPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsSpeed
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
        )
    ).parsed
