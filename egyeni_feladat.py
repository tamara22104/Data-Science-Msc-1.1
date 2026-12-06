import numpy as np
ertek = np.arange(0, 6, 0.1)
print(f"Valtozo tipusa: {type(ertek)}")

ertek_lista = ertek.tolist() # valtozohoz tartozo fgv 
print(f"Lista ertekei: {ertek_lista}")
print(f"Lista tipusa: {type(ertek_lista)}")