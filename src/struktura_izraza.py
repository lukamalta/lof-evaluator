from dataclasses import dataclass

# Izraz može biti:
# Varijabla -> x, A, foo
# Oznaka (mark) -> (X)
# Konkatenacija više izraza -> X Y Z

@dataclass(frozen=True)
class Varijabla:
    ime: str

@dataclass(frozen=True)
class Oznaka:
    sadrzaj: object

@dataclass(frozen=True)
class Konkatenacija:
    dijelovi: tuple


def prazno():
    return Konkatenacija(())


def je_prazno(izraz):
    return isinstance(izraz, Konkatenacija) and len(izraz.dijelovi) == 0


def normaliziraj_konkatenaciju(dijelovi):
    """
    - uklanja prazne izraze
    - spljostava ugnijezđene konkatenacije
    - ako ostane 0 dijelova -> prazno
    - ako ostane 1 dio -> vrati taj dio, bez konkatenacija omota
    """
    novi = []
    for dio in dijelovi:
        if je_prazno(dio):
            continue
        if isinstance(dio, Konkatenacija):
            novi.extend(dio.dijelovi)
        else:
            novi.append(dio)

    if len(novi) == 0:
        return prazno()
    if len(novi) == 1:
        return novi[0]
    return Konkatenacija(tuple(novi))


def u_string(izraz):
    #Pretvara izraz natrag u tekstualni oblik.
    if isinstance(izraz, Varijabla):
        return izraz.ime
    if isinstance(izraz, Oznaka):
        return "(" + u_string(izraz.sadrzaj) + ")"
    # Konkatenacija
    return "".join(u_string(d) for d in izraz.dijelovi)
