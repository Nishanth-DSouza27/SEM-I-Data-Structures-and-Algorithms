import unittest

from app import app
from ds.greedy import activity_selection


class TestActivitySelection(unittest.TestCase):
    def test_empty_requests(self):
        result = activity_selection([])
        self.assertEqual(result['total_scheduled'], 0)
        self.assertEqual(result['selected'], [])
        self.assertEqual(result['rejected'], [])

    def test_non_overlapping_bookings(self):
        requests = [
            {'request_id': 'REQ-1', 'client_name': 'A', 'event_date': '2026-10-01', 'duration_days': 2, 'end_date': '2026-10-03'},
            {'request_id': 'REQ-2', 'client_name': 'B', 'event_date': '2026-10-03', 'duration_days': 2, 'end_date': '2026-10-05'},
            {'request_id': 'REQ-3', 'client_name': 'C', 'event_date': '2026-10-06', 'duration_days': 1, 'end_date': '2026-10-07'},
        ]
        result = activity_selection(requests)
        self.assertEqual(result['total_scheduled'], 3)
        self.assertEqual(result['rejected'], [])
        self.assertEqual(
            [request['request_id'] for request in result['selected']],
            ['REQ-1', 'REQ-2', 'REQ-3']
        )

    def test_earliest_finish_resolves_conflicts(self):
        requests = [
            {'request_id': 'REQ-101', 'client_name': 'Alpha', 'event_date': '2026-10-18', 'duration_days': 3, 'end_date': '2026-10-21'},
            {'request_id': 'REQ-102', 'client_name': 'Beta', 'event_date': '2026-10-19', 'duration_days': 1, 'end_date': '2026-10-20'},
            {'request_id': 'REQ-103', 'client_name': 'Gamma', 'event_date': '2026-10-20', 'duration_days': 2, 'end_date': '2026-10-22'},
            {'request_id': 'REQ-104', 'client_name': 'Delta', 'event_date': '2026-10-21', 'duration_days': 3, 'end_date': '2026-10-24'},
        ]
        result = activity_selection(requests)

        self.assertEqual(
            [request['request_id'] for request in result['selected']],
            ['REQ-102', 'REQ-103']
        )
        self.assertEqual(
            [request['request_id'] for request in result['rejected']],
            ['REQ-101', 'REQ-104']
        )
        self.assertTrue(all('Conflict' in request['conflict_reason'] for request in result['rejected']))


class TestFlaskGreedyRoutes(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_get_greedy_page_only_shows_activity_selection(self):
        response = self.client.get('/greedy')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("1. Activity Selection: Resolving Booking Conflicts", html)
        self.assertNotIn("Kruskal", html)
        self.assertNotIn("Dijkstra", html)

    def test_post_greedy_activity(self):
        response = self.client.post('/greedy/activity', data={
            'client_name': 'Test Couple',
            'event_type': 'Traditional Ceremony',
            'event_date': '2026-10-27',
            'duration_days': '2'
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn("Activity Selection evaluated", response.get_data(as_text=True))

    def test_removed_greedy_routes(self):
        self.assertEqual(self.client.post('/greedy/mst').status_code, 404)
        self.assertEqual(self.client.post('/greedy/dijkstra').status_code, 404)


if __name__ == '__main__':
    unittest.main()
