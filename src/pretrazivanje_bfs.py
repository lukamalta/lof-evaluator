# pretrazivanje_bfs.py
from collections import deque

from pravila_redukcije import susjedi, je_normalni_oblik


def _rekonstruiraj_put(roditelj, akcija, cilj):
    put = []
    x = cilj
    while x is not None:
        put.append((akcija[x], x))
        x = roditelj[x]
    return list(reversed(put))


def bfs_do_normalnog_oblika(pocetni, max_stanja=20000):
    #BFS koji traži najkraći niz koraka do normalnog oblika, vraća listu (opis_koraka, stanje). Prvi element je ("start", pocetni).
    
    red = deque([pocetni])
    roditelj = {pocetni: None}
    akcija = {pocetni: "start"}

    while red:
        trenutno = red.popleft()

        if je_normalni_oblik(trenutno):
            return _rekonstruiraj_put(roditelj, akcija, trenutno)

        for opis, sljedece in susjedi(trenutno):
            if sljedece not in roditelj:
                roditelj[sljedece] = trenutno
                akcija[sljedece] = opis
                red.append(sljedece)

        if len(roditelj) > max_stanja:
            break

    raise RuntimeError("Normalni oblik nije pronađen (previše stanja / limit).")


def bfs_do_cilja(pocetni, cilj, max_stanja=20000):
    #BFS koji traži najkraći niz koraka da se iz pocetnog dođe do tocno ciljnog izraza, korisno za dokaz u primarnoj algebri (A -> ... -> B).
   
    if pocetni == cilj:
        return [("start", pocetni)]

    red = deque([pocetni])
    roditelj = {pocetni: None}
    akcija = {pocetni: "start"}

    while red:
        trenutno = red.popleft()

        for opis, sljedece in susjedi(trenutno):
            if sljedece not in roditelj:
                roditelj[sljedece] = trenutno
                akcija[sljedece] = opis

                if sljedece == cilj:
                    return _rekonstruiraj_put(roditelj, akcija, sljedece)

                red.append(sljedece)

        if len(roditelj) > max_stanja:
            break

    raise RuntimeError("Cilj nije pronađen BFS-om (previše stanja / limit).")
