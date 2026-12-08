import numpy as np
from scipy import stats

# ---------- Zadanie 3: regresja liniowa ----------
print("=== Zadanie 3 ===")
n, x_sr, sxx, s = 10, 7, 142, 4.6098
b0, b1, x0 = 80, 4, 9

y0 = b0 + b1 * x0
t = stats.t.ppf(0.975, df=n - 2)
h = 1 / n + (x0 - x_sr) ** 2 / sxx

print(f"Prognoza punktowa: {y0}, t = {t:.4f}")
for nazwa, blad in [("a) przedział ufności", s * np.sqrt(h)),
                    ("b) przedział predykcji", s * np.sqrt(1 + h))]:
    m = t * blad
    print(f"{nazwa}: błąd std = {blad:.4f}, margines = {m:.4f}, "
          f"[{y0 - m:.2f}; {y0 + m:.2f}] tys. $")

input("\nNaciśnij Enter, aby zakończyć program...")