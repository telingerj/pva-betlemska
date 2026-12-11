class Auto:
    def __init__(self, znacka, barva, model, cena, rok_vyroby):
        self.znacka = znacka
        self.barva = barva
        self.model = model
        self.cena = cena
        self.rok_vyroby = rok_vyroby
        self.majitel = None
        self.najezd = 0
        print("Právě vzniklo nové auto")


    def pozdrav(self):
        print("Ahoj, já jsem", self.znacka, self.model)


    def pridej_majitele(self, clovek):
        if self.majitel is None:
            self.majitel = clovek
            return True
        return False

    def zmen_majitele(self, clovek):
        self.majitel = clovek


class Clovek:
    def __init__(self, jmeno, vyska, datum_narozeni, pohlavi):
        self.jmeno = jmeno
        self.vyska = vyska
        self.datum_narozeni = datum_narozeni
        self.pohlavi = pohlavi
        self.auta = []
        self.penize = 0
        print("Právě vznikl nový člověk")


    def pridej_auto(self, auto):
        if auto.pridej_majitele(self):
            self.auta.append(auto)
            return True
        return False

    def vlastni_auto(self, auto):
        """
        for a in self.auta:
            if a == auto:
                return True
        return False
        """
        return auto in self.auta


    def je_starsi(self, druhy_clovek):
        datum = self.datum_narozeni.split(".")
        datum_druhy = druhy_clovek.datum_narozeni.split(".")
        for i in range(2, -1, -1):  # kontrolujeme nejdřív rok, pak měsíc a den
            if int(datum[i]) < int(datum_druhy[i]):
                return True
            elif int(datum[i]) > int(datum_druhy[i]):
                return False

        return False


    def jizda(self, auto, vzdalenost):
        if not self.vlastni_auto(auto):
            return  # return, který nic nevrací - používáme k ukončení funkce
        auto.najezd += vzdalenost


    def prodat(self, auto, novy_majitel):
        if novy_majitel.penize < auto.cena:  # kontrola, jestli má zájemce dost peněz
            return False
        if not self.vlastni_auto(auto):  # kontrola, jestli prodejce auto vlastní
            return False
        self.penize += auto.cena
        novy_majitel.penize -= auto.cena
        auto.zmen_majitele(novy_majitel)
        self.auta.remove(auto)
        novy_majitel.auta.append(auto)
        return True


a1 = Auto("Škoda", "modrá", "Octavia", 350000, 2019)
a2 = Auto("Volkswagen", "bílá", "Golf", 59000, 2005)

c1 = Clovek("Petr Novák", 191, "1.5.1997", "Muž")
c2 = Clovek("Anna Kovářová", 172, "2.5.1997", "Žena")

c1.pridej_auto(a1)

c1.jizda(a1, 10)
print(a1.najezd)
c1.jizda(a2, 10)
print(a2.najezd)
"""
print(len(c1.auta))
print(len(c2.auta))
print(c1.auta[0].znacka)
"""