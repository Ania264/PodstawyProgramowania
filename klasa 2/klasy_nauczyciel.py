from klasy_czlowiek2 import Czlowiek
class Nauczyciel(Czlowiek):
    def __init__(self, imie, nazwisko, wiek, stopien_awansu, staz_pracy, egzaminator_cke, przedmioty):
        super().__init__(imie, nazwisko, wiek)
        self.stopien_awansu = stopien_awansu
        self.staz_pracy = staz_pracy
        self.egzaminator_cke = egzaminator_cke
        self.przedmioty = []
    def przedstaw_sie(self):
        super().przedstaw_sie()
        print(f"awans: {self.stopien_awansu}, staz: {self.staz_pracy}, cke: {self.egzaminator_cke}, przedmioty: {self.przedmioty}")
    def __eg__(self, other):
        if vars(self) == vars(other):
            return True
        else:
            return False

n2 = Nauczyciel("Tomasz", "Kraczaj", 34, "mianowany", 8, False, ["matematyka", "fizyka", "informatyka"])
n3 = Nauczyciel("Tomasz", "Kraczaj", 34, "mianowany", 8, False, ["matematyka", "fizyka", "informatyka"])
