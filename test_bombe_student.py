import unittest
from bombe_starter_simplified import (
    crib_alignments,
    CribMenu,
    BombeSimulator,
    CandidateChecker,
)
from enigma_starter_simplified import ALPHABET, make_machine

ORDER = ("I", "II", "III")


class TestBombeStudent(unittest.TestCase):
    def test_invalid_crib_and_too_long_crib(self):
        with self.assertRaises(ValueError):
            BombeSimulator("QAXD", "123!")
        with self.assertRaises(ValueError):
            CribMenu("QAXD", "AB", 1)
        self.assertEqual(crib_alignments("AB", "ABCD"), [])

    def test_contradiction_and_pair_limit_rejected(self):
        ct = "ICXMSKDITVZQCTWTMBOYI"
        crib = "CRYPTOGRAPHYANDCODING"
        sim = BombeSimulator(ct, crib)
        menu = sim.menu(0)

        with self.assertRaises(ValueError):
            sim.propagate(menu, ORDER, "ABC", "C", "Z")

        with self.assertRaises(ValueError):
            sim.propagate(menu, ORDER, "ABC", "C", "M", max_pairs=1)

    def test_short_crib_produces_nonunique_candidates(self):
        ct = make_machine(positions="ABC").process_text("HELLO")
        sim = BombeSimulator(ct, "H")
        sample_positions = ["A" + b + c for b in ALPHABET for c in ALPHABET]
        matches = sim.search_no_plugboard(
            orders=[ORDER], offsets=[0], positions=sample_positions
        )
        self.assertGreater(len(matches), 1)
        self.assertIn((ORDER, "ABC", 0), matches)

    def test_checker_rejects_wrong_plugboard_pairs(self):
        ct = "ICXMSKDITVZQCTWTMBOYI"
        crib = "CRYPTOGRAPHYANDCODING"
        checker = CandidateChecker(ct, crib, 0)
        res = checker.check(ORDER, "ABC", ("AZ", "BY"))
        self.assertFalse(res["matches_crib"])


if __name__ == "__main__":
    unittest.main()
