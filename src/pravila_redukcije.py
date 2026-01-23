from struktura_izraza import Varijabla, Oznaka, Konkatenacija, normaliziraj_konkatenaciju
from inicijali import inicijali_susjedi


def susjedi(izraz):
    #Vrati listu svih mogućih izraza dobivenih jednom primjenom pravila, svaki element je (opis_koraka, novi_izraz).
    
    rezultati = []

    # Varijabla nema redukcija
    if isinstance(izraz, Varijabla):
        return rezultati

    # --- Pravila na vrhu (root) ---
    if isinstance(izraz, Oznaka):
        # Crossing: ((X)) -> X
        if isinstance(izraz.sadrzaj, Oznaka):
            rezultati.append(("crossing na vrhu", izraz.sadrzaj.sadrzaj))

        # redukcije unutar sadržaja oznake
        for opis, novi_unutra in susjedi(izraz.sadrzaj):
            rezultati.append((f"unutar oznake: {opis}", Oznaka(novi_unutra)))
        return rezultati

    # (ako nije oznaka, onda je konkatenacija)
    dijelovi = list(izraz.dijelovi)

    # Calling: (X)(X) -> (X) (samo ako su susjedni i identicni i Oznaka)
    for i in range(len(dijelovi) - 1):
        a, b = dijelovi[i], dijelovi[i + 1]
        if a == b and isinstance(a, Oznaka):
            novi = dijelovi[:i] + [a] + dijelovi[i + 2 :]
            rezultati.append(
                ("calling (spajanje duplikata)", normaliziraj_konkatenaciju(tuple(novi)))
            )

    # Rekurzija primijenjuje pravila u svakom dijelu konkatenacije
    for i, dio in enumerate(dijelovi):
        for opis, novi_dio in susjedi(dio):
            novi = dijelovi[:i] + [novi_dio] + dijelovi[i + 1 :]
            rezultati.append(
                (f"u konkatenaciji[{i}]: {opis}", normaliziraj_konkatenaciju(tuple(novi)))
            )

    return rezultati


def susjedi_algebre(izraz):
    #Susjedi za primarnu algebru = (calling/crossing) + inicijali (def.30)
    
    return susjedi(izraz) + inicijali_susjedi(izraz)


def je_normalni_oblik(izraz):
    return len(susjedi(izraz)) == 0
