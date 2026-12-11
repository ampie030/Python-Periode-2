"""
4.2.py - Feest organiseren met een keuzemenu.

- aanmeldingen: een set. Een naam kan maar 1 keer voorkomen.
- playlist: een list met tuples (artiest, titel). Dubbele nummers mogen wel.
- status: een dictionary. key = naam, value = (betaald, aanwezig).
"""


def toon_menu():
    """Toon het menu."""
    print("\n--- FEEST MENU ---")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen(aanmeldingen, status):
    """Vraag komma-gescheiden namen en voeg ze toe aan de set."""
    invoer = input("Geef namen, gescheiden door komma's: ")

    for naam in invoer.split(","):
        naam = naam.strip()
        if naam == "":
            continue
        if naam in aanmeldingen:
            print(naam, "is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld.")


def bekijk_aanmeldingen(aanmeldingen):
    """Print alle aangemelde namen."""
    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
        return

    for naam in aanmeldingen:
        print(naam)


def voeg_nummer_toe(playlist):
    """Vraag titel en artiest en voeg de tuple toe aan de playlist."""
    titel = input("Titel van het nummer: ")
    artiest = input("Artiest van het nummer: ")

    nummer = (artiest, titel)
    playlist.append(nummer)
    print("Nummer toegevoegd aan de playlist.")


def bekijk_playlist(playlist):
    """Print de hele playlist."""
    if len(playlist) == 0:
        print("De playlist is nog leeg.")
        return

    for artiest, titel in playlist:
        print(artiest, "-", titel)


def verwerk_betaling(status, aanmeldingen):
    """Zet betaald op True voor een aangemelde persoon."""
    naam = input("Voor wie is er betaald? ").strip()

    if naam not in aanmeldingen:
        print(naam, "is niet aangemeld.")
        return

    betaald, aanwezig = status[naam]
    status[naam] = (True, aanwezig)
    print("Betaling verwerkt.")


def verwerk_aanwezigheid(status, aanmeldingen):
    """Zet aanwezig op True voor een aangemelde persoon."""
    naam = input("Wie is aangekomen? ").strip()

    if naam not in aanmeldingen:
        print(naam, "is niet aangemeld.")
        return

    betaald, aanwezig = status[naam]
    status[naam] = (betaald, True)
    print("Aanwezigheid verwerkt.")


def bekijk_status(status, aanmeldingen):
    """Toon of iemand aangemeld, betaald en aanwezig is."""
    naam = input("Van wie wil je de status? ").strip()

    if naam not in aanmeldingen:
        print(naam, "is niet aangemeld.")
        return

    betaald, aanwezig = status[naam]
    print(naam, "is aangemeld.")
    print("Betaald:", betaald)
    print("Aanwezig:", aanwezig)


def einde_programma():
    """Afscheid nemen."""
    print("Einde programma.")


def main():
    aanmeldingen = set()
    playlist = []
    status = {}

    while True:
        toon_menu()
        keuze = input("Kies een optie: ")

        match keuze:
            case "1":
                registreer_aanmeldingen(aanmeldingen, status)
            case "2":
                bekijk_aanmeldingen(aanmeldingen)
            case "3":
                voeg_nummer_toe(playlist)
            case "4":
                bekijk_playlist(playlist)
            case "5":
                verwerk_betaling(status, aanmeldingen)
            case "6":
                verwerk_aanwezigheid(status, aanmeldingen)
            case "7":
                bekijk_status(status, aanmeldingen)
            case "8":
                einde_programma()
                break
            case _:
                print("Ongeldige keuze.")


if __name__ == "__main__":
    main()
