from __future__ import annotations

from models.flight import SearchRequest
from tools.booking_handoff import booking_handoff
from tools.fare_ranker import rank_cheapest
from tools.flight_search import search_flights


def run_agent(request: SearchRequest, confirm_booking: bool = False) -> dict:
    """Search, rank, choose, and hand off the cheapest acceptable fare."""
    options = search_flights(request)
    ranked = rank_cheapest(request, options)
    if not ranked:
        return {
            "status": "no_fares",
            "message": "No matching fares found. Try nearby airports, flexible dates, or more stops.",
            "results": [],
        }

    best = ranked[0]
    return {
        "status": "fare_found",
        "best": best,
        "alternatives": ranked[1:4],
        "handoff": booking_handoff(request, best, confirm_booking),
    }
