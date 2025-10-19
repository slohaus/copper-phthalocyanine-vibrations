from src.molecule import Molecule
from src.vibrations import Vibrations

def main():
    # Load the molecular geometry from the XYZ file
    molecule = Molecule('data/geometries/cupc_optimized.xyz')
    
    # Create a Vibrations object for the molecule
    vibrations = Vibrations(molecule)
    
    # Calculate normal modes and frequencies
    normal_modes, frequencies = vibrations.calculate_vibrations()
    
    # Print the results
    print("Normal Modes:")
    for mode in normal_modes:
        print(mode)
    
    print("\nFrequencies (cm^-1):")
    for freq in frequencies:
        print(freq)

if __name__ == "__main__":
    main()