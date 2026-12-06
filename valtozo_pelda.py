# a kovetkezo sorokban a valtozok letrehozasat es sajatossagait gyakoroljuk (ez egy megjegyzes)
korom = 22
# f stringek segitsegevel kiirjuk a valtozo erteket
print(f"A korom: {korom}") # a print fgv kiirja a zárójelben megadott szöveget a konzolra
# mindegyik valtozohoz tartozo adattipus is van, amit a type() fgv segitsegevel tudunk kiirni
print(f"A korom adattipusa: {type(korom)}") 
# mindegyik valtozonak van egy egyeni azonitositoja is, amit a id() fgv segitsegevel tudunk kiirni
print(f"A korom egyedi azonositoja: {id(korom)}")
# uj erteket vesz fel a korom valtozo
korom = 23
print(f"A korom uj erteke: {korom}")
print(f"A korom uj adattipusa: {type(korom)}") 
print(f"A korom uj egyedi azonositoja: {id(korom)}")
# egy hipotetikus kemiai eredmeny 4.65
kemiai_eredmeny = 4.65
print(f"A kemiai eredmeny: {kemiai_eredmeny}")
print(f"A kemiai eredmeny adattipusa: {type(kemiai_eredmeny)}")
# a vegyeszmernoki szakon gyakran nagyon kicsi es nagyon nagy szamokkal is dolgozunk, ezeket a tudomanyos jeloles segitsegevel tudjuk kiirni
kicsi_szam = 4.15e-10
nagy_szam = 1.23e+10
print(f"A kicsi szam: {kicsi_szam}, adattipusa: {type(kicsi_szam)}")
print(f"A nagy szam: {nagy_szam}, adattipusa: {type(nagy_szam)}") 
# lebego pontos szamok (float) adattipusba tartoznak
print(f"---------------------Muveletek szamokkal---------------------")
osszeg = korom + kemiai_eredmeny
print(f"A korom es a kemiai eredmeny osszege: {osszeg}")
kulonbseg = korom - kemiai_eredmeny
print(f"A korom es a kemiai eredmeny kulonbsege: {kulonbseg}")
szorzat = korom * kemiai_eredmeny
print(f"A korom es a kemiai eredmeny szorzata: {szorzat}")
osztas = korom / 2
print(f"A korom fele: {osztas}")
uj_operator = korom//2
print(f"A korom fele (uj operator): {uj_operator}") # az osztas egesz reszre kerekiteset adja vissza
szazalek = korom % 2
print(f"A korom 2-vel osztva hanyadosa: {szazalek}") # a maradekot adja vissza
hatalmas_szam = korom ** 3
print(f"A korom harmadik hatvanya: {hatalmas_szam}") # a hatvanyozast jelenti
print(f"---------------------Uj fejezet: Karaktersorok---------------------")
nevem = "Tamas Tamara"
print(f"A nevem: {nevem}")
print(f"A nevem adattipusa: {type(nevem)}")
print(f"A nevem egyedi azonositoja: {id(nevem)}")
anyukam_neve ='Tamas Andrea'
print(f"A anyukam neve: {anyukam_neve}")
print(f"A anyukam neve adattipusa: {type(anyukam_neve)}")
print(f"A anyukam neve egyedi azonositoja: {id(anyukam_neve)}")
hosszu_karaktersor = """A „Firtos lova” egy helyi legenda szerint a hegy oldalán 
megkövesedett, felnyergelt ló alakú szikla, amely felett a Gondviselés elalvásának 
képe a lelki mélységes fájdalom és a magára hagyatottság érzését fejezi ki."""
print(f"A hosszu karaktersor: {hosszu_karaktersor}")
uj_karaktersor = hosszu_karaktersor + ' Es meg mas erzesek is elmondhatoak a hegyrol.'
print(f"A uj karaktersor: {uj_karaktersor}")

csalad_nevem, kereszt_nevem = nevem.split() 
print(f"A csaladnevem: {csalad_nevem}, a keresztnevem: {kereszt_nevem}")

csalad_nevem_elsobetu = csalad_nevem[0]
print(f"A csaladnevem elso betuje: {csalad_nevem_elsobetu}")

csalad_nevem_vege = csalad_nevem[-1]
print(f"A csaladnevem utolso betuje: {csalad_nevem_vege}")

csalad_nevem_valamelyik = csalad_nevem[-2]
print(f"A csaladnevem valamilyen betuje: {csalad_nevem_valamelyik}")
nevem = 66
print(f"A nevem uj erteke: {nevem}")
print(f"A nevem uj adattipusa: {type(nevem)}")

print(f"-----------------Uj fejezet: Tuple adatszerkezet-----------------")
lottoszamok = (5, 12, 23, 34, 45, 49)
print(f"A lottoszamok: {lottoszamok}")
print(f"A lottoszamok adattipusa: {type(lottoszamok)}")
erdekes_tuple = (5, 7, "Tamas", 3.14, True)
print(f"A erdekes_tuple: {erdekes_tuple}")
print(f"A erdekes_tuple adattipusa: {type(erdekes_tuple)}") 
tuple_elso_ertek = erdekes_tuple[0]
print(f"A tuple elso erteke: {tuple_elso_ertek}")
tuple_utolso_ertek = erdekes_tuple[-1]
print(f"A tuple utolso erteke: {tuple_utolso_ertek}")

# a karaktersor elso betujet helyettesitsuk egy uj ertekkel
# anyukam_neve[0] = 'W' nem egy lehetseges muvelet

# lottoszamok[0] = 4 sem lehetseges mivel a tuple vektor konstans

# len(lottoszamok) # a len() fgv segitsegevel ki tudjuk irni a tuple hosszat
print(f"A lottoszamok hossza: {len(lottoszamok)}")

# kiirjuk a konstans lista ertekeit
for item in lottoszamok:
    print(f"A lottoszamok ertekei: {item}")
    print(f"Az ertekek negyzetei : {item**2}")

bomba_biztos_lottoszamok = 5, 12, 23, 34, 45, 49 #lehet zarojel nelkul is
print(f"A bomba_biztos_lottoszamok: {bomba_biztos_lottoszamok}")
print(f"A bomba_biztos_lottoszamok adattipusa: {type(bomba_biztos_lottoszamok)}")

print(f"-----------------Uj fejezet: Lista adatszerkezet-----------------")
hipotetikus_eredmenyek = [4.65, 3.14, 2.71, 1.41]
print(f"A hipotetikus_eredmenyek: {hipotetikus_eredmenyek}")
print(f"A hipotetikus_eredmenyek adattipusa: {type(hipotetikus_eredmenyek)}")
harmadik_eredmeny = hipotetikus_eredmenyek[2]
print(f"A harmadik eredmeny: {harmadik_eredmeny}")
print(f"A hipotetikus_eredmenyek hossza: {len(hipotetikus_eredmenyek)}")
hipotetikus_eredmenyek[2] = 5
print(f"A hipotetikus_eredmenyek uj ertekei: {hipotetikus_eredmenyek}")

for item in hipotetikus_eredmenyek:
    print(f"A hipotetikus_eredmenyek ertekei: {item + 1}")


hipotetikus_eredmenyek.append(6.28) # igy kell uj erteket adni a lista vegehez
print(f"A hipotetikus_eredmenyek uj ertekei: {hipotetikus_eredmenyek}")


