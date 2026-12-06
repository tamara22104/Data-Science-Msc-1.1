# a packege hasznalatara irunk pelda sorokat numPy csomag hasznalatara
import numpy as np
szamok = [1, 2, 3.5, -1, 0, 4, 5.6 , 100, -50, 0.5, 2.3, 3.14, -2.71, 10, 20, -30, 40, 50, -60, 70]
print(f"A lista elemeinek osszege: {np.sum(szamok)}")

atlag = np.mean(szamok)
print(f"A lista elemeinek atlaga: {atlag}")

pozitiv_osszeg = 0

for szam in szamok:
    if szam > 0:
        pozitiv_osszeg += szam

print(f"A pozitív számok összege: {pozitiv_osszeg}")