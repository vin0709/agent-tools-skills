from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class SearchRequest:
    origin: str
    destination: str
    depart_date: date
    return_date: date | None = None
    adults: int = 1
    max_stops: int = 1
    cabin_bag: bool = True
    checked_bag: bool = False
    max_budget_usd: int | None = None


@dataclass(frozen=True)
class FlightOption:
    provider: str
    airline: str
    fare_id: str
    origin: str
    destination: str
    depart_at: str
    arrive_at: str
    base_fare_usd: int
    taxes_usd: int
    cabin_bag_usd: int
    checked_bag_usd: int
    payment_fee_usd: int
    stops: int
    booking_url: str
    refundable: bool = False

    def total_usd(self, request: SearchRequest) -> int:
        bag_total = 0
        if request.cabin_bag:
            bag_total += self.cabin_bag_usd
        if request.checked_bag:
            bag_total += self.checked_bag_usd
        return self.base_fare_usd + self.taxes_usd + self.payment_fee_usd + bag_total
