def matrix_multiply(A, B):
    """Multiplies two matrices A and B."""
    result = [[0 for _ in range(len(B[0]))] for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

def format_data(data):
    """Formats data for output or further processing."""
    return [round(d, 6) for d in data]

def load_xyz(file_path):
    """Loads molecular geometry from an XYZ file."""
    with open(file_path, 'r') as file:
        lines = file.readlines()
    atoms = []
    for line in lines[2:]:  # Skip the first two lines
        parts = line.split()
        atoms.append((parts[0], list(map(float, parts[1:4]))))  # Atom type and coordinates
    return atoms