# Write operations for Google Ads MCP server.

from typing import List, Optional
from ads_mcp.coordinator import mcp
import ads_mcp.utils as utils


@mcp.tool()
def update_campaign_status(
    customer_id: str,
    campaign_id: str,
    status: str,
) -> str:
    """Enable, pause, or remove a campaign.

    Args:
        customer_id: The customer ID (no hyphens, e.g. '1234567890')
        campaign_id: The campaign ID to update
        status: One of 'ENABLED', 'PAUSED', or 'REMOVED'
    """
    client = utils.get_googleads_client()
    campaign_service = client.get_service("CampaignService")
    campaign_operation = client.get_type("CampaignOperation")

    campaign = campaign_operation.update
    campaign.resource_name = campaign_service.campaign_path(customer_id, campaign_id)

    status_enum = client.enums.CampaignStatusEnum.CampaignStatus
    if status.upper() == "ENABLED":
        campaign.status = status_enum.ENABLED
    elif status.upper() == "PAUSED":
        campaign.status = status_enum.PAUSED
    elif status.upper() == "REMOVED":
        campaign.status = status_enum.REMOVED
    else:
        return f"Error: Invalid status '{status}'. Must be ENABLED, PAUSED, or REMOVED."

    field_mask = utils.get_googleads_client().get_type("FieldMask")
    field_mask.paths.append("status")
    campaign_operation.update_mask.CopyFrom(field_mask)

    response = campaign_service.mutate_campaigns(
        customer_id=customer_id, operations=[campaign_operation]
    )
    return f"Campaign updated: {response.results[0].resource_name} -> {status.upper()}"


@mcp.tool()
def update_campaign_budget_amount(
    customer_id: str,
    budget_id: str,
    new_daily_budget_micros: int,
) -> str:
    """Update a campaign budget's daily amount.

    Args:
        customer_id: The customer ID (no hyphens)
        budget_id: The campaign budget ID to update
        new_daily_budget_micros: New daily budget in micros (e.g. 50000000 = $50.00)
    """
    client = utils.get_googleads_client()
    budget_service = client.get_service("CampaignBudgetService")
    budget_operation = client.get_type("CampaignBudgetOperation")

    budget = budget_operation.update
    budget.resource_name = budget_service.campaign_budget_path(customer_id, budget_id)
    budget.amount_micros = new_daily_budget_micros

    field_mask = client.get_type("FieldMask")
    field_mask.paths.append("amount_micros")
    budget_operation.update_mask.CopyFrom(field_mask)

    response = budget_service.mutate_campaign_budgets(
        customer_id=customer_id, operations=[budget_operation]
    )
    return f"Budget updated: {response.results[0].resource_name} -> ${new_daily_budget_micros / 1_000_000:.2f}/day"


@mcp.tool()
def update_ad_group_status(
    customer_id: str,
    ad_group_id: str,
    status: str,
) -> str:
    """Enable, pause, or remove an ad group.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID to update
        status: One of 'ENABLED', 'PAUSED', or 'REMOVED'
    """
    client = utils.get_googleads_client()
    ad_group_service = client.get_service("AdGroupService")
    operation = client.get_type("AdGroupOperation")

    ad_group = operation.update
    ad_group.resource_name = ad_group_service.ad_group_path(customer_id, ad_group_id)

    status_enum = client.enums.AdGroupStatusEnum.AdGroupStatus
    if status.upper() == "ENABLED":
        ad_group.status = status_enum.ENABLED
    elif status.upper() == "PAUSED":
        ad_group.status = status_enum.PAUSED
    elif status.upper() == "REMOVED":
        ad_group.status = status_enum.REMOVED
    else:
        return f"Error: Invalid status '{status}'. Must be ENABLED, PAUSED, or REMOVED."

    field_mask = client.get_type("FieldMask")
    field_mask.paths.append("status")
    operation.update_mask.CopyFrom(field_mask)

    response = ad_group_service.mutate_ad_groups(
        customer_id=customer_id, operations=[operation]
    )
    return f"Ad group updated: {response.results[0].resource_name} -> {status.upper()}"


