class Pojistenec:

    __slots__ = ['jmeno', 'prijmeni', 'datum_narozeni', 'vek', 'telefonni_cislo']
    #ochrana proti zavádění dalších atributů zvenčí

    def __init__(self, jmeno, prijmeni, datum_narozeni,vek, telefonni_cislo):
        self.jmeno = jmeno
        self.prijmeni = prijmeni
        self.datum_narozeni = datum_narozeni
        self.vek = vek
        self.telefonni_cislo = telefonni_cislo

    def __str__(self):
        return f'{self.jmeno} {self.prijmeni}, {self.vek}, telefon: {self.telefonni_cislo}'