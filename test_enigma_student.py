import unittest
from enigma import ROTOR_SPECS, Plugboard, Rotor, make_machine


class TestEnigmaStudent(unittest.TestCase):
    def test_invalid_plugboard_pairs(self):
        with self.assertRaises(ValueError):
            Plugboard(("AB", "BC"))
        with self.assertRaises(ValueError):
            Plugboard(("AA",))

    def test_invalid_rotor_position(self):
        rotor = Rotor("I", ROTOR_SPECS["I"][0], "Q", "A")
        with self.assertRaises(ValueError):
            rotor.position = "1"

    def test_rotor_forward_backward_inverse(self):
        rotor = Rotor("II", ROTOR_SPECS["II"][0], "E", "M")
        for i in range(26):
            self.assertEqual(rotor.backward(rotor.forward(i)), i)

    def test_double_stepping(self):
        machine = make_machine(positions="ADU")
        steps = []
        for _ in range(3):
            machine.encipher_letter("A")
            steps.append(machine.positions)
        self.assertEqual(steps, ["ADV", "AEW", "BFX"])

    def test_nonletters_ignored_without_stepping(self):
        machine = make_machine(positions="AAA")
        self.assertEqual(machine.process_text("123 !@#"), "")
        self.assertEqual(machine.positions, "AAA")

    def test_round_trip_and_reference_vector(self):
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        cipher = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(cipher), "ATTACK")


if __name__ == "__main__":
    unittest.main()
