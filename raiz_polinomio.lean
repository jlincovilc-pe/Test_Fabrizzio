import Mathlib

namespace RaizPolinomioComplejo

/-- El polinomio p(z) = z² - 3z + (3 + i), considerado sobre los complejos. -/
def p (z : ℂ) : ℂ := z ^ 2 - 3 * z + (3 + Complex.I)

/-- Factorización de p en sus dos factores lineales. -/
theorem factorizacion (z : ℂ) :
    p z = (z - (1 + Complex.I)) * (z - (2 - Complex.I)) := by
  rw [p]
  ring_nf
  rw [Complex.I_sq]
  ring

/-- 1 + i es una raíz exacta de p. -/
theorem raiz_uno : p (1 + Complex.I) = 0 := by
  rw [factorizacion]
  simp

/-- 2 - i es la segunda raíz exacta de p. -/
theorem raiz_dos : p (2 - Complex.I) = 0 := by
  rw [factorizacion]
  simp

/-- El polinomio tiene al menos una raíz compleja. -/
theorem existe_raiz : ∃ z : ℂ, p z = 0 := by
  exact ⟨1 + Complex.I, raiz_uno⟩

end RaizPolinomioComplejo
