# dokazivanje_bfs.py
from collections import deque
from dataclasses import dataclass

from pravila_redukcije import susjedi_algebre as susjedi


@dataclass(frozen=True)
class StanjeFormule:
    lijevo: object
    desno: object


def bfs_do_dokaza(pocetno, max_koraka=5000):
    """ BFS koji traži najkraći niz transformacija da lijevo == desno. Vraća listu (opis_koraka, stanje). Prvi element je ("start", pocetno).
    """
    red = deque([pocetno])
    roditelj = {pocetno: None}
    akcija = {pocetno: "start"}

    while red:
        trenutno = red.popleft()

        if trenutno.lijevo == trenutno.desno:
            # rekonstrukcija puta
            put = []
            x = trenutno
            while x is not None:
                put.append((akcija[x], x))
                x = roditelj[x]
            return list(reversed(put))

        # Susjedi: primijenjuje jedno pravilo na lijevoj ili desnoj strani
        for opis, noviL in susjedi(trenutno.lijevo):
            slj = StanjeFormule(noviL, trenutno.desno)
            if slj not in roditelj:
                roditelj[slj] = trenutno
                akcija[slj] = f"L: {opis}"
                red.append(slj)

        for opis, noviD in susjedi(trenutno.desno):
            slj = StanjeFormule(trenutno.lijevo, noviD)
            if slj not in roditelj:
                roditelj[slj] = trenutno
                akcija[slj] = f"R: {opis}"
                red.append(slj)

        if len(roditelj) > max_koraka:
            break

    raise RuntimeError("Dokaz nije pronađen u zadanom limitu pretraživanja.")
