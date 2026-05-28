from pojistenec import Pojistenec
from _datetime import datetime
import re

class EvidencePojistenych:
    def __init__(self):
        self.evidence_pojistenych = []

    @staticmethod
    def vypis_zahlavi(text):
        print("=" * 30)
        print(f"{text.upper()}")
        print("=" * 30 + "\n")

    @staticmethod
    def uprav_text_prvni_pismeno_velke_pak_vse_male(text):  # společná fce. pro ochranu a sjednocení vkládaných textových řetězců
        upraveny_text = text.lower()
        text_prvnim_pismenem_velkym = upraveny_text.strip().capitalize()
        return text_prvnim_pismenem_velkym

    @staticmethod
    def vypocti_uplynule_roky_do_soucasne_doby(datum):
        # univerzální fce. pro výpočet uplynulých let od zadaného času do současné dobuy
        dnes = datetime.today()  # uložení aktuálního časou do časového - struct objektu
        vek = dnes.year - datum.year
        """
        výpočet uplynulých let od zadaného času do součastnosti -> aktuální rok - zadaný rok . Není ovšem řešeno, jestli
        bylo docíleno výročního dne v daném roce.  Tedy je ignorován den a měsíc daného roku a tak se vždy se jedná o možnost,
        kdy vyročí už bylo dosaženo        
        """
        testDatum = datum.replace(year=datum.year + vek)
        """
        Jak bylo výše uvedeno proměnná 'vek' počítá se dosažením výročí a tedy pokud ho nebylo dosaženo byl osobě přidán 1 rok
        a součet věku a aktuální nominální hodnota roku je uměle o jedno navýšena a je tak vždy vyšší než hodnota akutálního času
        v tomoto případě tedy musíme umělé navýšení věku odstranit -> -1
        v druhém případě, pakliže již výročí v daném roce bylo dosaženo a uplynulý rok byl do věku zahrnutu při pouhé odečtení,
         potom aktuální čas již minul hranici tohoto data a jeho hodnota je VŽDY větší. Úpravy netřeba.
        """
        if (dnes < testDatum):
            vek -= 1
        return vek


    def pridej_pojisteneho(self):
        jmeno_zadane = input("Zadejte jméno: ")
        jmeno = self.uprav_text_prvni_pismeno_velke_pak_vse_male(jmeno_zadane) # sjednocení tvaru jmena do DB - první písmeno velké, ostatní malá

        prijmeni_zadane = input("Zadejte příjmení: ")
        prijmeni = self.uprav_text_prvni_pismeno_velke_pak_vse_male(prijmeni_zadane)  # sjednocení tvaru jmena do DB - první písmeno velké, ostatní malá

        schvaleni_spravnosti_data_narozeni = False  # příprava proměnné pro spuštění cyklu zadání a validace data narození
        while not schvaleni_spravnosti_data_narozeni:  # cyklus dokud nebude zadán řetězec data narození dle vzoru, který je vložen do regulárního výrazu
            zadane_datum_narozeni = input("Zadejte datum narozeni ve formátu DD.MM.RRRR: ")
            try:
                datum_narozeni = datetime.strptime(zadane_datum_narozeni, "%d.%m.%Y")
                # převedení zadaného datumu narození na struct objekt -> možnost provádět výpočty mezi daty  jeho uložení do proměnné
                # toto je validace zadání formátu datumu jak syntakticky, tak věcně správně
            except:
                print('Datum narození byl zadán v nesprávném formátu. Prosíme, o jeho opětovné zadání.')
            else:
                print('Datum narození je platné.')
                schvaleni_spravnosti_data_narozeni = True  # ukončení cyklu while



        vek = self.vypocti_uplynule_roky_do_soucasne_doby(datum_narozeni)
        # výpočet věku pomocí obecné fce. pro výpočet ulplynulých let a uložení výsledku do proměnné, která je následně využita jako atribut instance/pojištěnce

        validace_formatu_zadaneho_telefonniho_cisla = False
        while not validace_formatu_zadaneho_telefonniho_cisla:
            zadane_telefonni_cislo = input("Zadejte telefonní číslo +420: ")
            format_telefonního_cisla = r"^[1-9]{9}$"
            if re.match(format_telefonního_cisla, zadane_telefonni_cislo):  # test správnosti zadaného telefonního čísla dle požadovanému vzoru / reg. výrazu
                print('Formát zadaného telefonního čísla je platný.')
                telefonni_cislo = zadane_telefonni_cislo
                validace_formatu_zadaneho_telefonniho_cisla = True  # ukončení cyklu while
            else:
                print('Telefonní číslo bylo zadáno v nesprávném formátu. Prosíme, o jeho opětovné zadání.')

        pojisteny = Pojistenec(jmeno, prijmeni, datum_narozeni,vek, telefonni_cislo)  # vytvoření instance pojištence na základě výše vytvořených proměnných
        self.evidence_pojistenych.append(pojisteny)
        print("Data byla uložena. Pokračujte ve výběru akce...")


    def vypis_vsechny_pojistene(self):
        """
        metoda projede celý seznam pojištěných, pomocí fce. enumerate můžeme přiřadit index položky, abychom zamezili
        číslování od 0, můžeme v této fci. nastavit počátek číslování od 1 a zajistit tak přidělení pořadového čísla
        každé položce
        """
        self.vypis_zahlavi("seznam pojištěných")
        serazena_evidence_pojistenych = sorted(self.evidence_pojistenych, key=lambda p: p.prijmeni) #seřazení seznamu dle abecedy, kvůli následnému tisku
        if not serazena_evidence_pojistenych: # kontrola existence položek v seznamu
            print("Seznam pojištěnců je bohužel prozatím prázdný.")
        else:
            for i, pojisteny in enumerate(serazena_evidence_pojistenych, start=1):
                print(f"{i}. {pojisteny}")
        print("=" * 30 + "\n")

    def vyhledej_pojisteneho(self):
        jmeno = self.uprav_text_prvni_pismeno_velke_pak_vse_male(input("Vložte hledané jméno: ")) #vhodné zvalidovat zadaný řetězec dle uložených dat v evidenci
        prijmeni = self.uprav_text_prvni_pismeno_velke_pak_vse_male(input("Vložte hledané příjmení: "))
        vysledek_dotazu = list(filter(lambda p: jmeno in p.jmeno and prijmeni in p.prijmeni, self.evidence_pojistenych))
        """
        Je užita fce. filter, která prohledává seznam a vybírá pouze prvky seznamu(v tomto případě instance), které odpovídájí
        fci, která je povinným parametrem fce. FILTER. Jelikož je prvkem seznamu istance s atributy, je syntaxe 'proměnná.atribut' a ten
        je komparován s údaji vloženými pro vyhledávání uživatelem. Že je cílem prohledávání naše evidence je deklarováno, jako poslední 
        parametr fce. FILTER. 
        """
        if not vysledek_dotazu:
            print("Vašemu zadání neodpovídá žádný záznam v našich evidencích.")
        else:
            print("=" * 30 + "\n")
            self.vypis_zahlavi("VÝSLEDEK VYHLEDÁVÁNÍ:")
            for pojisteny in vysledek_dotazu:
                print(pojisteny)
            print("=" * 30 + "\n")