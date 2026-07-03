from __future__ import annotations

from models.flight import FlightOption, SearchRequest


MOCK_FARES: tuple[FlightOption, ...] = (
    FlightOption(
        provider="MockSkyscanner",
        airline="JetLite",
        fare_id="JL-101",
        origin="JFK",
        destination="LAX",
        depart_at="2026-08-12T07:20:00",
        arrive_at="2026-08-12T10:45:00",
        base_fare_usd=88,
        taxes_usd=41,
        cabin_bag_usd=34,
        checked_bag_usd=59,
        payment_fee_usd=8,
        stops=0,
        booking_url="https://example.com/book/JL-101",
    ),
    FlightOption(
        provider="MockKiwi",
        airline="BudgetHop",
        fare_id="BH-440",
        origin="JFK",
        destination="LAX",
        depart_at="2026-08-12T13:35:00",
        arrive_at="2026-08-12T19:05:00",
        base_fare_usd=65,
        taxes_usd=39,
        cabin_bag_usd=45,
        checked_bag_usd=72,
        payment_fee_usd=12,
        stops=1,
        booking_url="https://example.com/book/BH-440",
    ),
    FlightOption(
        provider="MockDirect",
        airline="Pacific Air",
        fare_id="PA-870",
        origin="JFK",
        destination="LAX",
        depart_at="2026-08-12T09:10:00",
        arrive_at="2026-08-12T12:25:00",
        base_fare_usd=118,
        taxes_usd=40,
        cabin_bag_usd=0,
        checked_bag_usd=40,
        payment_fee_usd=0,
        stops=0,
        booking_url="https://example.com/book/PA-870",
        refundable=True,
    ),
    FlightOption(
        provider="MockSkyscanner",
        airline="JetLite",
        fare_id="JL-202",
        origin="SFO",
        destination="LAS",
        depart_at="2026-07-18T15:10:00",
        arrive_at="2026-07-18T16:45:00",
        base_fare_usd=38,
        taxes_usd=27,
        cabin_bag_usd=32,
        checked_bag_usd=52,
        payment_fee_usd=6,
        stops=0,
        booking_url="https://example.com/book/JL-202",
    ),
)


def search_flights(request: SearchRequest) -> list[FlightOption]:
    """Return fares matching route, date, and stop constraints."""
    depart_day = request.depart_date.isoformat()
    return [
        fare
        for fare in MOCK_FARES
        if fare.origin == request.origin.upper()
        and fare.destination == request.destination.upper()
        and fare.depart_at.startswith(depart_day)
        and fare.stops <= request.max_stops
    ]
