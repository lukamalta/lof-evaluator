from struktura_izraza import Varijabla, Oznaka, Konkatenacija, normaliziraj_konkatenaciju


# Pomoćna konkatenacija s normalizacijom
def konk(a, b):
    return normaliziraj_konkatenaciju((a, b))


# Zamjena prve pojave targeta u izrazu
def _zamijeni_u_podizrazu(izraz, target, repl):
    if izraz == target:
        return repl

    if isinstance(izraz, Varijabla):
        return None

    if isinstance(izraz, Oznaka):
        novi = _zamijeni_u_podizrazu(izraz.sadrzaj, target, repl)
        return Oznaka(novi) if novi is not None else None

    if isinstance(izraz, Konkatenacija):
        dij = list(izraz.dijelovi)
        for i, dio in enumerate(dij):
            novi_dio = _zamijeni_u_podizrazu(dio, target, repl)
            if novi_dio is not None:
                dij[i] = novi_dio
                return normaliziraj_konkatenaciju(tuple(dij))
        return None

    return None


# Inicijal 1: (AA) -> (A)
def inicijal_1_susjedi(izraz):
    rez = []

    def obilazak(x):
        if isinstance(x, Oznaka) and isinstance(x.sadrzaj, Konkatenacija):
            dij = x.sadrzaj.dijelovi
            if len(dij) == 2 and dij[0] == dij[1]:
                A = dij[0]
                lijevo = x
                desno = Oznaka(A)

                zam = _zamijeni_u_podizrazu(izraz, lijevo, desno)
                if zam is not None:
                    rez.append(("inicijal 1: (AA)->(A)", zam))

        if isinstance(x, Varijabla):
            return
        if isinstance(x, Oznaka):
            obilazak(x.sadrzaj)
        elif isinstance(x, Konkatenacija):
            for d in x.dijelovi:
                obilazak(d)

    obilazak(izraz)
    return rez


# Inicijal 2: (A->B)C -> (AC->BC)
def inicijal_2_susjedi(izraz):
    rez = []

    def obradi_konk(x):
        dij = list(x.dijelovi)
        for i in range(len(dij) - 2):
            first, B, C = dij[i], dij[i + 1], dij[i + 2]
            if isinstance(first, Oznaka):
                A = first.sadrzaj

                AC = konk(A, C)
                BC = konk(B, C)

                zamjena = [Oznaka(AC), BC]
                novi = dij[:i] + zamjena + dij[i + 3:]
                novi_izraz = normaliziraj_konkatenaciju(tuple(novi))

                rez.append(("inicijal 2: (A->B)C -> (AC->BC)", novi_izraz))

    def obilazak(x):
        if isinstance(x, Varijabla):
            return
        if isinstance(x, Oznaka):
            obilazak(x.sadrzaj)
            return
        if isinstance(x, Konkatenacija):
            obradi_konk(x)
            for d in x.dijelovi:
                obilazak(d)

    obilazak(izraz)
    return rez


def inicijali_susjedi(izraz):
    return inicijal_1_susjedi(izraz) + inicijal_2_susjedi(izraz)