@mcp.tool()
def update_ad_group_ad_status(
    customer_id: str,
    ad_group_id: str,
    ad_id: str,
    status: str,
) -> str:
    """Enable, pause, or remove an ad within an ad group.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID containing the ad
        ad_id: The ad ID to update
        status: One of 'ENABLED', 'PAUSED', or 'REMOVED'
    """
    client = utils.get_googleads_client()
    ad_group_ad_service = client.get_service("AdGroupAdService")
    operation = client.get_type("AdGroupAdOperation")

    ad_group_ad = operation.update
    ad_group_ad.resource_name = ad_group_ad_service.ad_group_ad_path(
        customer_id, ad_group_id, ad_id
    )

    status_enum = client.enums.AdGroupAdStatusEnum.AdGroupAdStatus
    if status.upper() == "ENABLED":
        ad_group_ad.status = status_enum.ENABLED
    elif status.upper() == "PAUSED":
        ad_group_ad.status = status_enum.PAUSED
    elif status.upper() == "REMOVED":
        ad_group_ad.status = status_enum.REMOVED
    else:
        return f"Error: Invalid status '{status}'. Must be ENABLED, PAUSED, or REMOVED."

    field_mask = client.get_type("FieldMask")
    field_mask.paths.append("status")
    operation.update_mask.CopyFrom(field_mask)

    response = ad_group_ad_service.mutate_ad_group_ads(
        customer_id=customer_id, operations=[operation]
    )
    return f"Ad updated: {response.results[0].resource_name} -> {status.upper()}"


@mcp.tool()
def update_keyword_status(
    customer_id: str,
    ad_group_id: str,
    criterion_id: str,
    status: str,
) -> str:
    """Enable, pause, or remove a keyword criterion.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID containing the keyword
        criterion_id: The keyword criterion ID to update
        status: One of 'ENABLED', 'PAUSED', or 'REMOVED'
    """
    client = utils.get_googleads_client()
    criterion_service = client.get_service("AdGroupCriterionService")
    operation = client.get_type("AdGroupCriterionOperation")

    criterion = operation.update
    criterion.resource_name = criterion_service.ad_group_criterion_path(
        customer_id, ad_group_id, criterion_id
    )

    status_enum = client.enums.AdGroupCriterionStatusEnum.AdGroupCriterionStatus
    if status.upper() == "ENABLED":
        criterion.status = status_enum.ENABLED
    elif status.upper() == "PAUSED":
        criterion.status = status_enum.PAUSED
    elif status.upper() == "REMOVED":
        criterion.status = status_enum.REMOVED
    else:
        return f"Error: Invalid status '{status}'. Must be ENABLED, PAUSED, or REMOVED."

    field_mask = client.get_type("FieldMask")
    field_mask.paths.append("status")
    operation.update_mask.CopyFrom(field_mask)

    response = criterion_service.mutate_ad_group_criteria(
        customer_id=customer_id, operations=[operation]
    )
    return f"Keyword updated: {response.results[0].resource_name} -> {status.upper()}"


