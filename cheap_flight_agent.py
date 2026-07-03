from __future__ import annotations

import argparse
import json
from datetime import date, datetime

from agents.cheap_flight_agent import run_agent
from models.flight import FlightOption, SearchRequest
from tools.booking_handoff import booking_handoff
from tools.fare_ranker import explain_price, rank_cheapest
from tools.flight_search import search_flights

DEFAULT_ORIGIN = "JFK"
DEFAULT_DESTINATION = "LAX"
DEFAULT_DEPART_DATE = date(2026, 8, 12)
DEFAULT_ADULTS = 1
DEFAULT_MAX_STOPS = 1
DEFAULT_MAX_BUDGET_USD = 175

__all__ = [
    "DEFAULT_ADULTS",
    "DEFAULT_DEPART_DATE",
    "DEFAULT_DESTINATION",
    "DEFAULT_MAX_BUDGET_USD",
    "DEFAULT_MAX_STOPS",
    "DEFAULT_ORIGIN",
    "FlightOption",
    "SearchRequest",
    "booking_handoff",
    "explain_price",
    "rank_cheapest",
    "run_agent",
    "search_flights",
]


def parse_date(value: str) -> date:
    return datetime.strptime(value, "%Y-%m-%d").date()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the cheapest matching mock airfare.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--origin", default=DEFAULT_ORIGIN, help="IATA origin airport")
    parser.add_argument("--destination", default=DEFAULT_DESTINATION, help="IATA destination airport")
    parser.add_argument(
        "--depart-date",
        default=DEFAULT_DEPART_DATE,
        type=parse_date,
        help="Departure date in YYYY-MM-DD format",
    )
    parser.add_argument("--return-date", type=parse_date, help="Optional return date in YYYY-MM-DD format")
    parser.add_argument("--adults", type=int, default=DEFAULT_ADULTS, help="Number of adult travelers")
    parser.add_argument("--max-stops", type=int, default=DEFAULT_MAX_STOPS, help="Maximum stops per direction")
    parser.add_argument(
        "--max-budget-usd",
        type=int,
        default=DEFAULT_MAX_BUDGET_USD,
        help="Maximum total budget in USD",
    )
    parser.add_argument("--no-cabin-bag", action="store_true", help="Exclude cabin bag fees from comparison")
    parser.add_argument("--checked-bag", action="store_true", help="Include checked bag fees in comparison")
    parser.add_argument("--confirm-booking", action="store_true", help="Mark booking handoff as explicitly confirmed")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    request = SearchRequest(
        origin=args.origin,
        destination=args.destination,
        depart_date=args.depart_date,
        return_date=args.return_date,
        adults=args.adults,
        max_stops=args.max_stops,
        cabin_bag=not args.no_cabin_bag,
        checked_bag=args.checked_bag,
        max_budget_usd=args.max_budget_usd,
    )
    result = run_agent(request, confirm_booking=args.confirm_booking)
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
