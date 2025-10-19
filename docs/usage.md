# Usage Instructions for Copper Phthalocyanine Vibrations

This document provides usage instructions for the Copper Phthalocyanine Vibrations project. It outlines how to set up the environment, run the calculations, and interpret the results.

## Installation

To get started, clone the repository and install the required dependencies:

```bash
git clone https://github.com/yourusername/copper-phthalocyanine-vibrations.git
cd copper-phthalocyanine-vibrations
pip install -r requirements.txt
```

## Usage

### Loading a Molecule

To load the copper phthalocyanine molecule, you can use the `Molecule` class from the `molecule` module. Here’s an example:

```python
from src.molecule import Molecule

# Load the molecule from the XYZ file
molecule = Molecule('data/geometries/cupc_optimized.xyz')
```

### Calculating Vibrations

Once the molecule is loaded, you can calculate its vibrations using the `Vibrations` class:

```python
from src.vibrations import Vibrations

# Create a Vibrations object
vibrations = Vibrations(molecule)

# Compute normal modes and frequencies
normal_modes, frequencies = vibrations.calculate_vibrations()

# Print the results
print("Frequencies:", frequencies)
```

### Example Script

For a complete example, refer to the `examples/simple_calculation.py` script, which demonstrates the entire process from loading the molecule to calculating and displaying the vibrations.

## Conclusion

This project allows for the calculation of molecular vibrations of copper phthalocyanine. For further details, please refer to the API documentation in `docs/api.md`. If you encounter any issues or have questions, feel free to open an issue in the repository.