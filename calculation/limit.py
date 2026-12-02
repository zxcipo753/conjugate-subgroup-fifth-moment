"""Exact fifth-moment deficit for the six-label finite-field model.

Run with Python 3 and SymPy. All matrix entries, powers and comparisons below
use rational arithmetic. The final decimal is printed only for readability.
"""
from itertools import product
from math import prod
from sympy import Matrix, Rational, diag, trace, zeros

N = 2**16
M = Rational(1, 40)


def states():
    for signs in product((-1, 1), repeat=5):
        cycle = sum(signs[i] * signs[i + 1] for i in range(4)) - signs[4] * signs[0]
        for marker in (-1, 0, 1):
            weight = (
                40 - 4 * cycle if marker == 0
                else 20 + 2 * cycle + marker * sum(signs)
            )
            yield Matrix([1] + [marker * sign for sign in signs]), Rational(weight, 2560)


def deficit():
    distribution = list(states())
    assert all(weight >= 0 for _, weight in distribution)
    assert sum(weight for _, weight in distribution) == 1
    gram = zeros(6)
    for label, weight in distribution:
        alpha = 1 + M**3 * sum(label[1:]) / N
        gram += weight * (label * label.T) / alpha

    b = M**2 / N
    total = trace((gram * diag(1, b, b, b, b, b))**5)
    nonempty = gram[1:, 1:]
    for signs in product((-1, 1), repeat=5):
        if prod(signs) != 1:
            continue
        multiplicity = N * (N - 1) // 16 + (N - 1) * (signs == (1,) * 5)
        block = nonempty * diag(*(b * sign for sign in signs))
        total += multiplicity * trace(block**5)
    return 1 - total


if __name__ == "__main__":
    gap = deficit()
    assert Rational(870156, 10**43) < gap < Rational(870157, 10**43)
    eta = Rational(10**15, 5**128)
    rho = 6 * 33**5 * eta
    finite_error = (32 + 640 * 2**30) * rho
    assert finite_error < Rational(55, 10**56)
    assert gap - finite_error > Rational(87, 10**39)
    print("Exact ideal deficit =", gap)
    print("Ideal deficit (decimal) =", gap.evalf(16))
    print("Finite realization deficit > 8.7e-38")
