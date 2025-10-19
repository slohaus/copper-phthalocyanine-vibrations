import unittest
from src.vibrations import Vibrations
from src.molecule import Molecule

class TestVibrations(unittest.TestCase):

    def setUp(self):
        # Initialize a Molecule instance with test data
        self.molecule = Molecule()
        self.molecule.load_geometry('data/geometries/cupc_optimized.xyz')
        self.vibrations = Vibrations(self.molecule)

    def test_normal_modes(self):
        normal_modes = self.vibrations.compute_normal_modes()
        self.assertIsNotNone(normal_modes)
        self.assertGreater(len(normal_modes), 0)

    def test_frequencies(self):
        frequencies = self.vibrations.compute_frequencies()
        self.assertIsNotNone(frequencies)
        self.assertGreater(len(frequencies), 0)

    def test_vibration_properties(self):
        properties = self.vibrations.calculate_vibration_properties()
        self.assertIn('frequencies', properties)
        self.assertIn('normal_modes', properties)

if __name__ == '__main__':
    unittest.main()