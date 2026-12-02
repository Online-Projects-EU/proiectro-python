from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_leads_yield import AnalyticsLeadsYield
from ...models.analytics_leads_yield_period import AnalyticsLeadsYieldPeriod
from ...models.analytics_leads_yield_split_by import AnalyticsLeadsYieldSplitBy
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    *,
    period: AnalyticsLeadsYieldPeriod | Unset = AnalyticsLeadsYieldPeriod.YTD,
    split_by: AnalyticsLeadsYieldSplitBy | Unset = AnalyticsLeadsYieldSplitBy.LIST,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    json_split_by: str | Unset = UNSET
    if not isinstance(split_by, Unset):
        json_split_by = split_by.value

    params["split_by"] = json_split_by

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/analytics/leads/yield".format(
            tenant_path=quote(str(tenant_path), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AnalyticsLeadsYield | None:
    if response.status_code == 200:
        response_200 = AnalyticsLeadsYield.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AnalyticsLeadsYield]:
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
    period: AnalyticsLeadsYieldPeriod | Unset = AnalyticsLeadsYieldPeriod.YTD,
    split_by: AnalyticsLeadsYieldSplitBy | Unset = AnalyticsLeadsYieldSplitBy.LIST,
) -> Response[AnalyticsLeadsYield]:
    """Analytics Leads Yield

     What each lead list, or each lead source, produces. Of the leads first contacted
    in the period, shows how many replied, were qualified and became an opportunity.
    A lead counts for a milestone if it ever reached it or anything beyond it, so a
    lead that replied and was later disqualified still counts as replied. Nurturing
    is not a reply: a lead moved there with no answer has only been contacted.

    Where the workspace uses proposals, also shows how many of those leads got a
    proposal and how many were won: the customer the lead was converted into has a
    proposal made since the conversion, and one of those is won.

    Each share is given from the first contacted lead, with its count and likely
    range, and is marked when it is very likely above or below that of all the other
    rows together. Covers the leads you can see; leads nobody has contacted yet are
    in no row and are counted separately.

    Rows by the list a lead was first in stay with that list when the lead is moved
    to another one, for example to the list of the person who claimed it.

    Params:
        split_by: Rows by the list a lead is in now (list), by the list it was first in (first_list) or
    by lead source (source) - default list

    Args:
        tenant_path (str):
        period (AnalyticsLeadsYieldPeriod | Unset):  Default: AnalyticsLeadsYieldPeriod.YTD.
        split_by (AnalyticsLeadsYieldSplitBy | Unset):  Default: AnalyticsLeadsYieldSplitBy.LIST.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsYield]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        period=period,
        split_by=split_by,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsYieldPeriod | Unset = AnalyticsLeadsYieldPeriod.YTD,
    split_by: AnalyticsLeadsYieldSplitBy | Unset = AnalyticsLeadsYieldSplitBy.LIST,
) -> AnalyticsLeadsYield | None:
    """Analytics Leads Yield

     What each lead list, or each lead source, produces. Of the leads first contacted
    in the period, shows how many replied, were qualified and became an opportunity.
    A lead counts for a milestone if it ever reached it or anything beyond it, so a
    lead that replied and was later disqualified still counts as replied. Nurturing
    is not a reply: a lead moved there with no answer has only been contacted.

    Where the workspace uses proposals, also shows how many of those leads got a
    proposal and how many were won: the customer the lead was converted into has a
    proposal made since the conversion, and one of those is won.

    Each share is given from the first contacted lead, with its count and likely
    range, and is marked when it is very likely above or below that of all the other
    rows together. Covers the leads you can see; leads nobody has contacted yet are
    in no row and are counted separately.

    Rows by the list a lead was first in stay with that list when the lead is moved
    to another one, for example to the list of the person who claimed it.

    Params:
        split_by: Rows by the list a lead is in now (list), by the list it was first in (first_list) or
    by lead source (source) - default list

    Args:
        tenant_path (str):
        period (AnalyticsLeadsYieldPeriod | Unset):  Default: AnalyticsLeadsYieldPeriod.YTD.
        split_by (AnalyticsLeadsYieldSplitBy | Unset):  Default: AnalyticsLeadsYieldSplitBy.LIST.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsYield
    """

    return sync_detailed(
        tenant_path=tenant_path,
        client=client,
        period=period,
        split_by=split_by,
    ).parsed


async def asyncio_detailed(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsYieldPeriod | Unset = AnalyticsLeadsYieldPeriod.YTD,
    split_by: AnalyticsLeadsYieldSplitBy | Unset = AnalyticsLeadsYieldSplitBy.LIST,
) -> Response[AnalyticsLeadsYield]:
    """Analytics Leads Yield

     What each lead list, or each lead source, produces. Of the leads first contacted
    in the period, shows how many replied, were qualified and became an opportunity.
    A lead counts for a milestone if it ever reached it or anything beyond it, so a
    lead that replied and was later disqualified still counts as replied. Nurturing
    is not a reply: a lead moved there with no answer has only been contacted.

    Where the workspace uses proposals, also shows how many of those leads got a
    proposal and how many were won: the customer the lead was converted into has a
    proposal made since the conversion, and one of those is won.

    Each share is given from the first contacted lead, with its count and likely
    range, and is marked when it is very likely above or below that of all the other
    rows together. Covers the leads you can see; leads nobody has contacted yet are
    in no row and are counted separately.

    Rows by the list a lead was first in stay with that list when the lead is moved
    to another one, for example to the list of the person who claimed it.

    Params:
        split_by: Rows by the list a lead is in now (list), by the list it was first in (first_list) or
    by lead source (source) - default list

    Args:
        tenant_path (str):
        period (AnalyticsLeadsYieldPeriod | Unset):  Default: AnalyticsLeadsYieldPeriod.YTD.
        split_by (AnalyticsLeadsYieldSplitBy | Unset):  Default: AnalyticsLeadsYieldSplitBy.LIST.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AnalyticsLeadsYield]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        period=period,
        split_by=split_by,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_path: str,
    *,
    client: AuthenticatedClient,
    period: AnalyticsLeadsYieldPeriod | Unset = AnalyticsLeadsYieldPeriod.YTD,
    split_by: AnalyticsLeadsYieldSplitBy | Unset = AnalyticsLeadsYieldSplitBy.LIST,
) -> AnalyticsLeadsYield | None:
    """Analytics Leads Yield

     What each lead list, or each lead source, produces. Of the leads first contacted
    in the period, shows how many replied, were qualified and became an opportunity.
    A lead counts for a milestone if it ever reached it or anything beyond it, so a
    lead that replied and was later disqualified still counts as replied. Nurturing
    is not a reply: a lead moved there with no answer has only been contacted.

    Where the workspace uses proposals, also shows how many of those leads got a
    proposal and how many were won: the customer the lead was converted into has a
    proposal made since the conversion, and one of those is won.

    Each share is given from the first contacted lead, with its count and likely
    range, and is marked when it is very likely above or below that of all the other
    rows together. Covers the leads you can see; leads nobody has contacted yet are
    in no row and are counted separately.

    Rows by the list a lead was first in stay with that list when the lead is moved
    to another one, for example to the list of the person who claimed it.

    Params:
        split_by: Rows by the list a lead is in now (list), by the list it was first in (first_list) or
    by lead source (source) - default list

    Args:
        tenant_path (str):
        period (AnalyticsLeadsYieldPeriod | Unset):  Default: AnalyticsLeadsYieldPeriod.YTD.
        split_by (AnalyticsLeadsYieldSplitBy | Unset):  Default: AnalyticsLeadsYieldSplitBy.LIST.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AnalyticsLeadsYield
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            client=client,
            period=period,
            split_by=split_by,
        )
    ).parsed
