pelda_lista = [10, 8, 5, 2, 23]
print(f"A pelda_lista: {pelda_lista}")
print(f"A pelda_lista adattipusa: {type(pelda_lista)}")
print(f"A pelda_lista hossza: {len(pelda_lista)}")

# ertek beszuras lista vegere
pelda_lista.append(15)
print(f"A pelda_lista uj ertekei: {pelda_lista}")
print(f"A pelda_lista uj hossza: {len(pelda_lista)}")

# ertek kitorlese a lista vegerol
pelda_lista.pop()
print(f"A pelda_lista uj ertekei: {pelda_lista}")
print(f"A pelda_lista uj hossza: {len(pelda_lista)}")

# tetszoleges helyre ertek beszurasa a listaba
pelda_lista.insert(2, 99) # elso helyen az index es masodik helyen az ertek
print(f"A pelda_lista uj ertekei: {pelda_lista}")

# tetszoleges ertek torlese a lista egy tetszoleges pontjarol
pelda_lista.pop(2) # indexre vonatkozik
pelda_lista.remove(8) # ertekre vonatkozik
print(f"A pelda_lista uj ertekei: {pelda_lista}")

# a lista ertekeinek kicserlese
pelda_lista[0] = 1
pelda_lista[1] = 2
pelda_lista[2] = 3
pelda_lista[3] = 4

print(f"A pelda_lista uj ertekei: {pelda_lista}")