"""Ideal states, ordering, global phase, diagram identity, deterministic export."""
import importlib.util
import os
from pathlib import Path
import tempfile
import unittest
import numpy as np
from qiskit.quantum_info import Statevector

SCRIPT = Path(__file__).resolve().parents[1]/'paper/figures/circuit_illustration.py'
spec = importlib.util.spec_from_file_location('circuit_illustration', SCRIPT)
illustration = importlib.util.module_from_spec(spec)
spec.loader.exec_module(illustration)


class CircuitIllustration(unittest.TestCase):
    def test_ideal_states_and_pairwise_nonequivalence(self):
        self.assertEqual(illustration.verify()['status'], 'PASS')
        states = {k: Statevector.from_instruction(v) for k, v in illustration.circuits().items()}
        # Distinguish a true relative-phase change from harmless global phase.
        self.assertTrue(states['A'].equiv(Statevector(-states['A'].data)))
        self.assertFalse(states['A'].equiv(states['C']))
        np.testing.assert_allclose(states['B'].probabilities(), [.5, .5, 0, 0], atol=1e-12)

    def test_gate_operands_and_order(self):
        expected = {'A': [('h', [0]), ('cx', [0, 1])],
                    'B': [('h', [0]), ('cx', [1, 0])],
                    'C': [('h', [0]), ('cx', [0, 1]), ('z', [0])]}
        for name, qc in illustration.circuits().items():
            actual = [(i.operation.name, [qc.find_bit(q).index for q in i.qubits]) for i in qc.data]
            self.assertEqual(actual, expected[name])

    def test_deterministic_diagrams_and_provenance(self):
        with tempfile.TemporaryDirectory() as tmp:
            first, second = Path(tmp)/'first', Path(tmp)/'second'
            illustration.render(first)
            illustration.render(second)
            self.assertEqual({p.name for p in first.iterdir()}, {
                'circuit_illustration.pdf', 'circuit_illustration.svg',
                'circuit_illustration.png', 'circuit_illustration.provenance.json'})
            for path in first.iterdir():
                self.assertEqual(path.read_bytes(), (second/path.name).read_bytes(), path.name)
