from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_lead_person import AnalyticsLeadPerson
from ...models.api_response import APIResponse
from ...models.my_leads_period import MyLeadsPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: MyLeadsPeriod | Unset = MyLeadsPeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/my_leads".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIResponse | AnalyticsLeadPerson | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadPerson.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = APIResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[APIResponse | AnalyticsLeadPerson]:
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
    period: MyLeadsPeriod | Unset = MyLeadsPeriod.YTD,
) -> Response[APIResponse | AnalyticsLeadPerson]:
    """My Leads

     Your own lead figures: the open leads you hold and how many are overdue, have no next
    step or are stale; the touches you logged in the period, by kind and week by week; how fast
    your leads moved, from claim to first touch and in each status; and how many of the leads you
    first contacted replied, were qualified and became an opportunity. Where the workspace uses
    proposals, also how many of them got a proposal and how many were won. Each figure of the
    period has the period before beside it.

    Every member can open this for themselves; it takes no member id, so it can only ever return
    the caller's own figures. A touch counts for you wherever the lead is now; speed and results
    are those of the leads you hold now.

    Args:
        tenant_path (str):
        period (MyLeadsPeriod | Unset):  Default: MyLeadsPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIResponse | AnalyticsLeadPerson]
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
    period: MyLeadsPeriod | Unset = MyLeadsPeriod.YTD,
) -> APIResponse | AnalyticsLeadPerson | None:
    """My Leads

     Your own lead figures: the open leads you hold and how many are overdue, have no next
    step or are stale; the touches you logged in the period, by kind and week by week; how fast
    your leads moved, from claim to first touch and in each status; and how many of the leads you
    first contacted replied, were qualified and became an opportunity. Where the workspace uses
    proposals, also how many of them got a proposal and how many were won. Each figure of the
    period has the period before beside it.

    Every member can open this for themselves; it takes no member id, so it can only ever return
    the caller's own figures. A touch counts for you wherever the lead is now; speed and results
    are those of the leads you hold now.

    Args:
        tenant_path (str):
        period (MyLeadsPeriod | Unset):  Default: MyLeadsPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIResponse | AnalyticsLeadPerson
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
    period: MyLeadsPeriod | Unset = MyLeadsPeriod.YTD,
) -> Response[APIResponse | AnalyticsLeadPerson]:
    """My Leads

     Your own lead figures: the open leads you hold and how many are overdue, have no next
    step or are stale; the touches you logged in the period, by kind and week by week; how fast
    your leads moved, from claim to first touch and in each status; and how many of the leads you
    first contacted replied, were qualified and became an opportunity. Where the workspace uses
    proposals, also how many of them got a proposal and how many were won. Each figure of the
    period has the period before beside it.

    Every member can open this for themselves; it takes no member id, so it can only ever return
    the caller's own figures. A touch counts for you wherever the lead is now; speed and results
    are those of the leads you hold now.

    Args:
        tenant_path (str):
        period (MyLeadsPeriod | Unset):  Default: MyLeadsPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIResponse | AnalyticsLeadPerson]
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
    period: MyLeadsPeriod | Unset = MyLeadsPeriod.YTD,
) -> APIResponse | AnalyticsLeadPerson | None:
    """My Leads

     Your own lead figures: the open leads you hold and how many are overdue, have no next
    step or are stale; the touches you logged in the period, by kind and week by week; how fast
    your leads moved, from claim to first touch and in each status; and how many of the leads you
    first contacted replied, were qualified and became an opportunity. Where the workspace uses
    proposals, also how many of them got a proposal and how many were won. Each figure of the
    period has the period before beside it.

    Every member can open this for themselves; it takes no member id, so it can only ever return
    the caller's own figures. A touch counts for you wherever the lead is now; speed and results
    are those of the leads you hold now.

    Args:
        tenant_path (str):
        period (MyLeadsPeriod | Unset):  Default: MyLeadsPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIResponse | AnalyticsLeadPerson
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
        )
    ).parsed
