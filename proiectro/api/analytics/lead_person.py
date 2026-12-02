from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.analytics_lead_person import AnalyticsLeadPerson
from ...models.api_response import APIResponse
from ...models.lead_person_period import LeadPersonPeriod
from ...types import UNSET, Response, Unset


def _get_kwargs(
    tenant_path: str,
    member_id: str,
    *,
    period: LeadPersonPeriod | Unset = LeadPersonPeriod.YTD,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_period: str | Unset = UNSET
    if not isinstance(period, Unset):
        json_period = period.value

    params["period"] = json_period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/{tenant_path}/lead_person/{member_id}".format(
            tenant_path=quote(str(tenant_path), safe=""),
            member_id=quote(str(member_id), safe=""),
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
    member_id: str,
    *,
    client: AuthenticatedClient,
    period: LeadPersonPeriod | Unset = LeadPersonPeriod.YTD,
) -> Response[APIResponse | AnalyticsLeadPerson]:
    """Lead Person

     One person's lead figures, reached from the Leads dashboard: the same figures that person
    sees for themselves.

    Covers the leads you can see; the open leads that person holds and the touches they logged
    on leads you may not see are counted separately.

    Args:
        tenant_path (str):
        member_id (str):
        period (LeadPersonPeriod | Unset):  Default: LeadPersonPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIResponse | AnalyticsLeadPerson]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        member_id=member_id,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    tenant_path: str,
    member_id: str,
    *,
    client: AuthenticatedClient,
    period: LeadPersonPeriod | Unset = LeadPersonPeriod.YTD,
) -> APIResponse | AnalyticsLeadPerson | None:
    """Lead Person

     One person's lead figures, reached from the Leads dashboard: the same figures that person
    sees for themselves.

    Covers the leads you can see; the open leads that person holds and the touches they logged
    on leads you may not see are counted separately.

    Args:
        tenant_path (str):
        member_id (str):
        period (LeadPersonPeriod | Unset):  Default: LeadPersonPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIResponse | AnalyticsLeadPerson
    """

    return sync_detailed(
        tenant_path=tenant_path,
        member_id=member_id,
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    tenant_path: str,
    member_id: str,
    *,
    client: AuthenticatedClient,
    period: LeadPersonPeriod | Unset = LeadPersonPeriod.YTD,
) -> Response[APIResponse | AnalyticsLeadPerson]:
    """Lead Person

     One person's lead figures, reached from the Leads dashboard: the same figures that person
    sees for themselves.

    Covers the leads you can see; the open leads that person holds and the touches they logged
    on leads you may not see are counted separately.

    Args:
        tenant_path (str):
        member_id (str):
        period (LeadPersonPeriod | Unset):  Default: LeadPersonPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIResponse | AnalyticsLeadPerson]
    """

    kwargs = _get_kwargs(
        tenant_path=tenant_path,
        member_id=member_id,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    tenant_path: str,
    member_id: str,
    *,
    client: AuthenticatedClient,
    period: LeadPersonPeriod | Unset = LeadPersonPeriod.YTD,
) -> APIResponse | AnalyticsLeadPerson | None:
    """Lead Person

     One person's lead figures, reached from the Leads dashboard: the same figures that person
    sees for themselves.

    Covers the leads you can see; the open leads that person holds and the touches they logged
    on leads you may not see are counted separately.

    Args:
        tenant_path (str):
        member_id (str):
        period (LeadPersonPeriod | Unset):  Default: LeadPersonPeriod.YTD.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIResponse | AnalyticsLeadPerson
    """

    return (
        await asyncio_detailed(
            tenant_path=tenant_path,
            member_id=member_id,
            client=client,
            period=period,
        )
    ).parsed
