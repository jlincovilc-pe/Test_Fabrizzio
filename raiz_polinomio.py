"""Demostración numérica de las raíces de un polinomio complejo.

p(z) = z**2 - 3*z + (3 + 1j)

Sus raíces exactas son 1 + 1j y 2 - 1j.
"""

from __future__ import annotations

import cmath
import math


def polinomio(z: complex) -> complex:
    """Evalúa p(z) = z² - 3z + (3+i)."""
    return z**2 - 3 * z + (3 + 1j)


def raices_por_formula_cuadratica() -> tuple[complex, complex]:
    """Calcula las raíces de az² + bz + c con la fórmula cuadrática."""
    a = 1 + 0j
    b = -3 + 0j
    c = 3 + 1j
    discriminante = b**2 - 4 * a * c
    raiz_discriminante = cmath.sqrt(discriminante)
    return (
        (-b + raiz_discriminante) / (2 * a),
        (-b - raiz_discriminante) / (2 * a),
    )


def main() -> None:
    raices = raices_por_formula_cuadratica()
    print("Raíces calculadas:")

    for raiz in raices:
        residuo = polinomio(raiz)
        print(f"  z = {raiz!r}; p(z) = {residuo!r}")
        if not math.isclose(abs(residuo), 0.0, abs_tol=1e-12):
            raise AssertionError(f"No se verificó la raíz {raiz!r}")

    esperadas = {1 + 1j, 2 - 1j}
    if {complex(round(z.real, 12), round(z.imag, 12)) for z in raices} != esperadas:
        raise AssertionError(f"Raíces inesperadas: {raices!r}")

    print("Verificación numérica correcta: ambos residuos son aproximadamente cero.")


if __name__ == "__main__":
    main()
