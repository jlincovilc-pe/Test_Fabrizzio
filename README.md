# Demostración de una raíz de un polinomio complejo

Este proyecto contiene dos demostraciones de que el número complejo

\[
r = 1 + i
\]

es raíz del polinomio

\[
p(z) = z^2 - 3z + (3+i).
\]

El polinomio se factoriza como

\[
p(z) = (z-(1+i))(z-(2-i)),
\]

por lo que sus dos raíces son `1 + i` y `2 - i`.

## Archivos

- `raiz_polinomio.lean`: prueba formal en Lean 4 con Mathlib. Verifica exactamente que `p (1 + i) = 0`, `p (2 - i) = 0` y que existe una raíz.
- `raiz_polinomio.py`: calcula las raíces con la fórmula cuadrática usando `cmath` y comprueba numéricamente los residuos.

## Ejecutar la demostración de Python

```bash
python3 raiz_polinomio.py
```

No requiere paquetes externos. La salida esperada incluye residuos numéricamente cercanos a cero, por ejemplo `0j` o valores del orden de `1e-15`.

## Ejecutar la demostración de Lean

Se necesita Lean 4 y Mathlib. Desde un proyecto Lean que tenga Mathlib disponible, se puede ejecutar:

```bash
lake env lean raiz_polinomio.lean
```

La prueba de Lean no depende de aproximaciones de punto flotante: usa aritmética exacta sobre `ℂ`. El script de Python, en cambio, sirve como comprobación ejecutable y visual de los valores calculados.
