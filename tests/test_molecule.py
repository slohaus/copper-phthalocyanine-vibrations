import unittest
from src.molecule import Molecule

class TestMolecule(unittest.TestCase):

    def setUp(self):
        self.molecule = Molecule()

    def test_load_geometry(self):
        self.molecule.load_geometry('data/geometries/cupc_optimized.xyz')
        self.assertIsNotNone(self.molecule.geometry)
        self.assertEqual(len(self.molecule.geometry), expected_number_of_atoms)  # Replace with actual expected value

    def test_calculate_properties(self):
        self.molecule.load_geometry('data/geometries/cupc_optimized.xyz')
        properties = self.molecule.calculate_properties()
        self.assertIn('property_name', properties)  # Replace with actual property name
        self.assertGreater(properties['property_name'], 0)  # Replace with actual condition

if __name__ == '__main__':
    unittest.main()