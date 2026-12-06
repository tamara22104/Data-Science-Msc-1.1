# a dictionary adatszerkezet hasznalatara akarunk egy peldat irni 
enyem_profil = {
    'nevem': 'Tamara', # kulcs: ertek,
    'korom': 33,
    'szuletesi_helyem': 'Zilah',
    'tanulas_helyem': 'Kolozsvar, BBTE, Kemia kar'
}

# egy kulcs erkenek kiirasa 
print(f"Az en nevem: {enyem_profil['nevem']}")

# a kulcs ertekhez valo hozza feres get fuggveny segitsegevel 
print(f"Az en nevem: {enyem_profil.get('nevem')}")
# print(f"A cipo meretem: {enyem_profil.get('cipomeret')}") 

# egy kulcs ertek modositasa
enyem_profil['korom'] = 22
print(f"Az en korom: {enyem_profil['korom']}")

# uj kulcs ertek par hozzaadasa a dictionary-hez
enyem_profil['kedvenc_virag'] = 'tulipan'
print(f"Az en kedvenc viragom: {enyem_profil['kedvenc_virag']}")

#  kulcs ertek par torlese a dictionary-bol
del enyem_profil['tanulas_helyem']
for kulcs, ertek in enyem_profil.items():
    print(f"A kulcs: {kulcs}\naz ertek: {ertek}")
    print(f"--------------------------")
