from __future__ import annotations

from models.flight import SearchRequest


def booking_handoff(request: SearchRequest, fare: dict, confirm_booking: bool) -> dict:
    """Prepare purchase details; never charge without explicit confirmation."""
    if not confirm_booking:
        return {
            "status": "needs_confirmation",
            "message": "Review fare rules and passenger details before purchase.",
            "booking_url": fare["booking_url"],
            "fare_id": fare["fare_id"],
            "total_usd": fare["total_usd"],
        }

    return {
        "status": "ready_to_book",
        "message": "Confirmation received. Open the provider checkout and verify final price before payment.",
        "booking_url": fare["booking_url"],
        "fare_id": fare["fare_id"],
        "travellers": request.adults,
    }
