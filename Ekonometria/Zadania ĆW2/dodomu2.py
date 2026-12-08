import numpy as np


def kwartyle(dane):
    # metoda pozycji (n+1)*p, typowa dla podręcznika Andersona i in.
    return np.percentile(dane, [25, 50, 75], method="weibull")


# ---------- Zadanie 5: jakość powietrza ----------
print("\n=== Zadanie 5 ===")
pomona = np.array([28, 42, 58, 48, 45, 55, 60, 49, 50])
q1, _, q3 = kwartyle(pomona)
sr, war, odch = pomona.mean(), pomona.var(ddof=1), pomona.std(ddof=1)

print(f"a) rozstęp = {np.ptp(pomona)}, Q1 = {q1}, Q3 = {q3}, IQR = {q3 - q1}")
print(f"b) wariancja = {war:.2f}, odch. std = {odch:.2f}")
print(f"c) Pomona: średnia = {sr:.2f}, CV = {odch / sr:.2%}")
print(f"   Anaheim: średnia = 48.50, CV = {11.66 / 48.5:.2%}")

# ---------- Zadanie 6: iPady w szkołach ----------
print("\n=== Zadanie 6 ===")
ipady = np.array([15, 22, 12, 21, 26, 18, 42, 29, 64,
                  20, 15, 22, 18, 24, 27, 24, 26, 19])
q1, med, q3 = kwartyle(ipady)
iqr = q3 - q1
dol, gora = q1 - 1.5 * iqr, q3 + 1.5 * iqr
odstajace = np.sort(ipady[(ipady < dol) | (ipady > gora)])

print(f"n = {ipady.size}")
print(f"a) średnia = {ipady.mean():.2f}, mediana = {med}")
print(f"b) Q1 = {q1}, Q3 = {q3}")
print(f"c) rozstęp = {np.ptp(ipady)}, IQR = {iqr}")
print(f"d) wariancja = {ipady.var(ddof=1):.2f}, odch. std = {ipady.std(ddof=1):.2f}")
print(f"e) granice: [{dol}; {gora}], obserwacje odstające: {odstajace.tolist()}")

input("\nNaciśnij Enter, aby zakończyć program...")