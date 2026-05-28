from evidence import EvidencePojistenych

class UzivatelskeRozhrani:

    def __init__(self):
        self.evidence_pojistenych = EvidencePojistenych()

    def  volba_nabidky_funkci_evidence(self):
        volba = ""
        while volba != "4":
            EvidencePojistenych.vypis_zahlavi("evidence pojištěných")
            print("""
Vyberte si akci:
1 - Přidat nového pojištěného
2 - Vypsat všechny pojištěné
3 - Vyhledat pojištěného
4 - Konec
        """)
            volba = input().strip()
            match volba:
                case "1":
                    self.evidence_pojistenych.pridej_pojisteneho()
                case "2":
                    self.evidence_pojistenych.vypis_vsechny_pojistene()
                case "3":
                    self.evidence_pojistenych.vyhledej_pojisteneho()
                case "4":
                    print("Děkujeme za využití našeho systému. Přejeme hezký den.")