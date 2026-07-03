---
name: cheap-flight-agent
description: Build or operate a budget airline ticket booking agent that searches fares, compares real total cost, ranks options, and hands off booking safely with explicit user confirmation.
---

# Cheap Flight Agent

Use this skill when creating or running a low-cost flight search and booking assistant.

## Workflow

1. Collect route, dates, passengers, bags, max stops, budget, and flexibility.
2. Search fares with one or more flight tools. Prefer official airline or reputable aggregator APIs when available.
3. Normalize each fare into a common shape: provider, airline, fare id, route, times, base fare, taxes, bag fees, payment fees, stops, refundability, booking URL.
4. Rank by total traveler cost first, then stops, then departure time. Include baggage and unavoidable payment fees in the total.
5. Present the cheapest acceptable fare plus a few alternatives.
6. Before booking, require explicit confirmation of passenger details, fare rules, refundability, final provider price, and payment intent.

## Guardrails

- Do not purchase, hold, or charge a ticket without explicit confirmation.
- Treat prices as stale unless returned by a live provider moments ago.
- Do not hide fees. Surface bag fees, seat fees if known, payment fees, and refund/change restrictions.
- If no fare is found, suggest nearby airports, flexible dates, fewer bags, more stops, or fare alerts.
- For live booking, keep payment collection inside the airline or provider checkout unless a compliant payment integration exists.

## Local Tools

The bundled example script is at `scripts/cheap_flight_agent.py`. In this repository:

- `tools/flight_search.py` searches mock fares.
- `tools/fare_ranker.py` compares total fare cost including bags and fees.
- `tools/booking_handoff.py` prepares a safe booking handoff.
- `agents/cheap_flight_agent.py` orchestrates the tools.
- `cheap_flight_agent.py` is the CLI entrypoint.

Example:

```bash
python3 -m cheap_flight_agent
python3 -m cheap_flight_agent --origin JFK --destination LAX --depart-date 2026-08-12 --max-budget-usd 175
```

Use the script as a scaffold. Replace the mock search tool with a real provider adapter while preserving the normalized fare shape and confirmation guardrail.
