from parser_izraza import parsiraj_formulu
from dokazivanje_bfs import StanjeFormule, bfs_do_dokaza
from struktura_izraza import u_string


def main():
    # Primjer : (A->B)C = (AC->BC) uz A->B ≡ (A)B
    tekst = "(p)qr = (pr)qr"

    A, B = parsiraj_formulu(tekst)
    poc = StanjeFormule(A, B)

    try:
        put = bfs_do_dokaza(poc, max_koraka=50000)
    except RuntimeError as e:
        print("Formula:", tekst)
        print("Nije pronađen dokaz u zadanom limitu.")
        print("Razlog:", e)
        return

    print("Formula:", tekst)
    print("Dokaz (koraci):")
    for i, (opis, st) in enumerate(put):
        print(f"{i}: {opis} => {u_string(st.lijevo)} = {u_string(st.desno)}")

    print("\nFormula je dokazana (lijevo i desno su postali identični).")


if __name__ == "__main__":
    main()
