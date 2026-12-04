class Auto:
    def __init__(self, znacka, barva, model, cena, rok_vyroby):
        self.znacka = znacka
        self.barva = barva
        self.model = model
        self.cena = cena
        self.rok_vyroby = rok_vyroby
        print("Právě vzniklo nové auto")


    def pozdrav(self):
        print("Ahoj, já jsem", self.znacka, self.model)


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
        self.auta.append(auto)



a1 = Auto("Škoda", "modrá", "Octavia", 350000, 2019)
a2 = Auto("Volkswagen", "bílá", "Golf", 59000, 2005)

c1 = Clovek("Petr Novák", 191, "1.5.1997", "Muž")
c2 = Clovek("Anna Kovářová", 172, "2.8.2001", "Žena")

c1.pridej_auto(a1)
print(len(c1.auta))
print(len(c2.auta))
print(c1.auta[0].znacka)
