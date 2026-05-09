from qiskit import*
from qiskit.quantum_info import*
import numpy as np

n = input("Enter the number of qubits: ")
n = int(n)

qc = QuantumCircuit(n)

def complete_graph_edges(number_of_nodes):
    edges = []
    for i in range(number_of_nodes):
        for j in range(i + 1, number_of_nodes):
            edges.append((i, j))
    return edges

edges = complete_graph_edges(n)

for i in range(n):
    qc.h(i)

for i, j in edges:
        qc.cz(i, j)

print(qc)

sv = Statevector.from_instruction(qc)

# --------------------------
# Stabilizer expectation values
# --------------------------

# --------------------------
# Build witness operator
# W = I - sum(K_i)
# --------------------------

stabilizers = []

for i in range(n):

    pauli = ['I'] * n

    # X on qubit i
    pauli[n - 1 - i] = 'X'

    # Z on all neighbors
    for j in range(n):
        if j != i:
            pauli[n - 1 - j] = 'Z'

    pauli_string = ''.join(pauli)

    operator = SparsePauliOp(pauli_string)

    stabilizers.append(operator)

# Identity operator
identity = SparsePauliOp('I' * n)

# Construct witness
W = identity

for K in stabilizers:
    W = W - K

# Compute expectation value
witness_value = np.real(sv.expectation_value(W))

print("\nWitness expectation value:")
print("<W> =", witness_value)