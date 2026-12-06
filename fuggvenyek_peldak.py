# pelda programok kovetkeznek amelyek fuggvenyek letrehozasat es hasznalatat peldazzak

tamara = {
    'nev': 'Tamara',
    'szuletesi_hely': 'Zilah'
}

izabella = {
    'nev': 'Izabella',
    'szuletesi_hely': 'Brasso'
}
# fuggveny ertelmezese 
def erdekes_kiiras(parameter):
    print(f"------------------------")
    print(f"Szuletesi hely: {parameter['szuletesi_hely']}")
    # opcionalis visszteresi ertek a fuggvenybol
    return parameter['nev']


# fuggveny hasznalata, meghivasa 
erdekes_kiiras(tamara)
erdekes_kiiras(izabella)

visszaadott_ertek = erdekes_kiiras(tamara)
print(f"A visszaadott ertek: {visszaadott_ertek}") # a visszaadott ertek a tamara neve lesz

# fuggvenyek ertelmezese hintek segitsegevel 
def erdekes_kiiras_hint(parameter: dict) -> str:
    print(f"------------------------")
    print(f"Szuletesi hely: {parameter['szuletesi_hely']}")
    # opcionalis visszateresi ertek a fuggvenybol
    return parameter['nev']

visszaadott_uj_ertek = erdekes_kiiras_hint(tamara)
print(f"A visszaadott ertek: {visszaadott_uj_ertek}")

