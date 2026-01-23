from struktura_izraza import Varijabla, Oznaka, prazno, normaliziraj_konkatenaciju


class GreskaParsiranja(Exception):
    pass


# Tokenizacija: maknem razmake i pretvorim tekst u listu tokena: (, ), = i slova (varijable)
def tokeniziraj(tekst):
    tekst = tekst.replace(" ", "")
    if tekst == "":
        raise GreskaParsiranja("Prazan ulaz.")

    tokeni = []
    i = 0
    while i < len(tekst):
        c = tekst[i]

        if c in "()=":
            tokeni.append(c)
            i += 1
            continue

        if c.isalpha():
            tokeni.append(c)
            i += 1
            continue

        raise GreskaParsiranja(f"Nedozvoljen znak: {c}")

    return tokeni


def _split_top_level_equals(tokeni):
    #vrati index tokena '=' koji je na top-level (dubina zagrada = 0), ili nista
    depth = 0
    for idx, t in enumerate(tokeni):
        if t == "(":
            depth += 1
        elif t == ")":
            depth -= 1
            if depth < 0:
                raise GreskaParsiranja("Višak zatvarajućih zagrada.")
        elif t == "=" and depth == 0:
            return idx

    if depth != 0:
        raise GreskaParsiranja("Nedostaje zatvarajuća zagrada.")
    return None


# Rekurzivni parser: zagrade postaju oznaka(...), a nizanje postaje konkatenacija
def parsiraj_izraz(tekst):
    tokeni = tokeniziraj(tekst)
    indeks = 0

    def parsiraj_konkatenaciju():
        nonlocal indeks
        dijelovi = []

        while indeks < len(tokeni) and tokeni[indeks] != ")":
            t = tokeni[indeks]

            if t == "(":
                indeks += 1
                unutra = parsiraj_konkatenaciju()
                if indeks >= len(tokeni) or tokeni[indeks] != ")":
                    raise GreskaParsiranja("Nedostaje zatvarajuća zagrada.")
                indeks += 1
                dijelovi.append(Oznaka(unutra))
                continue

            if t == "=":
                raise GreskaParsiranja("Neočekivan '=' unutar izraza.")

            indeks += 1
            dijelovi.append(Varijabla(t))

        if not dijelovi:
            return prazno()

        return normaliziraj_konkatenaciju(tuple(dijelovi))

    izraz = parsiraj_konkatenaciju()
    if indeks != len(tokeni):
        raise GreskaParsiranja("Višak zatvarajućih zagrada.")
    return izraz


# Formula mora biti A = B, gdje je '=' izvan svih zagrada (top-level)
def parsiraj_formulu(tekst):
    tokeni = tokeniziraj(tekst)
    eq_idx = _split_top_level_equals(tokeni)

    if eq_idx is None:
        raise GreskaParsiranja("Očekivao sam formulu oblika: A = B")

    lijevo_txt = "".join(tokeni[:eq_idx])
    desno_txt = "".join(tokeni[eq_idx + 1 :])

    if lijevo_txt == "" or desno_txt == "":
        raise GreskaParsiranja("Neispravna formula: lijeva ili desna strana je prazna.")

    A = parsiraj_izraz(lijevo_txt)
    B = parsiraj_izraz(desno_txt)
    return A, B
