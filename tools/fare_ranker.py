from __future__ import annotations

from dataclasses import asdict
from typing import Iterable

from models.flight import FlightOption, SearchRequest


def rank_cheapest(request: SearchRequest, options: Iterable[FlightOption]) -> list[dict]:
    """Rank fares by total traveler cost, then stops, then departure time."""
    ranked = sorted(
        options,
        key=lambda option: (
            option.total_usd(request),
            option.stops,
            option.depart_at,
        ),
    )

    results: list[dict] = []
    for option in ranked:
        total = option.total_usd(request) * request.adults
        if request.max_budget_usd is not None and total > request.max_budget_usd:
            continue
        item = asdict(option)
        item["total_usd"] = total
        item["why"] = explain_price(request, option)
        results.append(item)
    return results


def explain_price(request: SearchRequest, option: FlightOption) -> str:
    parts = [
        f"base ${option.base_fare_usd}",
        f"taxes ${option.taxes_usd}",
        f"payment ${option.payment_fee_usd}",
    ]
    if request.cabin_bag:
        parts.append(f"cabin bag ${option.cabin_bag_usd}")
    if request.checked_bag:
        parts.append(f"checked bag ${option.checked_bag_usd}")
    return ", ".join(parts)
