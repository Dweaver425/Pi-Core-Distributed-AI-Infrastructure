import unittest
from demo import route, render


class Gateway(unittest.TestCase):
    def test_identity(self):
        for port in range(2201, 2205):
            for a in [True, False]:
                for b in [True, False]:
                    self.assertEqual(route(port, a, b).target, f"node-{port-2200}:22")

    def test_failover_and_return(self):
        states = [route(2201, a, True).owner for a in [True, False, True]]
        self.assertEqual(states, ["A", "B", "A"])

    def test_defect(self):
        self.assertEqual(route(2202, False, True, penalty=20).result, "refused")
        self.assertEqual(route(2202, False, True).result, "connected")

    def test_dual_loss(self):
        r = route(2203, False, False)
        self.assertEqual((r.owner, r.result), ("A", "refused"))

    def test_no_substitution(self):
        self.assertEqual(route(2204, True, True, False).result, "target down")

    def test_out_of_range(self):
        for port in (22, 2200, 2205, 8990):
            with self.assertRaises(ValueError):
                route(port, True, True)

    def test_unknown_health(self):
        with self.assertRaises(ValueError):
            route(2201, None, True)

    def test_html(self):
        self.assertIn("&lt;test&gt;", render(dict(port=2202, events=[["<test>", True, True, True]])))