@mcp.tool()
def create_responsive_search_ad(
    customer_id: str,
    ad_group_id: str,
    headlines: List[str],
    descriptions: List[str],
    final_url: str,
    path1: Optional[str] = None,
    path2: Optional[str] = None,
) -> str:
    """Create a new Responsive Search Ad in an ad group.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID to add the ad to
        headlines: List of 3-15 headlines (max 30 chars each)
        descriptions: List of 2-4 descriptions (max 90 chars each)
        final_url: The landing page URL
        path1: Optional display path part 1 (max 15 chars)
        path2: Optional display path part 2 (max 15 chars)
    """
    if len(headlines) < 3:
        return "Error: Need at least 3 headlines."
    if len(headlines) > 15:
        return "Error: Maximum 15 headlines."
    if len(descriptions) < 2:
        return "Error: Need at least 2 descriptions."
    if len(descriptions) > 4:
        return "Error: Maximum 4 descriptions."

    for i, h in enumerate(headlines):
        if len(h) > 30:
            return f"Error: Headline {i+1} exceeds 30 chars: '{h}' ({len(h)} chars)"
    for i, d in enumerate(descriptions):
        if len(d) > 90:
            return f"Error: Description {i+1} exceeds 90 chars: '{d}' ({len(d)} chars)"

    client = utils.get_googleads_client()
    ad_group_ad_service = client.get_service("AdGroupAdService")
    operation = client.get_type("AdGroupAdOperation")

    ad_group_ad = operation.create
    ad_group_ad.ad_group = client.get_service("AdGroupService").ad_group_path(
        customer_id, ad_group_id
    )
    ad_group_ad.status = client.enums.AdGroupAdStatusEnum.AdGroupAdStatus.PAUSED

    ad = ad_group_ad.ad
    ad.final_urls.append(final_url)

    for headline_text in headlines:
        headline = client.get_type("AdTextAsset")
        headline.text = headline_text
        ad.responsive_search_ad.headlines.append(headline)

    for desc_text in descriptions:
        description = client.get_type("AdTextAsset")
        description.text = desc_text
        ad.responsive_search_ad.descriptions.append(description)

    if path1:
        ad.responsive_search_ad.path1 = path1
    if path2:
        ad.responsive_search_ad.path2 = path2

    response = ad_group_ad_service.mutate_ad_group_ads(
        customer_id=customer_id, operations=[operation]
    )
    return f"Ad created (PAUSED): {response.results[0].resource_name}. Enable it when ready."


@mcp.tool()
def add_negative_keywords(
    customer_id: str,
    ad_group_id: str,
    keywords: List[str],
    match_type: str = "EXACT",
) -> str:
    """Add negative keywords to an ad group to reduce wasted spend.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID
        keywords: List of negative keyword texts
        match_type: One of 'EXACT', 'PHRASE', or 'BROAD' (default EXACT)
    """
    client = utils.get_googleads_client()
    criterion_service = client.get_service("AdGroupCriterionService")

    match_type_enum = client.enums.KeywordMatchTypeEnum.KeywordMatchType
    if match_type.upper() == "EXACT":
        mt = match_type_enum.EXACT
    elif match_type.upper() == "PHRASE":
        mt = match_type_enum.PHRASE
    elif match_type.upper() == "BROAD":
        mt = match_type_enum.BROAD
    else:
        return f"Error: Invalid match_type '{match_type}'. Must be EXACT, PHRASE, or BROAD."

    operations = []
    for kw_text in keywords:
        operation = client.get_type("AdGroupCriterionOperation")
        criterion = operation.create
        criterion.ad_group = client.get_service("AdGroupService").ad_group_path(
            customer_id, ad_group_id
        )
        criterion.negative = True
        criterion.keyword.text = kw_text
        criterion.keyword.match_type = mt
        operations.append(operation)

    response = criterion_service.mutate_ad_group_criteria(
        customer_id=customer_id, operations=operations
    )
    return f"Added {len(response.results)} negative keywords to ad group {ad_group_id}"


@mcp.tool()
def update_keyword_bid(
    customer_id: str,
    ad_group_id: str,
    criterion_id: str,
    bid_micros: int,
) -> str:
    """Update the CPC bid for a keyword.

    Args:
        customer_id: The customer ID (no hyphens)
        ad_group_id: The ad group ID containing the keyword
        criterion_id: The keyword criterion ID
        bid_micros: New CPC bid in micros (e.g. 1500000 = $1.50)
    """
    client = utils.get_googleads_client()
    criterion_service = client.get_service("AdGroupCriterionService")
    operation = client.get_type("AdGroupCriterionOperation")

    criterion = operation.update
    criterion.resource_name = criterion_service.ad_group_criterion_path(
        customer_id, ad_group_id, criterion_id
    )
    criterion.cpc_bid_micros = bid_micros

    field_mask = client.get_type("FieldMask")
    field_mask.paths.append("cpc_bid_micros")
    operation.update_mask.CopyFrom(field_mask)

    response = criterion_service.mutate_ad_group_criteria(
        customer_id=customer_id, operations=[operation]
    )
    return f"Keyword bid updated: {response.results[0].resource_name} -> ${bid_micros / 1_000_000:.2f}"
