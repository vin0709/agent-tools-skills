from datetime import date
from unittest import TestCase

from agents.cheap_flight_agent import run_agent
from cheap_flight_agent import build_parser
from models.flight import SearchRequest
from tools.fare_ranker import rank_cheapest
from tools.flight_search import search_flights


class CheapFlightAgentTests(TestCase):
    def test_cli_arguments_have_demo_defaults(self):
        args = build_parser().parse_args([])

        self.assertEqual(args.origin, "JFK")
        self.assertEqual(args.destination, "LAX")
        self.assertEqual(args.depart_date, date(2026, 8, 12))
        self.assertEqual(args.adults, 1)
        self.assertEqual(args.max_stops, 1)
        self.assertEqual(args.max_budget_usd, 175)

    def test_ranks_by_real_total_including_bags_and_fees(self):
        request = SearchRequest(
            origin="JFK",
            destination="LAX",
            depart_date=date(2026, 8, 12),
            cabin_bag=True,
            checked_bag=False,
        )

        ranked = rank_cheapest(request, search_flights(request))

        self.assertEqual(ranked[0]["fare_id"], "PA-870")
        self.assertEqual(ranked[0]["total_usd"], 158)
        self.assertIn("cabin bag $0", ranked[0]["why"])

    def test_budget_filter_removes_expensive_results(self):
        request = SearchRequest(
            origin="JFK",
            destination="LAX",
            depart_date=date(2026, 8, 12),
            cabin_bag=False,
            max_budget_usd=150,
        )

        result = run_agent(request)

        self.assertEqual(result["status"], "fare_found")
        self.assertEqual(result["best"]["fare_id"], "BH-440")
        self.assertEqual(result["best"]["total_usd"], 116)

    def test_booking_requires_explicit_confirmation(self):
        request = SearchRequest(
            origin="SFO",
            destination="LAS",
            depart_date=date(2026, 7, 18),
        )

        result = run_agent(request)

        self.assertEqual(result["handoff"]["status"], "needs_confirmation")
        self.assertIn("booking_url", result["handoff"])
