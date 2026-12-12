
import unittest
from app import merge_sort, parse_input, run_simulation


class TestMergeSort(unittest.TestCase):

    def test_unsorted_data(self):
        stops = [("A", 20), ("B", 50), ("C", 10)]
        expected = [("B", 50), ("A", 20), ("C", 10)]
        self.assertEqual(merge_sort(stops), expected)

    def test_already_sorted(self):
        stops = [("A", 50), ("B", 30), ("C", 10)]
        self.assertEqual(merge_sort(stops), stops)

    def test_reverse_sorted(self):
        stops = [("A", 10), ("B", 30), ("C", 50)]
        expected = [("C", 50), ("B", 30), ("A", 10)]
        self.assertEqual(merge_sort(stops), expected)

    def test_equal_counts(self):
        stops = [("A", 20), ("B", 50), ("C", 20)]
        expected = [("B", 50), ("A", 20), ("C", 20)]
        self.assertEqual(merge_sort(stops), expected)

    def test_single_stop(self):
        stops = [("A", 25)]
        self.assertEqual(merge_sort(stops), stops)

    def test_empty_list(self):
        self.assertEqual(merge_sort([]), [])

    def test_zero_counts(self):
        stops = [("A", 0), ("B", 0), ("C", 0)]
        self.assertEqual(merge_sort(stops), stops)

    def test_against_builtin(self):
        stops = [
            ("A", 15), ("B", 80), ("C", 0),
            ("D", 35), ("E", 15), ("F", 100)
        ]
        expected = sorted(
            stops,
            key=lambda stop: stop[1],
            reverse=True
        )
        self.assertEqual(merge_sort(stops), expected)


class TestInputValidation(unittest.TestCase):

    def test_valid_input(self):
        result = parse_input("Stop A, 25\nStop B, 40")
        self.assertEqual(result, [("Stop A", 25), ("Stop B", 40)])

    def test_negative_count(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A, -10")

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A, hello")

    def test_empty_input(self):
        with self.assertRaises(ValueError):
            parse_input("")

    def test_duplicate_names(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A, 20\nStop A, 30")

    def test_decimal_count(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A, 12.5")

    def test_invalid_format(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A 25")

    def test_missing_name(self):
        with self.assertRaises(ValueError):
            parse_input(", 25")

    def test_excessive_count(self):
        with self.assertRaises(ValueError):
            parse_input("Stop A, 10001")

    def test_too_many_stops(self):
        data = "\n".join(
            f"Stop {i}, 10" for i in range(21)
        )
        with self.assertRaises(ValueError):
            parse_input(data)


class TestSimulation(unittest.TestCase):

    def test_recommendation(self):
        results = list(
            run_simulation("Stop A, 20\nStop B, 50", 0)
        )
        final = results[-1]

        self.assertEqual(
            final[2],
            [[1, "Stop B", 50], [2, "Stop A", 20]]
        )
        self.assertIn("Stop B", final[3])

    def test_no_passengers(self):
        results = list(
            run_simulation("Stop A, 0\nStop B, 0", 0)
        )
        self.assertIn("not needed", results[-1][3])

    def test_tied_recommendation(self):
        results = list(
            run_simulation("Stop A, 50\nStop B, 50", 0)
        )
        self.assertIn(
            "Equal highest crowd counts",
            results[-1][3]
        )

    def test_simulation_error(self):
        results = list(
            run_simulation("Stop A, -10", 0)
        )
        self.assertIn("Input error", results[-1][1])


if __name__ == "__main__":
    unittest.main()
